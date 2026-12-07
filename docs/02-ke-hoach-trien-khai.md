# 02 · Kế hoạch triển khai

> Trạng thái: **bản nháp v0.1 (07/12/2026)**, chờ xác nhận các câu hỏi ở [03](03-cau-hoi-can-chot.md).
> Thời lượng bên dưới là đề xuất theo tuần tương đối (T1, T2…), chưa có deadline từ phía khách hàng.

## 1. Mục tiêu

Mô phỏng chuyển động 3D phương án **dùng cobot tự động cấp phôi cho máy tiện trục Fork Pipe** (Line 4, Astemo Hanoi · PRO2), để:

1. Chứng minh tính khả thi (với tới, va chạm, tải trọng, tốc độ khớp).
2. So sánh chu kỳ và sản lượng với phương án người vận hành (52,5 s/cặp, 8,75 s/SP).
3. Chốt bố trí, thay đổi cần làm trên máy, và danh sách thiết bị.
4. Xuất sản phẩm trình chiếu: file HTML 3D tự chứa, video, ảnh, và báo cáo.

## 2. Phạm vi

| Trong phạm vi | Ngoài phạm vi (mặc định, cần xác nhận) |
|---|---|
| 3 cell cobot (6 máy tiện HS-22, 3 cobot, 3 cụm trung gian, 3 cụm vệ sinh/đo, output) theo PDF `B_NAV2610-02` | Line 1–3 và 2 line Rod (giữ nguyên làm nền) |
| Mô phỏng chuyển động, chu kỳ, va chạm, với tới | Lập trình robot thật, PLC, tích hợp điện |
| Đánh giá an toàn ở mức khái niệm (hàng rào, khu vực, HMI) | Thẩm định an toàn chính thức, chứng nhận |
| Đối chiếu với bottleneck mài và rửa khi có CT | Tối ưu cụm mài và rửa |

## 3. Cách tiếp cận kỹ thuật

1. **Giữ nền Three.js + file HTML tự chứa** (khách đã quen, mở offline). Không đổi công nghệ.
2. **Tách mã khỏi dữ liệu.** File hiện tại 16–18 MB, chủ yếu là GLB base64, Three.js bản build và dữ liệu quỹ đạo. Trong repo giữ `src/` (mã), `data/` (quỹ đạo JSON, sự kiện CSV, cấu hình cell), `assets/` (GLB), và một script `build` gom lại thành 1 file HTML. Như vậy diff trên GitHub đọc được.
3. **Tham số hóa cell cobot.** Hàm `COB` hiện hard-code cặp M1+M2. Chuyển thành `makeCobotCell(cfg)` nhận vị trí đế, máy, tập quỹ đạo, để nhân ra 3 cell.
4. **Kiểm tra khả thi tách khỏi hoạt hình.** Quỹ đạo dùng cho hoạt hình phải được kiểm bằng công cụ mô phỏng robot có động học và giới hạn thật (ví dụ RoboDK có sẵn model Elibot CS66), rồi mới xuất ngược vào HTML.
5. **Nguồn sự thật duy nhất:** thông số chu kỳ nằm trong file dữ liệu, panel và văn bản i18n tính từ đó, không gõ tay.

Cấu trúc repo đề xuất:

```
simulation-solution/
├─ README.md
├─ docs/            kế hoạch, kiểm tra dữ liệu, câu hỏi, nhật ký quyết định
├─ data/            sự kiện chu kỳ, cây PDF, quỹ đạo (JSON), cấu hình cell
├─ tools/           script trích xuất, kiểm tra, build
├─ src/             (giai đoạn 2) mã mô phỏng tách module
├─ assets/          (giai đoạn 2) GLB, ảnh tham chiếu
└─ dist/            (giai đoạn 2) file HTML tự chứa đã build
```

File gốc (PDF 17 MB, 2 HTML 16–18 MB) **không commit trực tiếp** vào nhánh chính; xem Q1 ở file 03 (dùng Git LFS hoặc GitHub Release).

## 4. Các giai đoạn

