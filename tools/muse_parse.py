#!/usr/bin/env python3
"""Read Muse's (Jugnu's) Instagram file, a PDF of finished carousels, into muse/posts.json, word for word.

    python3 tools/muse_parse.py <file.pdf> [out.json]

Sumant, Mon 7 Dec 2026: Muse writes the posts, Claude only designs them. The file's own rule: "Every word on the image
and in the caption comes from this file. Do not rewrite, shorten, or improve the wording." So this keeps the text exactly,
joins only the lines the PDF wrapped, and keeps the caption's paragraphs. Each post: section, header, date (the posting
day the header names, if any), title, subtitle, slides [..], check (the 'Check your own chart' line, if it stands
outside the caption), caption [paragraphs], links."""
import json, re, sys
import pymupdf

LINKS = 'asksutram.com sutram.ca/newsletter'
MONTH = {'Dec': (2026, 12), 'Jan': (2027, 1), 'Feb': (2027, 2), 'Mar': (2027, 3)}


def lines_of(pdf):
    out = []
    for pno, page in enumerate(pymupdf.open(pdf), 1):
        for b in page.get_text('dict')['blocks']:
            if b['type'] != 0: continue
            for l in b['lines']:
                t = ''.join(s['text'] for s in l['spans'])
                if not t.strip(): continue
                out.append(dict(p=pno, x=l['bbox'][0], y=l['bbox'][1], t=t.rstrip(), size=max(s['size'] for s in l['spans'])))
    return out


def join(a, b):
    """join a wrapped line: no space after a line that ends in a hyphen (a word or a range the PDF broke)"""
    return a + b if a.endswith('-') else a + ' ' + b


def paragraphs(L):
    P = []
    for k, l in enumerate(L):
        kind = 'h1' if l['size'] > 19 else 'h2' if l['size'] > 14 else 'p'
        prev = L[k - 1] if k else None; last = P[-1] if P else None
        item = kind == 'p' and l['x'] < 72 and re.match(r'^\d+\. ', l['t'])
        marker = re.match(r'^(Title:|Slides:|Caption:|Check your own chart:)', l['t']) or l['t'].strip() == LINKS
        if last and last['kind'] == kind and kind != 'p' and prev and (prev['p'] != l['p'] or l['y'] - prev['y'] < 30):
            last['t'] = join(last['t'], l['t']); continue          # a heading that wrapped (also across a page)
        if last and kind == 'p' and last['kind'] == 'p' and not item and not marker:
            if prev['p'] == l['p'] and l['y'] - prev['y'] < 21:
                last['t'] = join(last['t'], l['t']); continue      # the next line of the same paragraph
            if prev['p'] != l['p'] and (l['t'][:1].islower() or (last.get('item') and l['x'] > 72) or not re.search(r'[.?!:)]$', last['t'])):
                last['t'] = join(last['t'], l['t']); continue      # a paragraph the page break cut in two
        P.append(dict(kind=kind, t=l['t'], item=bool(item), p=l['p']))
    return P


def posts(P):
    out = []; section = None; cur = None; mode = None
    for q in P:
        t = q['t'].strip()
        if q['kind'] == 'h1':
            section = t; continue
        if q['kind'] == 'h2':
            cur = dict(section=section, header=t, date=None, title=None, subtitle=None, slides=[], check=None, caption=[], links=None)
            m = re.search(r'\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun) (\d{1,2}) (Dec|Jan|Feb|Mar)\b', t)
            if m:
                y, mo = MONTH[m.group(3)]; cur['date'] = f'{y}-{mo:02d}-{int(m.group(2)):02d}'; cur['weekday'] = m.group(1)
            out.append(cur); mode = None; continue
        if cur is None: continue
        if t == LINKS:
            cur['links'] = t; mode = 'done'; continue
        if t.startswith('Title:'):
            a, _, b = t[len('Title:'):].partition(' Subtitle: ')
            cur['title'] = a.strip(); cur['subtitle'] = b.strip() or None; continue
        if t.startswith('Question:'):
            cur['question'] = t[len('Question:'):].strip(); continue
        if t == 'Slides:':
            mode = 'slides'; continue
        if t.startswith('Caption:'):
            mode = 'caption'; cur['caption'].append(t[len('Caption:'):].strip()); continue
        if mode == 'slides' and q['item']:
            cur['slides'].append(re.sub(r'^\d+\.\s+', '', t)); continue
        if t.startswith('Check your own chart:') and mode != 'caption':
            cur['check'] = t; mode = 'check'; continue
        if mode == 'caption':
            cur['caption'].append(t); continue
        cur.setdefault('other', []).append(t)
    return out


def posts_from_text(fn):
    """Muse's file as plain text (Sumant, 7 Dec 9:31 AM, 'Here is text'): '# section', '## Post ...', 'Title:', 'Subtitle:',
    'Question:', 'Slides:' then '1. ...', 'Caption:' then one paragraph a line, 'Check your own chart:', the two links.
    Labels may be bold (**Title:**). One line is one paragraph, so nothing is joined."""
    out = []; section = None; cur = None; mode = None
    for raw in open(fn, encoding='utf-8').read().splitlines():
        t = re.sub(r'^\*\*([^*]+?):\*\*\s*', r'\1: ', raw.strip()).strip()
        if not t or t == '---': continue
        if t.startswith('# '):
            section = t[2:].strip(); continue
        if t.startswith('## '):
            cur = dict(section=section, header=t[3:].strip(), date=None, title=None, subtitle=None, slides=[], check=None, caption=[], links=None)
            m = re.search(r'\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun) (\d{1,2}) (Dec|Jan|Feb|Mar)\b', cur['header'])
            if m:
                y, mo = MONTH[m.group(3)]; cur['date'] = f'{y}-{mo:02d}-{int(m.group(2)):02d}'; cur['weekday'] = m.group(1)
            out.append(cur); mode = None; continue
        if cur is None: continue
        if t in ('asksutram.com', 'sutram.ca/newsletter'):
            cur['links'] = LINKS; mode = 'done'; continue
        for key in ('Title', 'Subtitle', 'Question'):
            if t.startswith(key + ':'):
                cur[key.lower()] = t[len(key) + 1:].strip(); break
        else:
            if t == 'Slides:':
                mode = 'slides'; continue
            if t.startswith('Caption:'):
                mode = 'caption'; rest = t[len('Caption:'):].strip()
                if rest: cur['caption'].append(rest)
                continue
            if mode == 'slides' and re.match(r'^\d+\.\s', t):
                cur['slides'].append(re.sub(r'^\d+\.\s+', '', t)); continue
            if t.startswith('Check your own chart:') and mode != 'caption':
                cur['check'] = t; mode = 'check'; continue
            if mode == 'caption':
                cur['caption'].append(t); continue
            cur.setdefault('other', []).append(t)
    return out


if __name__ == '__main__':
    pdf = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else 'muse/posts.json'
    if not pdf.lower().endswith('.pdf'):
        ps = posts_from_text(pdf); json.dump(ps, open(dst, 'w'), indent=1, ensure_ascii=False); print(len(ps), 'posts ->', dst); sys.exit()
    ps = posts(paragraphs(lines_of(pdf)))
    json.dump(ps, open(dst, 'w'), indent=1, ensure_ascii=False)
    print(len(ps), 'posts ->', dst)
