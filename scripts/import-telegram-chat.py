#!/usr/bin/env python3
"""Turns a personal chat exported from Telegram Desktop (HTML) into text and hides secrets.

python3 -I scripts/import-telegram-chat.py <export folder> <name> "<name in chat>=<short name>" ...
Example: ... ~/Downloads/ChatExport alex "Alex Smith=Alex" "My Name=Me"

--voice=<voice.json>  put in transcripts made by scripts/transcribe-voice.py
--before=YYYY-MM-DD   take only messages before this date
--hide=<regex>        hide extra pieces (door codes, addresses)
--out=<folder>        write somewhere else
Writes private/raw/messages/<name>/<name>-<year>.md. A repeated full export overwrites these files.
Masks do not catch everything: read the result before you commit it.
"""
import collections, html, json, pathlib, re, sys

MONTHS = 'January February March April May June July August September October November December'.split()
MEDIA = {'voice_message': 'voice', 'video_file': 'video', 'audio_file': 'audio'}
WRAPS = {'photo_wrap': 'photo', 'video_file_wrap': 'video', 'sticker_wrap': 'sticker', 'animated_wrap': 'gif'}
MASKS = [
    r'(?i)(?<=[?&]token=)[\w.%-]{6,}|(?<=[?&]code=)[\w.%-]{6,}|(?<=[?&]key=)[\w.%-]{6,}',
    r'\b(?:test|live|sk|pk|rk|whsec|ghp|xox[bpa])[_-][A-Za-z0-9_-]{16,}',      # API keys
    r'\b\d{8,10}:[A-Za-z0-9_-]{30,}',                                          # bot tokens
    r'\b[A-Z]{2}\d{2} ?(?:[A-Z0-9]{4} ?){3,7}[A-Z0-9]{1,4}\b',                 # IBAN
    r'(?<![\d/.])\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}(?!\d)',                   # cards
    r'\b(?:0x[a-fA-F0-9]{40}|T[1-9A-HJ-NP-Za-km-z]{33}|bc1[a-z0-9]{30,})\b',   # wallets
    r'(?<![\w/=.-])\+?\d(?:[ ()-]*\d){9,14}(?![\w/])',                         # phones, ID and account numbers
    r'(?m)^\s*\d{3}[- ]?\d{3}\s*$|^\s*\d{4}\s*$',                              # one-time codes on their own line
]
LABELED = r'(?i)\b((?:password|passcode|pin|otp|cvv2?|cvc2?|login|username|swift|bic|пароль|логин|код)\s*(?:is|code|это)?\s*[:=\-–]?\s+|(?:password|pin|otp|cvv2?|пароль|логин)\s*[:=]\s*)(?=\S*(?-i:[\dA-Z!@#$%^&*]))\S{3,}'

def text(h):
    h = re.sub(r'<br\s*/?>', '\n', h)
    def link(m):
        label, url = re.sub('<[^>]+>', '', m[2]), html.unescape(m[1])
        return label if 'onclick' in m[0] or html.unescape(label) in url else f'{label} ({url})'
    h = re.sub(r'<a [^>]*?href="([^"]*)"[^>]*>(.*?)</a>', link, h, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', h)).strip()

def mask(s, extra=None):
    s, n = re.subn(LABELED, r'\1[hidden]', s)
    for rx in MASKS + ([extra] if extra else []):
        s, k = re.subn(rx, '[hidden]', s); n += k
    return s, n

def parse(page, voice):
    who = None
    def said(href):
        v = voice.get(pathlib.PurePosixPath(href or '').name)
        return (': ' + (v['text'] or '(unclear)') + (' (unclear)' if v['doubt'] and v['text'] else '')) if v else ''
    for p in re.split(r'(?=<div class="message (?:default|service))', page)[1:]:
        if p.startswith('<div class="message service'): continue
        a = re.search(r'title="(\d{1,2}) (\w+) (\d{4}), (\d\d:\d\d)', p)
        b = re.search(r'title="(\d\d)\.(\d\d)\.(\d{4}) (\d\d:\d\d)', p)
        if a and a[2] in MONTHS: date, tm = f'{a[3]}-{MONTHS.index(a[2]) + 1:02d}-{int(a[1]):02d}', a[4]
        elif b: date, tm = f'{b[3]}-{b[2]}-{b[1]}', b[4]
        else: sys.exit('Unknown date format in the export')
        f = re.search(r'<div class="from_name">\s*(.*?)\s*</div>', p.split('<div class="forwarded body">')[0], re.S)
        if f: who = text(f[1])
        out = ['[forwarded]'] if 'forwarded body' in p else []
        for m in re.finditer(r'class="[^"]*media_(\w+)"(?:[^>]*href="([^"]*)")?', p):
            out.append(f'[{MEDIA.get(m[1], m[1])}]' + said(m[2]))
        for m in re.finditer(r'class="(photo_wrap|video_file_wrap|sticker_wrap|animated_wrap)[^"]*" href="([^"]*)"', p):
            out.append(f'[{WRAPS[m[1]]}]' + said(m[2]))
        out += [text(m[1]) for m in re.finditer(r'<div class="text">(.*?)</div>', p, re.S)]
        yield date, tm, who, '\n'.join(x for x in out if x)

def main():
    opt = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--') and '=' in a)
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) < 2: sys.exit(__doc__)
    src, slug, names = pathlib.Path(args[0]), args[1], dict(a.split('=', 1) for a in args[2:])
    if not re.fullmatch(r'[a-z0-9-]+', slug): sys.exit('The name must be Latin, kebab-case')
    voice = json.loads(pathlib.Path(opt['voice']).read_text(encoding='utf-8')) if 'voice' in opt else {}
    files = sorted(src.glob('messages*.html'), key=lambda f: int(re.sub(r'\D', '', f.stem) or 1))
    if not files: sys.exit('No messages.html in the folder')
    msgs = [m for f in files for m in parse(f.read_text(encoding='utf-8'), voice)]
    unknown = {str(m[2]) for m in msgs} - set(names)
    if unknown: sys.exit(f'Add short names for: {", ".join(sorted(unknown))}')
    msgs = [m for m in msgs if m[0] < opt.get('before', '9999')]
    if not msgs: sys.exit('No messages before this date')
    out = pathlib.Path(opt['out']) if 'out' in opt else pathlib.Path(__file__).resolve().parent.parent / 'private/raw/messages' / slug
    out.mkdir(parents=True, exist_ok=True)
    years, hidden = collections.defaultdict(list), 0
    for date, tm, who, body in msgs:
        body, n = mask(body, opt.get('hide')); hidden += n
        days = years[date[:4]]
        if not days or days[-1][0] != date: days.append((date, []))
        days[-1][1].append(f'**{tm} {names[who]}:** {body}')
    for y, days in years.items():
        head = (f'---\ntitle: Chat with {slug}, {y}\ndescription: Raw chat text, secrets hidden. Do not edit; the summary is in private/messages/{slug}.md\n'
                f'updated: {msgs[-1][0]}\nsources: [Telegram export]\n---\n')
        (out / f'{slug}-{y}.md').write_text(head + ''.join(f'\n## {d}\n' + '\n'.join(ls) + '\n' for d, ls in days), encoding='utf-8')
    print(f'{len(msgs)} messages, {msgs[0][0]} to {msgs[-1][0]}, hidden: {hidden}, folder: {out}')

if __name__ == '__main__': main()
