#!/usr/bin/env python3
"""Ghép các phần trong thư mục src/<bien-the>/ thành 1 file HTML tự chứa.

Dùng:  python3 -I tools/build_html.py <thu_muc_src> <file_ra.html>
Ghép theo manifest.json, kiểm sha256 từng phần và sha256 file gốc. Thiếu blob (không commit)
-> báo lỗi: chạy lại tools/split_html.py từ file gốc để khôi phục.
Nếu không có phần nào bị sửa, file ra giống hệt file gốc (in 'IDENTICAL').
"""
import hashlib, json, os, sys

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    d, out = sys.argv[1:3]
    man = json.load(open(os.path.join(d, 'manifest.json')))
    parts, edited, missing = [], [], []
    for e in man['entries']:
        p = os.path.join(d, e['file'])
        if not os.path.exists(p): missing.append(e['file']); continue
        b = open(p, 'rb').read()
        if hashlib.sha256(b).hexdigest() != e['sha256']: edited.append(e['file'])
        parts.append(b)
    if missing:
        sys.exit('Thiếu phần (không commit): ' + ', '.join(missing) +
                 '\n-> chạy tools/split_html.py từ file HTML gốc vào thư mục này để khôi phục.')
    data = b'\n'.join(parts)
    open(out, 'wb').write(data)
    same = hashlib.sha256(data).hexdigest() == man['source_sha256']
    print(f"Ghi {out} ({len(data)/1e6:.2f} MB). Phần đã sửa: {edited or 'không'}. " +
          ('IDENTICAL với file gốc.' if same else 'KHÁC file gốc (do phần đã sửa).'))

if __name__ == '__main__':
    main()
