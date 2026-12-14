# 01 · Kiểm tra dữ liệu đầu vào

> Ngày kiểm tra: 07/12/2026 · Phạm vi: 2 file HTML mô phỏng + 1 file PDF 3D + 1 ảnh mặt bằng Line 4.
> Mọi số liệu dưới đây được trích trực tiếp từ file (có script tái lập trong `tools/`), trừ khi ghi rõ là **suy luận** hoặc **tra cứu ngoài**.

> **Cập nhật 07/12/2026:** sau khi nhận đề xuất Nam Việt ver 3.0 và Time chart v02, các mục F1 (cobot 77 s), F2, F4 (sửa khoang máy), F6 đã được thay thế; F3 đã chốt CS66. Xem [05](05-phan-tich-de-xuat-ver03-va-ct.md) và [bảng quan hệ ở mục 6](05-phan-tich-de-xuat-ver03-va-ct.md).

## 1. Tóm tắt

| # | Phát hiện | Mức độ |
|---|-----------|--------|
| F1 | Chu kỳ cobot trong mô phỏng là **77 s/cặp máy** so với **52,5 s** của người vận hành. Line sẽ từ 8,75 s/SP xuống **12,83 s/SP** (+46,7%). | Cao |
| F2 | Quỹ đạo cobot trong mô phỏng có tốc độ khớp trung bình lên tới 179 / 188 / 223 / 246 / 285 / 207 °/s (J1–J6), **vượt giới hạn catalog** của CS66 ở nhiều khớp. 77 s có thể là con số lạc quan. | Cao |
| F3 | PDF ghi cobot là **EC66** (`EC___EC66_V1_2.STEP`), mô phỏng HTML dùng **CS66** (tên mesh `CS66-*`). Hai tên model khác nhau (catalog công khai cùng 6 kg, tầm với 914 mm), cần xác nhận model thật và lấy STEP/datasheet chính hãng. | Cao |
| F4 | Mô phỏng cobot **giả định sửa máy tiện** (mở rộng khoang gia công 110 mm, hành trình cửa 400 → 452 mm, thay đài dao bằng mô hình tự dựng). Chưa có xác nhận từ nhà cung cấp máy. | Cao |
| F5 | Chỉ **1 trong 3 cell cobot** (cặp M1+M2 Line 4) được mô phỏng. PDF phạm vi có 3 cobot. | Trung bình |
| F6 | Thời gian cắt: i18n ghi đầu A 22 s / đầu B 16 s (= 38 s), dữ liệu cobot có trục chính chạy 18,7 s + 13,3 s (= 32 s). Chưa rõ hai con số cùng định nghĩa hay không. | Trung bình |
| F7 | Chưa có CT cụm mài và cụm rửa, nên chưa chốt được bottleneck toàn line. | Trung bình |
| F8 | Văn bản i18n (JA/VI/EN, 105 khóa) **giống hệt nhau** ở 2 file HTML: chưa có chuỗi nào về cobot, panel vẫn mô tả chu kỳ người. | Thấp |
| F9 | Thiếu file nguồn: `COBOT.xlsx` (CT cobot), file CT 31 bước của người, `LAYOUT FORK PIPE.dwg`, các file STEP, tài liệu an toàn. | Trung bình |

Hai file HTML đều mở được, không có lỗi JavaScript (kiểm tra bằng Chromium headless, chỉ có cảnh báo hiệu năng WebGL của môi trường kiểm thử).

## 2. File PDF 3D (`fork-pipe.pdf`)

- 1 trang A4, 17,5 MB. Trang chỉ hiển thị **ảnh xem trước** (các quả cầu màu); mô hình thật là 1 annotation 3D dạng **U3D** (17,5 MB, không nén). Phải mở bằng Adobe Acrobat/Reader mới thấy mô hình.
- Viewport mặc định `vport1`, hệ đơn vị suy ra là **mm** (khoảng cách giữa các mô-đun đều là 2.950; HTML cũng dùng mm).
- Cây lắp ráp: **6.769 node** = 2.267 group + 4.501 model + 1 view. Cụm gốc `B_NAV2610-02` có 6.724 node con cháu, chia thành 7 cụm:

