#!/usr/bin/env python3
"""Checks the wiki without AI: broken [[links]], orphan pages, missing frontmatter, a stale "Now", waiting inbox.
Usage: python3 scripts/check-brain.py [days before "Now" is stale, default 30]
Reads wiki/ and the top level of private/. Changes nothing. Exits with 1 if anything is found."""
import datetime, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 30
FIELDS = ('title', 'description', 'updated', 'sources')
NOT_ORPHANS = {'index', 'log', 'README'}

def parts(path):
    text = path.read_text(encoding='utf-8', errors='ignore')
    m = re.match(r'---\n(.*?)\n---\n?', text, re.S)
    return (m[1], text[m.end():]) if m else ('', text)

pages = [*sorted((ROOT / 'wiki').rglob('*.md')), *sorted((ROOT / 'private').glob('*.md'))]
every = [p for p in ROOT.rglob('*') if p.is_file() and not any(x in ('.git', '.trash', 'node_modules') for x in p.relative_to(ROOT).parts)]
known = set()
for p in every:
    rel = p.relative_to(ROOT).as_posix()
    known |= {rel.lower(), p.name.lower()}
    if p.suffix == '.md':
        known |= {rel[:-3].lower(), p.stem.lower()}
for p in pages:
    m = re.search(r'^aliases:\s*\[(.*?)\]', parts(p)[0], re.M)
    if m: known |= {a.strip().strip('"\'').lower() for a in m[1].split(',') if a.strip()}

problems, linked = [], set()
for p in pages:
    head, body = parts(p)
    rel = p.relative_to(ROOT).as_posix()
    if p.name != 'README.md':
        missing = [f for f in FIELDS if not re.search(rf'^{f}:', head, re.M)]
        if missing: problems.append(f'{rel}: no {", ".join(missing)} in the frontmatter')
    body = re.sub(r'```.*?```|`[^`\n]*`', '', body, flags=re.S)
    for target in re.findall(r'!?\[\[([^\]]+)\]\]', body):
        name = re.split(r'\\?\||#', target)[0].strip().lower()
        if not name: continue
        bare = name.removesuffix('.md')
        if name not in known and bare not in known and not any(k.endswith('/' + bare) for k in known):
            problems.append(f'{rel}: broken link [[{target}]]')
        elif p.stem != name.split('/')[-1]: linked.add(name.removesuffix('.md').split('/')[-1])
for p in pages:
    alias = re.search(r'^aliases:\s*\[(.*?)\]', parts(p)[0], re.M)
    names = {p.stem.lower()} | ({a.strip().strip('"\'').lower() for a in alias[1].split(',')} if alias else set())
    if p.stem not in NOT_ORPHANS and not names & linked:
        problems.append(f'{p.relative_to(ROOT).as_posix()}: nothing links here')

now = ROOT / 'wiki/now.md'
m = re.search(r'^updated:\s*(\d{4}-\d\d-\d\d)', parts(now)[0], re.M) if now.exists() else None
if m:
    age = (datetime.date.today() - datetime.date.fromisoformat(m[1])).days
    if age > DAYS: problems.append(f'wiki/now.md: updated {age} days ago')
inbox = [p for p in (ROOT / 'raw/inbox').rglob('*.md') if p.name != 'README.md'] if (ROOT / 'raw/inbox').exists() else []
if inbox: problems.append(f'raw/inbox: {len(inbox)} files wait')

print('\n'.join(problems))
print(f'{len(pages)} pages, {len(problems)} problems')
sys.exit(bool(problems))
