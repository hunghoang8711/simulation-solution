# 02 · Kế hoạch triển khai

> Trạng thái: **v0.2 (07/12/2026)**. Cập nhật sau khi chủ dự án trả lời Q1–Q6 và gửi đề xuất Nam Việt ver 3.0 + Time chart v02 (xem [05](05-phan-tich-de-xuat-ver03-va-ct.md)).
> Thời lượng là đề xuất theo tuần tương đối, chưa có deadline.

## 1. Mục tiêu và phạm vi (đã chốt)

**Sản phẩm cần làm:** một file HTML 3D tương tự file tham khảo (`MÔ_HÌNH_3D_-_COBOT.html`), trong đó **Line 4 chạy theo phương án tự động mới**:

- 6 máy tiện HS-22 (3 cặp), mỗi cặp 1 cobot **Elite CS66**, giữ đài dao, thêm cửa tự động và bar puller.
- Chỉ còn **1 công nhân** cấp phôi vào băng tải tách phôi input; 3 công nhân cấp máy tiện bỏ.
- Chu trình theo Time chart v02, **chốt 53,1 s theo bảng** (xung đột 2 s ở máy xử lý theo mục 6 R1; xem file 05).
- Hình học máy theo 3D PDF; sản phẩm ống Ø26,08/Ø19, K73P.

**Ngoài phạm vi:** phân tích khả thi bằng phần mềm robot chuyên dụng (RoboDK…), lập trình robot/PLC, thẩm định an toàn chính thức, tối ưu mài/rửa. Chỉ làm kiểm tra tầm với và giới hạn khớp bằng script (G2).

## 2. Quyết định đã chốt

| Câu | Quyết định |
|---|---|
| Q2 | Model **CS66** (3D PDF của EC66 và CS66 giống nhau) |
| Q3, Q19 | CT chốt theo bảng xlsx Time chart v02 (53,1 s) |
| Q4 | Bỏ 3 OP cặp máy tiện, giữ 1 OP cấp phôi; mài/rửa lấy từ HTML hiện tại (chỉ có tham số hoạt hình, chưa có CT, xem file 05 mục 5) |
| Q5 | Máy theo 3D PDF; giữ đài dao, thêm bar puller kéo SP ra trước một nửa và đẩy phôi vào collet; cobot chỉ cấp SP vào một nửa collet |
| Q6 | Chỉ cần file HTML mô phỏng với chu trình tự động mới |

## 3. Lưu trữ file trên GitHub (tư vấn Q1)

Hiện repo là **public**, trong khi nội dung gồm tài liệu của khách hàng (Astemo) và nhà cung cấp (Nam Việt).

**Khuyến nghị:**

1. **Chuyển repo sang private** trước khi đưa thêm bất cứ thứ gì. Việc này chỉ chủ repo làm được (Settings → Danger Zone → Change visibility). Nội dung đã push trước đó (kế hoạch, dữ liệu trích xuất) vẫn đang công khai cho đến khi đổi.
2. **Mã nguồn dạng văn bản** (`src/`) commit như hiện nay, để diff đọc được.
3. **Blob nhị phân** (mô hình GLB nhúng, ~16 MB, ít thay đổi): commit thẳng vào `assets/` **một lần**, không dùng Git LFS (thêm bước cài đặt, ít lợi ích ở dung lượng này).
4. **File HTML đã build** (18 MB): chỉ commit vào `dist/` ở các **mốc bàn giao** (khoảng 3–5 lần), không commit mỗi lần build. Mỗi bản thêm ~18 MB vào lịch sử, giới hạn mềm của GitHub là 50 MB/file, cứng 100 MB/file.
5. **Tài liệu gốc của khách/nhà cung cấp** (PDF Nam Việt, xlsx, PDF 3D): để trong `docs/reference/`, chỉ khi repo là private.

Đến khi repo private, tôi **không push** blob, file gốc và HTML build.

## 4. Cách tiếp cận kỹ thuật

1. Giữ Three.js + một file HTML tự chứa. Nền là file COBOT đã tách ở `src/cobot/`.
2. Hoạt hình theo **dữ liệu**: CT v02 → bảng sự kiện/điểm dạy → quỹ đạo. Panel và văn bản lấy số từ dữ liệu.
3. Quỹ đạo cobot mới: điểm dạy theo từng bước CT, giải động học ngược bằng script trong `tools/` (dùng cùng động học CS66 đã có trong `COB`), kiểm tra tầm với 914 mm và giới hạn khớp, xuất bảng `TJ.S` mới.
4. Tham số hóa `COB` thành hàm tạo cell, nhân thành 3 cell.
5. Hình học: dùng lại mô hình sẵn có trong HTML cho máy tiện và dựng mới theo kích thước (băng tải 2 tầng, cụm trung gian, vệ sinh-đo, output, CCTV, tủ). **Rủi ro:** mesh trong PDF 3D (U3D nén CLOD) không trích trực tiếp được bằng công cụ sẵn có; cần STEP/GLB xuất từ CAD, hoặc dựng theo kích thước (xem Q20).

