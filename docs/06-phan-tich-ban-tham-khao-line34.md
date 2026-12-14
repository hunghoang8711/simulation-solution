# 06 · Phân tích file tham khảo "Line 3,4 FP.html" (14/12/2026)

Nguồn: `Line_3_4_FP.zip` (18 MB, giải nén 41,3 MB, 7.489 dòng), do chủ dự án nhận từ khách hàng, là **phương án mới nhất khách hàng đưa ra**. Khách mong nhận lại từ chúng ta **giải pháp ở dạng file chuyển động tương tự**. File gốc **không** được đưa lên GitHub (repo public).

## 1. Kiểm tra kỹ thuật
- Mở bằng Chromium headless: tải 1,5 s, không có lỗi JS; chỉ có cảnh báo GPU (SwiftShader) bình thường. Tiêu đề trang "Fork Pipe machining line – LINE 4". Có đối tượng `window.__sim` (đặt thời gian mô phỏng để chụp/kiểm tra).
- i18n **giống hệt** hai file cũ (105 khoá × JA/VI/EN). Chuỗi giao diện mới viết thẳng tiếng Việt trong mã, không nằm trong i18n.
- Script chính 3.012 dòng (file COBOT cũ: 1.384 dòng); khoảng 1.860 dòng khác.
- Tách bằng `tools/split_html.py` được 32 phần; chỉ 1,0 MB là text commit được, còn lại là blob.

## 2. Dữ liệu nhúng đáng dùng lại
| Blob | Kích thước | Nội dung |
|---|---|---|
| `tg4meta` + `tg4blob` | 10,8 MB (zlib/base64) → 23,9 MB | **Hình học đã giải mã của 3D PDF**: 742 mesh, 4.970 instance, cây 7.487 nút gốc `B_NAV2610-02`, 879.734 đỉnh, ~675.556 tam giác; bbox x −2643…8373, y −1076…5084, z −672…2390 (mm) |
| `MZ` | 390 KB | Thân/ngón kẹp MHZ2 (từ STEP của chủ dự án) |
| `TPAD` | 1,2 MB | Module trượt trục Z KK100 (TPA-KNR-10020C-1380A1) |
| `MD` | 2 MB | Mesh cobot CS66 |
| `EK/ECM` | 5,9 MB | Mô hình EC66 (`IKEC`) |
| `TJ` | 1,6 MB | Quỹ đạo cobot (IK "bản 31") |
| `FAC` | 7,9 MB | Thư viện/nhà máy (chưa nhận diện) |

=> Việc "rút mesh từ U3D nén CLOD" không còn là rủi ro: có thể giải mã `tg4blob` để lấy hình học PDF. (Cần xin khách/chủ dự án xác nhận được phép dùng lại.)

## 3. Nội dung mô hình (theo chú thích trong mã)
- **Nhà máy chủ** (Line 1–4 + Rod) + **mô hình "đối tác"** (cấp phôi tự động, bản 29–31) được đặt chồng thay Line 4 (`TG4`, gốc `OX −5901, OZ 2584`).
- **Phần tĩnh** Line 4: 3 cobot Elite CS66 thay 3 người; 3 cặp tiện bước 2570 mm (máy trái dời −443), buồng mở rộng, hành trình cửa 452, thay khối đài dao; băng con lăn 2 tầng (tầng trên 900 mm cho phôi, tầng dưới 600 mm cho SP, 3 máng nghiêng, ghi "ĐỀ XUẤT, chờ duyệt"); 3 camera AI cao 2500; dụng cụ chữ V với 2 xylanh SMC MHZ2-25D ±45°.
- **Hệ cấp phôi giàn (gantry) Line 3+4**: trục X servo (L4→L3), trục Z hành trình 450 (KK100), cobot CS66 trên cột Z, kẹp chân không 3 phôi (9 giác hút), xe phôi do người thay, luật an toàn khi chạy ngang (Z nâng 450 + cobot gập), camera 3D trên kẹp.
- **Line 4 đối tác (động)**: 3 cobot; ô 0 dùng EC66 + 2 MHZ2-20D 90°; trình tự cố định `SQ = [lấy M1, cấp M1, máng, lấy M2, cấp M2, máng, lật M1, lật M2]`; VJ 2,6 rad/s, VIN 600, VAX 400 mm/s.
- **Bar puller gắn trên đài dao**: vị trí mâm 0 = đầu kéo, `od` = dao ngoài, `id` = dao trong, `pu` = đầu đẩy vào collet. Chu trình máy: đóng cửa → đẩy phôi vào collet (đài dao lùi 60, tiến, phôi trượt về vị trí 30) → gia công đầu k (tiện ngoài `(D−2,6)·0,6`, tiện trong `(D−2,6)·0,4` s) → về đầu kẹp kéo phôi ra (1 s) → cảm biến xylanh kiểm tra (0,5 + 0,4 + 0,5) → mở cửa 0,9 s → chờ cobot lấy/lật.
- **Cụm vệ sinh + đo (thanh răng)**: 8 trạm, chu kỳ nâng 40 – tiến 50 – hạ, 4 trạm dưỡng Go/NoGo (2 mỗi đầu), máng, sau đó SP vào dòng mài G1→G2→G3 → rửa → kiểm tra cuối → xe.
- **L4OPS**: 1 người Line 4 ở bàn (DESK), thay xe phôi khi gantry lấy hết, thay tip khi máy đủ `S.TIPN = 300` SP; **camera AI theo cobot: vùng vàng 2×2 m → cobot 10 % tốc độ, vùng đỏ 1,5×1,5 m → dừng**; nút "xem nhanh".