### G0 · Chốt đầu vào (T1, 3–4 ngày)
- Trả lời các câu hỏi Ưu tiên cao (Q1–Q6, file 03).
- Nhận `COBOT.xlsx`, file CT 31 bước, `LAYOUT FORK PIPE.dwg`, STEP của cobot/tool/máy.
- Chốt model cobot (EC66 hay CS66) và mục tiêu chu kỳ.
- **Đầu ra:** `docs/04-nhat-ky-quyet-dinh.md`, bộ dữ liệu đầu vào đủ.
- **Tiêu chí xong:** mọi giả định mặc định trong file 03 được xác nhận hoặc thay thế.

### G1 · Chuẩn hóa mô hình (T1–T2)
- Đối chiếu PDF phạm vi với mô hình HTML: vị trí, kích thước, tên cụm; lập bảng ánh xạ.
- Chuẩn hóa hệ tọa độ giữa CAD (mm, mô-đun 2.950 mm) và cảnh Three.js của Line 4.
- Thiết lập repo: tách `src/` + `build`, kiểm tra build tái tạo đúng file hiện có (so sánh ảnh chụp).
- **Đầu ra:** bảng ánh xạ PDF ↔ HTML, repo build được, ảnh chụp đối chiếu.
- **Tiêu chí xong:** build ra file HTML khớp file COBOT hiện tại (cùng ảnh, cùng chu kỳ).

### G2 · Kiểm tra khả thi cobot (T2–T4)
- Dựng cell trong công cụ mô phỏng robot có động học thật: với tới tới collet M1/M2, điểm cấp phôi, cụm trung gian.
- Kiểm tra tốc độ khớp, gia tốc, tải trọng (SP 1,25 kg ×2 + tool), va chạm với cửa máy, đài dao, vách.
- Xác nhận các thay đổi giả định trên máy tiện (F4) với nhà cung cấp máy, hoặc tìm phương án không cần sửa máy.
- Tối ưu trình tự: thử các phương án rút ngắn 77 s (xem 4.2 ở file 01): đổi thứ tự phục vụ, lệch pha M1/M2, giảm thời gian chờ SP trong đài dao.
- **Đầu ra:** báo cáo khả thi; quỹ đạo đã kiểm; chu kỳ khả thi thực (có thể khác 77 s).
- **Tiêu chí xong:** mọi khớp ≤ giới hạn catalog; không va chạm; tải ≤ 6 kg kể cả tool; chu kỳ chốt có số.

### G3 · Mô phỏng 3 cell trong HTML (T4–T6)
- Tham số hóa `COB`, nhân thành 3 cell, đặt đúng vị trí theo PDF.
- Cập nhật luồng sản phẩm: băng tải cấp phôi, cụm trung gian, vệ sinh/đo, output, nối với cụm mài.
- Cập nhật panel Cycle time và bottleneck: lấy số từ file dữ liệu, thêm chuỗi i18n JA/VI/EN cho cobot.
- Điều chỉnh các bước trình chiếu (7 bước hiện có) để có phần so sánh người vs cobot.
- **Đầu ra:** `dist/` HTML mô phỏng đầy đủ; ảnh chụp từng bước.
- **Tiêu chí xong:** 3 cell chạy đồng bộ ≥ 10 chu kỳ không lỗi, không va chạm hình học, số liệu panel khớp file dữ liệu.

### G4 · An toàn và bố trí (T6–T7, có thể song song G3)
- Đưa hàng rào, vùng làm việc của cobot, điểm vào của người (cấp phôi, lấy SP) vào mô hình.
- Đánh giá rủi ro mức khái niệm theo ISO 10218-2 và ISO/TS 15066 (cobot dùng tool gắp có cạnh sắc, có thể cần hàng rào dù là cobot); kết quả chỉ để thiết kế, không thay thẩm định chính thức.
- **Đầu ra:** sơ đồ vùng an toàn, danh sách thiết bị an toàn đề xuất.

### G5 · Bàn giao và review (T7–T8)
- Review với khách hàng, thu thập phản hồi, vòng chỉnh sửa tối đa 2 lần.
- Xuất ảnh, video, báo cáo cuối: chu kỳ, sản lượng, so sánh phương án, rủi ro tồn đọng.
- **Đầu ra:** HTML cuối, video, báo cáo, bộ dữ liệu.