## 5. Các giai đoạn

| GĐ | Nội dung | Đầu ra | Thời lượng đề xuất |
|---|---|---|---|
| G0 | Chốt câu hỏi mở (file 03: Q16–Q22) | Nhật ký quyết định cập nhật | 2–3 ngày |
| G1 | Chuẩn hóa: tách mã (**xong**), bảng ánh xạ PDF ↔ HTML, ảnh chụp đối chiếu | `src/`, bảng ánh xạ | 2–3 ngày |
| G2 | Thiết kế chu trình: CT → timeline; điểm dạy; IK; kiểm tra tầm với/giới hạn khớp | `data/` timeline + quỹ đạo, báo cáo kiểm tra | 3–5 ngày |
| G3 | Dựng hình học và hoạt hình 3 cell (máy + cửa + bar puller, cobot, trung gian, vệ sinh-đo, băng tải, output, an toàn) | HTML chạy đủ chu trình | 1,5–2 tuần |
| G4 | Giao diện: panel Cycle time, JA/VI/EN, các bước trình chiếu, so sánh người vs cobot | HTML hoàn chỉnh | 3–4 ngày |
| G5 | QA, review với chủ dự án, vòng sửa, bàn giao | `dist/`, ảnh/video | 3–5 ngày |

Tổng ước tính **khoảng 4–5 tuần**, ngắn hơn bản v0.1 vì bỏ phần khả thi bằng phần mềm robot.

### Tiêu chí hoàn thành từng giai đoạn

- **G2:** mọi điểm dạy trong tầm 914 mm; tốc độ khớp ≤ giới hạn catalog (kiểm lại bằng datasheet chính hãng); từng bước khớp thời lượng trong CT.
- **G3:** 3 cell chạy ≥ 10 chu kỳ liên tục, không xuyên hình học (kiểm bằng ảnh chụp theo các bước), SP đi hết từ băng tải tách phôi đến băng tải dốc.
- **G4:** số trên panel khớp file dữ liệu; chuỗi JA/VI/EN đủ khóa (script kiểm tra có sẵn).
- **G5:** mở được offline trên Edge/Chrome, ghi video và chụp ảnh chạy.

## 6. Rủi ro

| # | Rủi ro | Xử lý |
|---|---|---|
| R1 | CT 53,1 s có xung đột 2 s ở hai máy (tối thiểu 55,1 s nếu giữ trình tự) và chưa tính bar puller | Mô phỏng đúng bảng 53,1 s, rút gia công hiển thị 2 s ở hai đoạn xung đột; ghi chú trong tài liệu; đối chiếu Nam Việt; xin thời gian bar puller (Q18) |
| R2 | Không trích được mesh từ PDF 3D | Xin STEP/GLB; dự phòng dựng theo kích thước |
| R3 | Số "42,5 s/2 máy" trong đầu bài khác 53,1 s | Hỏi chủ dự án (Q17) |
| R4 | Hiệu năng trình duyệt với 3 cell | Giữ tùy chọn độ nét; tối ưu mesh |
| R5 | Repo public lộ tài liệu khách hàng | Chuyển private (Q16) |
| R6 | Thiếu CT mài/rửa | Giữ cách hiển thị hiện tại (ghi "chưa có CT") |

## 7. Cách làm việc

- Chat để thảo luận; quyết định ghi vào `docs/04-nhat-ky-quyet-dinh.md`.
- Mỗi giai đoạn một nhánh `feature/<gd>-<mo-ta>`, gộp bằng pull request.
- Số liệu có script tái lập trong `tools/`.

## 8. Việc tiếp theo

1. Chủ dự án: chuyển repo sang private (Q16) và trả lời Q17–Q22 (file 03).
2. Claude: bảng ánh xạ PDF ↔ HTML và ảnh đối chiếu (G1), rồi timeline + quỹ đạo từ CT v02 (G2).

## 9. Cập nhật 14/12/2026 — mục tiêu giao hàng

Khách muốn nhận **giải pháp dạng file HTML chuyển động** giống `Line 3,4 FP.html` (docs/06). Điều chỉnh kế hoạch:
- G1 (tách mã): thêm bước tách file tham khảo cục bộ (không commit) để đọc mã; commit chỉ khi repo private.
- G2: dựng HTML nền từ hình học PDF đã giải mã (nếu Q25 được đồng ý) thay vì tự rút U3D; giữ mô hình CS66/MHZ2 có sẵn.
- G3: chuyển động theo phương án đã chốt ở Q23; đo chu kỳ thực (thêm hook `window.__sim`) và đối chiếu CT v02 (53,1/55,1 s).
- Cần chốt trước khi dựng: Q16 (repo private), Q23–Q27, và 53,1 vs 55,1 s.
