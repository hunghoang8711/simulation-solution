#!/usr/bin/env python3
"""Trích cây lắp ráp từ PDF 3D (U3D) -> data/pdf_assembly_tree.json

Dùng:  python3 -I tools/extract_u3d_tree.py <file.pdf> [data/pdf_assembly_tree.json]
Chỉ dùng thư viện chuẩn. Đọc stream /Subtype /U3D (không nén ở file hiện tại),
duyệt các Modifier Chain (0xFFFFFF14) và lấy Group/Model/View node (ECMA-363).
Ghi: số node, cây 3 cấp (kèm số hậu duệ) và tên các chi tiết lặp nhiều nhất.
"""
import collections, json, re, struct, sys, zlib

def blocks_at(buf, pos=0):
    out = []
    while pos + 12 <= len(buf):
        t, ds, ms = struct.unpack_from('<III', buf, pos)
        p = pos + 12
        data = buf[p:p + ds]
        p += ds + ((4 - ds % 4) % 4)
        p += ms + ((4 - ms % 4) % 4)
        out.append((t, data))
        pos = p
    return out

def rstr(b, o):
    n = struct.unpack_from('<H', b, o)[0]
    return b[o + 2:o + 2 + n].decode('utf8', 'replace'), o + 2 + n

def load_u3d(pdf_path):
    d = open(pdf_path, 'rb').read()
    m = re.search(rb'/Subtype\s*/U3D', d)
    if not m:
        sys.exit('Không thấy stream U3D trong PDF')
    st = d.find(b'stream', m.start())
    en = d.find(b'endstream', st)
    raw = d[st + 6:en].lstrip(b'\r\n')
    return raw if raw[:3] == b'U3D' else zlib.decompress(raw)

def main(pdf, out):
    u = load_u3d(pdf)
    nodes = []
    for t, b in blocks_at(u):
        if t != 0xFFFFFF14:
            continue
        _, o = rstr(b, 0)
        ctype, attr = struct.unpack_from('<II', b, o); o += 8
        if ctype != 0:           # chỉ node chain, bỏ resource chain
            continue
        if attr & 1: o += 16
        if attr & 2: o += 24
        o += (4 - o % 4) % 4
        o += 4                    # modifier count
        for st, sb in blocks_at(b[o:]):
            if st in (0xFFFFFF21, 0xFFFFFF22, 0xFFFFFF24):
                nm, p = rstr(sb, 0)
                p += 4            # parent count (dùng parent đầu tiên)
                pn, p = rstr(sb, p)
                mtx = struct.unpack_from('<16f', sb, p)
                nodes.append({'t': {0xFFFFFF21: 'group', 0xFFFFFF22: 'model', 0xFFFFFF24: 'view'}[st],
                              'name': nm, 'parent': pn,
                              'local_xyz': [round(x, 1) for x in mtx[12:15]]})
    kids = collections.defaultdict(list)
    for n in nodes:
        kids[n['parent']].append(n)
    def desc(name):
        return sum(1 + desc(k['name']) for k in kids.get(name, []))
    def tree(name, depth):
        res = []
        for k in kids.get(name, []):
            e = {'name': k['name'], 'type': k['t'], 'local_xyz': k['local_xyz'], 'descendants': desc(k['name'])}
            if depth > 1 and e['descendants']:
                e['children'] = tree(k['name'], depth - 1)
            res.append(e)
        return res
    names = {n['name'] for n in nodes}
    roots = [n for n in nodes if n['parent'] not in names]
    stem = collections.Counter(re.split(r'[.\s]', n['name'])[0] for n in nodes if n['t'] == 'model')
    doc = {'source': pdf.split('/')[-1],
           'counts': dict(collections.Counter(n['t'] for n in nodes)),
           'roots': [r['name'] for r in roots],
           'tree': {r['name']: tree(r['name'], 3) for r in roots if r['t'] == 'group'},
           'top_model_name_stems': stem.most_common(15)}
    json.dump(doc, open(out, 'w'), ensure_ascii=False, indent=1)
    print(doc['counts'], 'roots:', doc['roots'], '->', out)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'data/pdf_assembly_tree.json')