| Cụm trong PDF | Số node | Vai trò (suy ra từ tên và linh kiện) |
|---|---:|---|
| `01.BT-IN-OUTPUT-MAY-TIEN` | 2.550 | Băng tải con lăn vào/ra máy tiện (input/output, động cơ, khung chân), kèm `0.PHOI` (phôi min/max) |
| `05.cum-ve-sinh_do` | 1.923 | 3 cụm vệ sinh + đo (`03.CUM-DO`, `02.CUM-VE-SINH`, `01.transfer`, `01.input-cum-do`, khung) |
| `0.MAY-KH` | 681 | 6 máy tiện `Hs22_tongtai` (3 + 3), băng tải tách phôi/cấp phôi `0.BT_tach-phoi_kh-CAP` (xích CHET60-80, nhông SPA) |
| `14.SAFETY_TU-DIEN.1` | 609 | Tủ điện, HMI, camera CCTV, bàn PC, thiết bị an toàn |
| `03.COBOT` | 261 | **3 cobot EC66** (mỗi cái kèm chân đế `02_chan_de`) |
| `06.OUTPUT` | 484 | Cụm nâng-hạ (xylanh MY1B25-400L), băng tải dọc `02.BT-DOC`, băng tải công đoạn sau |
| `02.CUM-TRUNG-GIAN` | 209 | 3 cụm trung gian: cụm nâng, xylanh CDQSB16-50, dẫn hướng E-GMLG15-300, cảm biến E3Z-D61 |

Ngoài cụm gốc còn có `05.J5.1.1` (39 node, gồm `01_tool`, `COBOT`, `0.SP`) đặt ở mức gốc, và `ISO-60` (model nhãn). Ý nghĩa tên "J5" chưa rõ, cần xác nhận.

**Mô-đun lặp:** các cụm tiện, trung gian, vệ sinh-đo, cobot đều lặp **3 lần với bước 2.950 mm** (suy ra từ tọa độ cục bộ: 0 / 2.940 / 5.890; 5.633 / 8.583 / 11.533; 22.092 / 25.042). Kết hợp với 6 máy tiện, 3 cobot, 3 cụm trung gian, 3 cụm vệ sinh-đo, **suy luận**: phạm vi = 3 mô-đun, mỗi mô-đun gồm 2 máy tiện đối diện + 1 cobot + 1 cụm trung gian + 1 cụm vệ sinh/đo.

**Tool gắp (`01_tool`):** mỗi tool có 2 cụm `01-GRIPPER-01` gồm kẹp song song dòng MHZ2-20D (mã `MHZ2-20D-M9BL`) và `PZ-G101_102`. Khớp với mô phỏng HTML (tool 2 xylanh kẹp song song G1/G2).

Cây 3 cấp đầy đủ nằm ở `data/pdf_assembly_tree.json`.

## 3. Hai file HTML mô phỏng

### 3.1 So sánh

| | `MÔ_HÌNH_3D_1.html` | `MÔ_HÌNH_3D_-_COBOT.html` |
|---|---|---|
| Kích thước | 16,5 MB | 18,2 MB |
| Công nghệ | Một file tự chứa, Three.js, 6 GLB nhúng (công nhân, clip chuyển động, motion, drill, rod, fp56) | Giống file 1 |
| Phạm vi cảnh | Toàn nhà máy: 4 line Fork Pipe (L1–L4) + 2 line Rod | Giống file 1 |
| Công nhân | Đầy đủ, chu kỳ 52,5 s/OP | Cặp M1+M2 Line 4 không còn công nhân, thay bằng cobot |
| Khác biệt | – | + module `COB` (~150 dòng mã, 1,67 MB dữ liệu quỹ đạo) + 3 chỗ vá luồng sản phẩm ở Line 4 + gọi `COB(dt)` trong vòng lặp |
| i18n | 105 khóa × 3 ngôn ngữ | Giống hệt, chưa thêm chuỗi cobot |

File COBOT = file 1 + module cobot. Mọi thay đổi khác nhỏ, nên **file 1 là nền chung, file COBOT là nhánh phát triển**.

### 3.2 Dữ liệu nền (người vận hành, Line 4)

- 6 máy tiện HS-22 · 3 OP (mỗi OP chạy 2 máy đối diện); 3 máy mài vô tâm KOYO KC300; 1 hệ thống rửa lòng.
- SP Ø26 × 300 mm. Khối lượng phôi thép ≈ 1,25 kg (tính: π·13²·300·7,85 g/cm³).
- Chu kỳ cặp máy 52,5 s: OP thao tác 36,5 s, chờ máy 16 s. Máy gia công đầu A 22 s, đầu B 16 s.
- 3 cụm × 2 SP / 52,5 s = **8,75 s/SP**. Mài và rửa chưa có CT.
- Nguồn tham chiếu nêu trong file: `LAYOUT FORK PIPE.dwg` (mặt bằng, Bắc ↑), file CT 31 bước.

### 3.3 Mô hình cobot trong file COBOT