## 5. Mốc

| Mốc | Nội dung | Thời điểm đề xuất |
|---|---|---|
| M0 | Đầu vào và quyết định đã chốt | Cuối T1 |
| M1 | Repo build tái tạo được bản hiện tại | Cuối T2 |
| M2 | Báo cáo khả thi cobot (chu kỳ thực) | Cuối T4 |
| M3 | HTML 3 cell chạy đầy đủ | Cuối T6 |
| M4 | An toàn và bố trí | Cuối T7 |
| M5 | Bàn giao | Cuối T8 |

## 6. Tiêu chí nghiệm thu

| Hạng mục | Tiêu chí |
|---|---|
| Khả thi động học | Tốc độ khớp, gia tốc ≤ giới hạn datasheet chính hãng của model chốt |
| Va chạm | Không va chạm cobot–máy–tool–SP trong toàn chu kỳ |
| Tải | Khối lượng SP + tool ≤ payload định mức, có biên an toàn |
| Chu kỳ | Số liệu từ file dữ liệu, khớp với panel và bản báo cáo |
| Sản phẩm | HTML mở offline trên Edge/Chrome mới, 3 ngôn ngữ, ghi video và chụp ảnh hoạt động |

## 7. Rủi ro

| # | Rủi ro | Khả năng | Ảnh hưởng | Cách xử lý |
|---|---|---|---|---|
| R1 | Chu kỳ khả thi thật dài hơn 77 s (do tốc độ khớp, F2) | Cao | Line chậm hơn nữa | Kiểm tra sớm ở G2; chuẩn bị phương án 2 cobot/cặp hoặc đổi tool |
| R2 | Không thể sửa máy tiện như giả định (F4) | Trung bình | Phải đổi bố trí hoặc tool | Hỏi nhà cung cấp máy ở G0; chuẩn bị phương án không sửa khoang |
| R3 | Nhầm model cobot (F3) | Trung bình | Sai tầm với, STEP, tốc độ | Chốt ở G0 |
| R4 | Thiếu CT mài/rửa → sai bottleneck | Cao | Kết luận sản lượng sai | Yêu cầu CT; nêu rõ "chưa đủ dữ liệu" trong báo cáo |
| R5 | Hiệu năng trình duyệt với 3 cell + người | Trung bình | Giật, không trình chiếu được | Có sẵn tùy chọn độ nét; tối ưu mesh; test trên máy phòng họp |
| R6 | File 17 MB, repo nặng, khó review diff | Cao | Chậm phối hợp | Tách src/data/assets, dùng Git LFS cho GLB |
| R7 | Khách thay đổi yêu cầu giữa chừng | Trung bình | Trễ | Nhật ký quyết định, đóng băng yêu cầu sau M0 |

## 8. Cách làm việc (chat và GitHub)

- **Chat:** thảo luận, quyết định nhanh. Mọi quyết định có ảnh hưởng ghi vào `docs/04-nhat-ky-quyet-dinh.md` kèm ngày.
- **GitHub:** nguồn sự thật. Mỗi giai đoạn có 1 issue/milestone; thay đổi qua nhánh `feature/<giai-doan>-<mo-ta>`, gộp bằng pull request.
- Số liệu luôn có script tái lập trong `tools/`; không dán số tay vào tài liệu mà không ghi nguồn.

## 9. Việc tiếp theo (tuần này)

1. Phía dự án trả lời Q1–Q6 ở file 03.
2. Bổ sung `COBOT.xlsx`, CT 31 bước, `LAYOUT FORK PIPE.dwg`, STEP (hoặc đường dẫn).
3. Xác nhận mục tiêu chu kỳ cobot (≤ 52,5 s hay mức khác) và deadline.
4. Claude chuẩn bị G1: dựng repo `src/` + `build` và ảnh chụp đối chiếu.
5. Claude chạy lại quỹ đạo cobot trên công cụ mô phỏng robot để có số tốc độ khớp chắc chắn.
