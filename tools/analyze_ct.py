#!/usr/bin/env python3
"""Đọc bảng Time chart (xlsx) -> data/ct_cobot_v02.csv và kiểm tra tính nhất quán chu kỳ.

Dùng:  python3 -I tools/analyze_ct.py <Time_chart.xlsx> [data/ct_cobot_v02.csv]
Sheet 'CT-detail': cột E = thời điểm bắt đầu (lũy tiến), F = thời lượng cobot/thao tác, G = thời gian gia công máy.
Kiểm tra: (1) khoảng nghỉ/chồng lấn giữa các bước cobot, (2) ràng buộc máy ở trạng thái ổn định
(máy phải gia công xong trước khi cửa mở ở chu kỳ kế tiếp) -> chu kỳ tối thiểu.
"""
import csv, sys, openpyxl, warnings
warnings.filterwarnings('ignore')

def main(xlsx, out):
    ws = openpyxl.load_workbook(xlsx, data_only=True)['CT-detail']
    rows, grp, who = [], '', ''
    for r in range(3, 59):
        stt, b, c, d, e, f, g = (ws.cell(r, k).value for k in range(1, 8))
        if b: grp = b
        if c: who = c
        if d is None: continue
        rows.append(dict(stt=stt, nhom=grp, doi_tuong=who, mo_ta=d, t0=e, cobot_s=f, may_s=g, row=r))
    with open(out, 'w', newline='', encoding='utf8') as fh:
        w = csv.writer(fh); w.writerow(['stt', 'nhom', 'doi_tuong', 'mo_ta', 't_bat_dau_s', 'thoi_luong_cobot_s', 'gia_cong_may_s'])
        for x in rows: w.writerow([x['stt'] or '', x['nhom'], x['doi_tuong'], x['mo_ta'], x['t0'], x['cobot_s'] or '', x['may_s'] or ''])
    main_rows = [x for x in rows if x['stt'] is not None and x['stt'] <= 43]
    cob = [x for x in main_rows if x['cobot_s'] and x['doi_tuong'] == 'Cobot']
    print('Cobot: %d bước, tổng thời lượng %.1f s' % (len(cob), sum(x['cobot_s'] for x in cob)))
    last = main_rows[-1]; cyc = last['t0'] + last['cobot_s']
    print('Chu kỳ theo bảng = %.1f s (bước cuối bắt đầu %.1f + %.1f)' % (cyc, last['t0'], last['cobot_s']))
    gaps, over = [], []
    for a, b in zip(cob, cob[1:]):
        d = b['t0'] - (a['t0'] + a['cobot_s'])
        (gaps if d > 1e-9 else over if d < -1e-9 else []).append((a['stt'], b['stt'], round(d, 2)))
    print('Cobot chờ giữa các bước (stt_trước, stt_sau, s):', gaps)
    print('Cobot chồng lấn:', over)
    print('Cobot bận %.1f s / %.1f s = %.0f%%' % (sum(x['cobot_s'] for x in cob), cyc, 100 * sum(x['cobot_s'] for x in cob) / cyc))
    mach = {x['stt']: x for x in main_rows}
    # ràng buộc máy: (stt gia công, stt cửa mở kế tiếp)
    chk = [('Máy 1 đầu 1', 10, 23), ('Máy 2 đầu 2', 21, 34), ('Máy 1 đầu 2', 30, 4), ('Máy 2 đầu 1', 40, 14)]
    need = []
    for name, sm, sd in chk:
        end = mach[sm]['t0'] + mach[sm]['may_s']
        door = mach[sd]['t0'] + (cyc if sd < sm else 0)
        slack = door - end
        need.append(cyc - slack if slack < 0 else None)
        print('%-12s: gia công kết thúc %.1f s, cửa mở kế tiếp %.1f s, dư %.1f s' % (name, end, door, slack))
    req = max([n for n in need if n] + [cyc])
    print('Chu kỳ tối thiểu để máy kịp gia công (giữ nguyên trình tự) = %.1f s -> %.2f s/SP cho 6 máy' % (req, req / 6))
    print('Gia công/máy/chu kỳ: %.1f s' % (sum(x['may_s'] for x in main_rows if x['may_s'] and x['doi_tuong'].startswith('Máy') and x['stt'] in (10, 30)) ))

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'data/ct_cobot_v02.csv')