- Cobot **Elite CS66** (động học lấy từ trục ổ trục trong file STEP), đế tại (−6480,5 ; 700 ; 20) mm, chân đế ống Ø110 × 700 mm.
- Tool: tấm gá + 2 xylanh kẹp song song G1/G2, má kẹp rộng 30 mm, kẹp SP Ø26.
- Nguồn CT: `COBOT.xlsx`, chu kỳ **77 s**, 91 đoạn quỹ đạo: 69 đoạn chuyển động (35,4 s) và 22 đoạn dừng (41,6 s).
- Giả định thay đổi máy tiện (cần xác nhận thật, xem F4): M2 dịch −443 mm theo x; nới khoang gia công 110 mm phía trong, 52 mm phía ngoài; hành trình cửa 452 mm; đài dao thật bị cắt bỏ và thay bằng đài dao hoạt hình (đầu đẩy, tool gắp 2 má, dao tiện); bỏ bàn dưỡng kiểm tra của cặp 1.

Lịch sự kiện đầy đủ (cửa máy, trục chính, kẹp, nạp/rút) nằm ở `data/cobot_cycle_events.csv`.

## 4. Phân tích chu kỳ

### 4.1 So sánh người vs cobot (cặp M1+M2)

| Chỉ số | Người | Cobot | Chênh |
|---|---:|---:|---:|
| Chu kỳ cặp máy | 52,5 s | 77 s | +24,5 s (+46,7%) |
| SP/chu kỳ (1 cặp) | 2 | 2 | – |
| Nhịp line (3 cặp) | 8,75 s/SP | 12,83 s/SP | +4,08 s |
| Sản lượng lý thuyết (OEE 100%) | 411 SP/giờ | 280 SP/giờ | −131 SP/giờ |

Sản lượng chỉ tính cụm tiện, chưa tính mài và rửa (chưa có CT).

### 4.2 Cấu trúc 77 s

Mỗi máy: nạp phôi → rút SP = **51,7 s** (gần bằng chu kỳ người). SP đã xong **chờ cobot lấy thêm 18,7 s (M1) / 18,5 s (M2)**. Trục chính chỉ chạy 32 s/77 s. Cobot đứng ở tư thế chờ **16,1 s** (từ 60,9 s đến 77 s) trong khi SP của M1 đã sẵn sàng từ 61,9 s.

Đây là **giả thuyết cần kiểm chứng**, chưa phải kết luận: sắp xếp lại thứ tự phục vụ hai máy, lệch pha M1/M2 hoặc dùng tool 2 vị trí có thể rút ngắn chu kỳ. Mục tiêu đặt ra cho giai đoạn tối ưu: không dài hơn 52,5 s (bằng người) hoặc mức khách hàng chấp nhận.

### 4.3 Kiểm tra tốc độ khớp

Tốc độ khớp trung bình lớn nhất theo đoạn (quãng đường khớp theo đa tuyến ÷ thời gian đoạn), tính từ `TJ.S`:

| Khớp | J1 | J2 | J3 | J4 | J5 | J6 |
|---|---:|---:|---:|---:|---:|---:|
| Trong mô phỏng (°/s) | 179 | 188 | 223 | 246 | 285 | 207 |
| Catalog CS66 (°/s) | 180 | 180 | 150 | 230 | 230 | 230 |

Catalog: payload 6 kg, tầm với 914 mm, lặp lại ±0,03 mm, tốc độ khớp 180/150/230 °/s, TCP tối đa 2,8 m/s. Nguồn: [datasheet CS66 (Neobotix)](https://www.neobotix-robots.com/fileadmin/images/downloads/Datenb%C3%A4tter/CS66_Datasheet.pdf) và [EC66 (Qviro)](https://qviro.com/product/elibot/ec66/specifications). Nguồn thứ ba, cách gán 180/150/230 cho J1–J2/J3/J4–J6 là **suy đoán** của nguồn; cần đối chiếu datasheet chính hãng Elite Robots. Kết luận sơ bộ: J3, J4, J5 vượt giới hạn, nên 77 s chưa đáng tin cho đến khi chạy lại bằng mô phỏng động học robot thật.

Tải trọng: 2 SP × 1,25 kg = 2,5 kg; còn dư khoảng 3,5 kg cho tool (khối lượng tool chưa có số liệu).

## 5. Dữ liệu còn thiếu

Xem danh sách câu hỏi kèm giả định mặc định ở [03-cau-hoi-can-chot.md](03-cau-hoi-can-chot.md).

## 6. Tái lập

```bash
python3 -I tools/extract_u3d_tree.py  <fork-pipe.pdf>   data/pdf_assembly_tree.json
python3 -I tools/extract_cobot_data.py <MÔ_HÌNH_3D_-_COBOT.html> data/cobot_cycle_events.csv
```
