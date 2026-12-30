#!/usr/bin/env python3
"""Finds secrets in files: passwords, keys, card numbers, IBAN, Emirates ID.
Usage: python3 scripts/check-secrets.py [files...]  (no arguments: all staged git files).
Exits with 1 if anything is found. Used as a git pre-commit hook."""
import re, subprocess, sys
PATTERNS = [
    ("password", re.compile(r'(?i)(?<![A-Za-z_#.(])(?:password|passwd|пароль|shared key)(?:\s+[A-Za-zА-Яа-яёЁ]+){0,3}\s*[:=\-–]+\s*`?(?!\[удалено\]|\[removed\]|//|\[в Google Drive|\*{3}|(?:string|str|String|boolean|bool|any|null|undefined|true|false|None)\b|$)(?=\S*[0-9!@#$%^&*+=_])[\x21-\x7e]{6,}')),
    ("private key", re.compile(r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY')),
    ("token", re.compile(r'\b(?:ghp_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{30,}|xox[bpa]-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16})\b')),
    ("card number", re.compile(r'(?<![0-9A-Fa-f-])\b(?:4\d{3}|5[1-5]\d{2}|2[2-7]\d{2})(?:[ -]?\d{4}){3}\b(?!-?[0-9A-Fa-f])')),
    ("IBAN", re.compile(r'\bAE\d{2}\s?(?:\d{4}\s?){4}\d{3}\b')),
    ("Emirates ID", re.compile(r'\b784-?\d{4}-?\d{7}-?\d\b')),
]
files = sys.argv[1:] or subprocess.run(['git','diff','--cached','--name-only','--diff-filter=AMR','-z'],capture_output=True,text=True).stdout.split('\0')
found = 0
for f in filter(None, files):
    if not f.endswith(('.md','.txt','.json','.csv','.yml','.yaml')): continue
    try: lines = open(f, encoding='utf-8', errors='ignore').read().splitlines()
    except (FileNotFoundError, IsADirectoryError): continue
    for i, line in enumerate(lines, 1):
        for name, rx in PATTERNS:
            if rx.search(line):
                found += 1; print(f'{f}:{i}: possible {name}')
if found:
    print(f'\nFound {found}. Remove the secrets (replace with [removed]) or commit with --no-verify if this is a false positive.')
    sys.exit(1)
