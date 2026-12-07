#!/usr/bin/env python3
"""Tách file HTML mô phỏng (một file tự chứa) thành các phần để quản lý trên Git.

Dùng:  python3 -I tools/split_html.py <file.html> <thu_muc_dich> [--blob-min 200000] [--keep-regex '^const TJ=']

- Cắt tại các dòng mở <script>/<style>/<body> và quanh mỗi dòng dài (>= --blob-min byte).
- Phần văn bản -> NNN-nhan.part.html (đọc/diff được).
- Dòng dài (GLB base64, thư viện đóng gói...) -> NNN-nhan.blob. Mặc định KHÔNG commit (nằm trong
  .gitignore); dòng dài khớp --keep-regex (vd. dữ liệu quỹ đạo) vẫn được commit.
- manifest.json ghi thứ tự, sha256, cờ 'committed' và sha256 của file gốc, để build kiểm chứng.
Dòng được tách theo byte '\n' nên build ghép lại giống hệt file gốc.
"""
import hashlib, json, os, re, sys

def label(first: bytes, idx: int) -> str:
    s = first[:300].decode('utf8', 'replace')
    m = re.search(r'<script[^>]*\bid="([^"]+)"', s)
    if m: return re.sub(r'[^A-Za-z0-9_-]', '_', m.group(1))
    if s.lstrip().startswith('<script type="module"'): return 'script-module'
    if s.lstrip().startswith('<script'): return 'script'
    if s.lstrip().startswith('<style'): return 'style'
    if s.lstrip().startswith('<body'): return 'body'
    return 'html' if idx == 0 else 'text'

def main():
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    src, out = a[0], a[1]
    blob_min = int(a[a.index('--blob-min') + 1]) if '--blob-min' in a else 200000
    keep = re.compile(a[a.index('--keep-regex') + 1].encode()) if '--keep-regex' in a else None
    data = open(src, 'rb').read()
    lines = data.split(b'\n')
    segs, cur = [], []          # segs: (kind, [lines])
    def flush():
        nonlocal cur
        if cur: segs.append(('part', cur)); cur = []
    for ln in lines:
        if len(ln) >= blob_min:
            flush(); segs.append(('blob', [ln]))
        elif re.match(rb'\s*<(script|style|body)\b', ln):
            flush(); cur = [ln]
        else:
            cur.append(ln)
    flush()
    os.makedirs(out, exist_ok=True)
    man = {'source': os.path.basename(src), 'source_sha256': hashlib.sha256(data).hexdigest(),
           'source_bytes': len(data), 'blob_min': blob_min, 'entries': []}
    for i, (kind, ls) in enumerate(segs):
        payload = b'\n'.join(ls)
        lab = label(ls[0], i)
        committed = kind == 'part' or bool(keep and keep.search(ls[0]))
        name = f'{i:03d}-{lab}.{"part.html" if committed else "blob"}'
        open(os.path.join(out, name), 'wb').write(payload)
        man['entries'].append({'file': name, 'kind': kind, 'lines': len(ls), 'bytes': len(payload),
                               'sha256': hashlib.sha256(payload).hexdigest(), 'committed': committed})
    json.dump(man, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
    c = sum(e['bytes'] for e in man['entries'] if e['committed'])
    print(f"{len(segs)} phần; commit được {c/1e6:.2f} MB / tổng {len(data)/1e6:.2f} MB -> {out}")

if __name__ == '__main__':
    main()
