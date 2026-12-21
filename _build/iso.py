# -*- coding: utf-8 -*-
"""LTR-isolate the phone number inside Arabic text (gate rule 9)."""
import re

PHONE_RE = re.compile(r'(?:\+963[\s-]?)?09\d{2}[\s-]?\d{3}[\s-]?\d{3}')
SKIP = re.compile(r'<(script|style)\b.*?</\1>', re.S | re.I)
TAG = re.compile(r'<[^>]+>')
WRAP = '<span dir="ltr" style="unicode-bidi:isolate">%s</span>'


def _fix_text(t):
    out, pos = [], 0
    for m in PHONE_RE.finditer(t):
        # already isolated just before?  (the wrapper opens right here)
        if t[max(0, m.start() - 60):m.start()].rstrip().endswith('unicode-bidi:isolate">'):
            continue
        out.append(t[pos:m.start()])
        out.append(WRAP % m.group(0))
        pos = m.end()
    if not out:
        return t
    out.append(t[pos:])
    return ''.join(out)


def isolate_phones(html):
    """Wrap phone numbers that sit in HTML text nodes; leave tags/scripts alone."""
    pieces, pos = [], 0
    for sm in SKIP.finditer(html):
        pieces.append(('t', html[pos:sm.start()]))
        pieces.append(('r', sm.group(0)))
        pos = sm.end()
    pieces.append(('t', html[pos:]))
    out = []
    for kind, chunk in pieces:
        if kind == 'r':
            out.append(chunk)
            continue
        last, buf = 0, []
        for tm in TAG.finditer(chunk):
            buf.append(_fix_text(chunk[last:tm.start()]))
            buf.append(tm.group(0))
            last = tm.end()
        buf.append(_fix_text(chunk[last:]))
        out.append(''.join(buf))
    return ''.join(out)
