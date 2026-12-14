#!/usr/bin/env python3
"""Tìm chu kỳ nhỏ nhất và lịch khả thi cho Time chart v02 (cobot + 2 máy tiện).

Dùng:  python3 -I tools/optimize_ct.py <Time_chart.xlsx> [data/ct_schedule_v02.csv]
Mô hình: 43 bước, thời lượng lấy từ xlsx (cột F cobot/cửa, cột G gia công). Chu kỳ lặp C.
Biến: thời điểm bắt đầu s_i (ô Excel E6 = STT 4 và E16 = STT 14 được tự do, các ô khác theo ràng buộc).
Ràng buộc (s_j >= s_i + w, cạnh vòng qua chu kỳ trừ C):
  - cobot làm lần lượt theo thứ tự trong bảng, bước 1 chu kỳ sau nối bước 43;
  - cửa mở chỉ bắt đầu khi cobot đã tới vị trí chờ (bước 4 sau 3, 14 sau 13, 23 sau 22, 34 sau 33);
  - cobot vào máy sau khi cửa mở xong; cửa đóng sau khi cobot ra; gia công bắt đầu sau khi cửa đóng;
  - cửa mở chỉ khi máy gia công xong (4 sau bước 30 chu kỳ trước, 14 sau bước 40 chu kỳ trước, 23 sau 10, 34 sau 21).
Giải bằng quy hoạch tuyến tính (scipy) hoặc tìm kiếm nhị phân + Bellman-Ford.
"""
import csv, sys, warnings, openpyxl
warnings.filterwarnings('ignore')

def load(xlsx):
    ws = openpyxl.load_workbook(xlsx, data_only=True)['CT-detail']
    d, g, e, name = {}, {}, {}, {}
    for r in range(3, 46):
        i = ws.cell(r, 1).value
        d[i] = float(ws.cell(r, 6).value or 0); g[i] = float(ws.cell(r, 7).value or 0)
        e[i] = float(ws.cell(r, 5).value); name[i] = ws.cell(r, 4).value
    return d, g, e, name

def edges(d, g, free_arrival=False):
    """(i, j, w, k): s_j >= s_i + w - k*C"""
    E = []
    cob = [1,2,3,5,6,7,8,11,12,13,15,16,17,18,19,22,24,25,26,27,28,31,32,33,35,36,37,38,41,42,43]
    for a, b in zip(cob, cob[1:]): E.append((a, b, d[a], 0))
    E.append((43, 1, d[43], 1))
    seq = [(3,4),(4,5),(8,9),(9,10),(22,23),(23,24),(28,29),(29,30),(13,14),(14,15),
           (19,20),(20,21),(33,34),(34,35),(38,39),(39,40)]
    for a, b in seq:
        if free_arrival and (a, b) in ((3,4),(13,14),(22,23),(33,34)): continue
        E.append((a, b, d[a], 0))
    E += [(10,23,g[10],0),(21,34,g[21],0),(30,4,g[30],1),(40,14,g[40],1)]
    return E

def feasible(E, C, lb=None):
    s = {i: 0.0 for i in range(1, 44)}
    for k, v in (lb or {}).items(): s[k] = v
    for _ in range(60):
        ch = False
        for a, b, w, k in E:
            v = s[a] + w - k * C
            if v > s[b] + 1e-9: s[b] = v; ch = True
        if not ch: return s
    return None

def min_cycle(E):
    lo, hi = 30.0, 120.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if feasible(E, mid): hi = mid
        else: lo = mid
    return hi

def main(xlsx, out):
    d, g, e, name = load(xlsx)
    for label, free in (('Quy tắc của chủ dự án (cửa mở sau khi cobot tới chờ)', False),
                        ('Không ràng buộc cobot tới chờ (chỉ để so sánh)', True)):
        E = edges(d, g, free)
        C = round(min_cycle(E) + 1e-6, 2)
        print(f'{label}: chu kỳ nhỏ nhất = {C} s -> {C/6:.2f} s/SP cho 6 máy')
    E = edges(d, g)
    C = round(min_cycle(E) + 1e-6, 2)
    s0 = feasible(E, C)
    import math
    pins = {4: math.ceil(s0[4] * 10 - 1e-6) / 10, 14: math.ceil(s0[14] * 10 - 1e-6) / 10}   # E6, E16 làm tròn lên 0,1 s
    s = feasible(E, C, pins)
    print('E6/E16 (STT4/STT14) nhỏ nhất khả thi: %.1f / %.1f -> chọn E6=%.1f, E16=%.1f' % (s0[4], s0[14], pins[4], pins[14]))
    for e4 in (4.0,):
        t = feasible(E, C, {4: e4})
        print('Nếu giữ E6=%.1f: cobot tới chờ máy 2 lúc %.1f s nhưng cửa mở bước 34 chỉ khả thi từ %.1f s; E16 phải >= %.1f s' % (e4, t[33] + d[33], t[34], t[14]))
    print('\nBảng gốc vs lịch đề xuất (C = %.1f s), s sớm nhất:' % C)
    print(' STT  gốc   mới   Δ    mô tả')
    for i in range(1, 44):
        mark = '  <--' if abs(s[i] - e[i]) > 0.05 else ''
        print(f'{i:4d} {e[i]:5.1f} {s[i]:5.1f} {s[i]-e[i]:+5.1f}  {name[i][:55]}{mark}')
    with open(out, 'w', newline='', encoding='utf8') as f:
        w = csv.writer(f); w.writerow(['stt', 'mo_ta', 't_goc_s', 't_de_xuat_s', 'thoi_luong_s', 'gia_cong_may_s'])
        for i in range(1, 44): w.writerow([i, name[i], e[i], round(s[i], 2), d[i] or '', g[i] or ''])
    print('\nvòng máy 1 (4→...→30): cửa 4×1,5=6,0 + cobot trong cửa %.1f + gia công %.1f = %.1f s' %
          (sum(d[i] for i in (5,6,7,8,24,25,26,27,28)), g[10]+g[30],
           6.0 + sum(d[i] for i in (5,6,7,8,24,25,26,27,28)) + g[10] + g[30]))

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'data/ct_schedule_v02.csv')
