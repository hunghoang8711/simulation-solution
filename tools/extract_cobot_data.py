#!/usr/bin/env python3
"""Trích dữ liệu chu kỳ cobot từ file HTML mô phỏng -> data/cobot_cycle_events.csv + báo cáo nhanh

Dùng:  python3 -I tools/extract_cobot_data.py <MÔ_HÌNH_3D_-_COBOT.html> [data/cobot_cycle_events.csv]
Lấy object `const TJ={...}` (quỹ đạo 6 khớp, cửa/mâm cặp/xylanh kẹp theo thời gian, đài dao)
và `CELL` (vị trí, sự kiện nạp/rút). Đơn vị: giây, mm, rad.
"""
import csv, json, math, sys

def balanced(t, start):
    depth = 0
    for k in range(start, len(t)):
        c = t[k]
        if c in '{[': depth += 1
        elif c in '}]':
            depth -= 1
            if depth == 0:
                return k
    raise ValueError('không đóng ngoặc')

def main(html, out):
    t = open(html, encoding='utf8').read()
    i = t.index('const TJ=') + len('const TJ=')
    TJ = json.loads(t[i:balanced(t, i) + 1])
    S, CELL = TJ['S'], TJ['CELL']
    rows = []
    for m, e in enumerate(CELL['EV'], 1):
        for k, v in e.items():
            rows.append(['machine_event', f'M{m}', k, v, ''])
    for m, iv in enumerate(CELL['DOOR'], 1):
        for a, b in iv: rows.append(['door_open', f'M{m}', 'cua_may', a, b])
    for m, iv in enumerate(TJ['SPIN'], 1):
        for a, b in iv: rows.append(['spindle_on', f'M{m}', 'truc_chinh', a, b])
    for g, key in enumerate(('CL1', 'CL2'), 1):
        for a, b in TJ[key]: rows.append(['gripper_closed', f'G{g}', key, a, b])
    with open(out, 'w', newline='', encoding='utf8') as f:
        w = csv.writer(f); w.writerow(['loai', 'doi_tuong', 'ten', 't_bat_dau_s', 't_ket_thuc_s']); w.writerows(rows)
    cyc = S[-1][1]
    moving = sum(s[1] - s[0] for s in S if len(s[2]) > 1)
    pk = [0.0] * 6
    for t0, t1, P, *_ in S:
        if len(P) < 2: continue
        for j in range(6):
            tot = sum(abs(b[j] - a[j]) for a, b in zip(P, P[1:]))
            pk[j] = max(pk[j], math.degrees(tot) / (t1 - t0))
    print(f'chu ky = {cyc} s | {len(S)} doan | chuyen dong {moving:.1f} s | dung {cyc - moving:.1f} s')
    print('toc do khop TB toi da (do/s) J1..J6 =', [round(x) for x in pk])
    print('ghi', len(rows), 'dong ->', out)

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'data/cobot_cycle_events.csv')
