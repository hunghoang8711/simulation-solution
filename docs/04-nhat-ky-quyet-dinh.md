# 04 · Nhật ký quyết định

Ghi mọi quyết định có ảnh hưởng đến phạm vi, thông số hoặc kế hoạch. Mới nhất ở trên.

| Ngày | Quyết định | Lý do | Người chốt |
|---|---|---|---|
| 14/12/2026 | (1) Bản mới nhất = file khách "Line 3,4 FP.html" (gantry + 3 cobot Line 4). (2) Phạm vi cập nhật chính = khu vực Line 4 như ảnh (gantry cấp phôi, 3 cặp tiện, 3 cobot, băng tải/cụm vệ sinh phía phải). (3) Được dùng lại toàn bộ dữ liệu/mô hình trong file khách; nguyên lý hoạt động phải kiểm kỹ và có thể thay đổi liên tục. (4) **Chu trình mô phỏng theo 55,1 s**; bảng CT cập nhật liên tục. (5) Cứ đẩy dữ liệu lên GitHub (kể cả blob); chuyển private sau khi hoàn thành dự án | Trả lời Q23–Q25, Q16, 53,1 vs 55,1 | Chủ dự án |
| 14/12/2026 | Nhận file tham khảo khách "Line 3,4 FP.html" (phương án mới nhất, yêu cầu gửi lại giải pháp dạng chuyển động). Phân tích ở docs/06; không commit file gốc (repo public). Chưa đổi phạm vi cho đến khi trả lời Q23–Q27 | Yêu cầu của chủ dự án | Chờ chủ dự án chọn |
| 07/12/2026 | Kiểm tra lại CT với E6/E16 (Excel) tự do: chu kỳ nhỏ nhất vẫn **55,1 s** (vòng máy 6,0 + 10,5 + 38,6); đề xuất E6 = 3,0 s, E16 = 17,9 s (tính lại bằng Excel đã kiểm chứng). Muốn 53,1 s phải cắt 2,0 s mỗi vòng máy (docs/05 mục 8) | Chủ dự án yêu cầu kiểm tra | Chờ chủ dự án chọn |
| 07/12/2026 | Phạm vi sản phẩm: chỉ file HTML mô phỏng Line 4 theo phương án tự động mới; bỏ phần khả thi bằng phần mềm robot, chỉ kiểm tầm với/giới hạn khớp bằng script | Q6 | Chủ dự án |
| 07/12/2026 | **CT chốt theo bảng xlsx Time chart v02: 53,1 s/cặp máy (8,9 s/SP).** Bảng có xung đột 2 s (máy 1 đầu 2 xong 59,1 s so với cửa mở 57,1 s; máy 2 đầu 1 xong 73,1 s so với 71,1 s). Mặc định khi mô phỏng: giữ đúng thời điểm trong bảng, rút phần gia công hiển thị 2 s ở hai đoạn đó (trục chính dừng khi cửa mở). Cần đối chiếu lại với Nam Việt | Q19 | Chủ dự án (xung đột: chờ xác nhận) |
| 07/12/2026 | Chủ dự án sẽ gửi lại STEP 3D các cụm; gửi qua khung chat, nén ZIP, ưu tiên GLB; không lên GitHub khi repo còn public | Q20 | Chủ dự án |
| 07/12/2026 | Dùng cobot CS66; máy theo 3D PDF; giữ đài dao + bar puller; cobot cấp SP vào một nửa collet | Q2, Q5 | Chủ dự án |
| 07/12/2026 | Chỉ còn 1 công nhân cấp phôi vào băng tải tách phôi; bỏ 3 OP cặp máy tiện | Q4 | Chủ dự án |
| 07/12/2026 | Lưu trữ: repo private, blob commit 1 lần ở `assets/`, HTML build chỉ ở mốc bàn giao; không dùng LFS | Q1 (tư vấn); repo hiện public | Đề xuất, chờ xác nhận |
| 07/12/2026 | G1: tách HTML thành `src/cobot/` bằng `tools/split_html.py`, ghép lại bằng `tools/build_html.py`; blob GLB và thư viện không commit | Giữ repo nhẹ (commit 2,5 MB/18 MB), diff đọc được; build đồng nhất từng byte | Đề xuất, chờ xác nhận Q1 |
| 07/12/2026 | Dự án làm việc trên chat và repo GitHub; kế hoạch lưu ở `docs/` | Yêu cầu của chủ dự án | Chủ dự án |
| 07/12/2026 | Giữ nền Three.js + HTML tự chứa; file HTML 3D số 1 là nền chung, file COBOT là nhánh phát triển | File COBOT = file 1 + module cobot | Đề xuất, chờ xác nhận |