## 4. Khác biệt so với phương án Nam Việt ver 3.0 + Time chart v02
| Hạng mục | Tham khảo khách (Line 3,4 FP) | Nam Việt ver 3.0 / CT v02 / trả lời Q1–Q6 |
|---|---|---|
| Cấp phôi đầu vào | Gantry servo + cobot, kẹp 3 phôi, xe phôi | 1 công nhân đổ vào băng tải tách phôi, băng con lăn 2 tầng, 3 cụm trung gian |
| Phạm vi | Line 3+4 | Line 4 (3 cặp máy) |
| Cobot tại máy | EC66 (ô 0) + CS66 | CS66 (chốt) |
| Kẹp | MHZ2-20D / 25D | chưa chốt (Q9) |
| Chu trình | Chuỗi cố định `SQ`, thời gian do IK/tốc độ khớp quyết định | Bảng CT v02: 53,1 s (tối thiểu thực 55,1 s) |
| Máy tiện | Sửa vách/đài dao trong phần tĩnh, bar puller trên đài dao | Giữ đài dao, thêm bar puller (Q5) |
| Người | 1 người ở bàn: thay xe, thay tip | 1 người cấp phôi |
| Cảnh báo | — | Bảng CT chưa tính thời gian bar puller |

Kết luận: file tham khảo là **bản cùng họ nhưng khác ý đồ cấp phôi** (gantry vs băng tải). Hai phương án chung: 3 cobot/Line 4, CS66, 2 MHZ2, bar puller trên đài dao, cụm vệ sinh + dưỡng, camera AI, vùng an toàn. Cần chủ dự án/khách xác nhận phương án nào là bản giao (xem docs/03, Q23–Q27).

## 5. Việc còn dang dở
- Chưa đo chu kỳ thực của chuỗi `SQ` (`S.cyc`) — biến nằm trong module, cần thêm hook gỡ lỗi khi dựng bản của ta.
- Chưa xem Line 3, phần hướng dẫn (tour), và `FAC`.
- Chưa so thời gian bar puller/cửa của tham khảo (cửa 0,9 s, kéo phôi 1 s) với CT v02 (cửa 1,5 s).

## 6. Cập nhật 14/12/2026 sau khi chủ dự án trả lời
- Bản này là **bản mới nhất**; phạm vi chính là khu vực Line 4 (ảnh nhìn từ trên: gantry cấp phôi góc trái, 3 cặp tiện, 3 cobot giữa hai hàng máy, băng/cụm vệ sinh bên phải).
- Mã nguồn đã tách và đẩy lên `src/line34/` (32 phần, 40 MB gồm blob; ghép lại **giống từng byte** file gốc, đã kiểm bằng `cmp`). Dựng lại: `python3 -I tools/build_html.py src/line34 out.html`.
- Chu trình chuẩn **55,1 s**; bảng CT sẽ đổi liên tục → script `tools/optimize_ct.py` / `analyze_ct.py` tái lập số liệu.
- Đo chu kỳ thực: file khách giữ trạng thái trong biến cục bộ `SIM.S` (`t, fed, done, cyc[], log[]`). Đã thêm `tools/make_hook_html.py` (gắn `window.__S`) và `tools/measure_sim.js`. Thử trên SwiftShader chỉ chạy ~0,02 s mô phỏng mỗi giây thực (t=3,4 s sau 2 phút) nên **chưa có số đo chu kỳ**; cần máy có GPU hoặc chủ dự án chạy hộ, hoặc tách vòng cập nhật khỏi render (việc của G3).
- Nguyên lý hoạt động cần so tiếp với CT 55,1 s: cửa 0,9 s (CT: 1,5 s), kéo phôi 1,0 s, gia công theo `(D−2,6)` s với D lấy từ `MT.side`, chu kỳ thanh răng (0,35 + 0,6 + …).
