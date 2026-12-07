# 03 · Câu hỏi cần chốt

Mỗi câu có **giả định mặc định**: nếu không có trả lời, kế hoạch sẽ chạy theo giả định này và ghi vào nhật ký quyết định.

## Ưu tiên cao (cần trước khi vào G2)

| # | Câu hỏi | Vì sao quan trọng | Giả định mặc định |
|---|---|---|---|
| Q1 | File gốc (PDF, 2 HTML) lưu ở đâu trong GitHub? Dùng Git LFS, GitHub Release hay không commit? | Repo nặng, khó review | Không commit file gốc; dùng Release cho bản đã build, LFS cho GLB |
| Q2 | Cobot dùng là **Elite EC66** (PDF) hay **CS66** (mô phỏng)? Có STEP/datasheet chính hãng không? | Quyết định tầm với, tốc độ khớp, kích thước | EC66 theo PDF phạm vi; mô phỏng sửa lại cho khớp |
| Q3 | Mục tiêu chu kỳ cặp máy với cobot là bao nhiêu? (hiện 77 s so với người 52,5 s) | Quyết định phải tối ưu hay chấp nhận | ≤ 52,5 s |
| Q4 | Có `COBOT.xlsx` (CT cobot), file CT 31 bước của người, `LAYOUT FORK PIPE.dwg` không? | Đối chiếu số liệu | Tin số liệu trong file HTML hiện tại |
| Q5 | Khoang gia công máy HS-22 có sửa được không (nới 110 mm, cửa 452 mm, thay đài dao)? Nhà cung cấp máy đã xác nhận chưa? | Mô phỏng hiện giả định sửa máy | Chưa xác nhận; G2 tìm thêm phương án không cần sửa máy |
| Q6 | Deadline, người review phía khách hàng, ngôn ngữ báo cáo? | Lập lịch | 8 tuần từ ngày chốt đầu vào; báo cáo tiếng Việt, UI JA/VI/EN |

## Ưu tiên trung bình

| # | Câu hỏi | Giả định mặc định |
|---|---|---|
| Q7 | Thời gian cắt đầu A/B là 22 s/16 s (i18n) hay 18,7 s/13,3 s (dữ liệu cobot)? Định nghĩa từng con số? | Dùng 18,7 s/13,3 s cho trục chính + thời gian định vị riêng, chờ xác nhận |
| Q8 | CT cụm mài (KC300) và cụm rửa lòng? | Chưa có, bottleneck chỉ tính cụm tiện |
| Q9 | Khối lượng tool gắp (2 × MHZ2-20D + tấm gá) và chi tiết kẹp SP? | Ước 2 kg, thay bằng số thật khi có |
| Q10 | Ý nghĩa cụm `05.J5.1.1` / `01_tool` ở gốc cây PDF và cụm `ISO-60`? | Chưa dùng, bỏ qua cho đến khi có giải thích |
| Q11 | Cấp phôi cho 3 cell: người vẫn cấp vào băng tải, hay cũng tự động? | Người vẫn cấp phôi vào băng tải như hiện tại |
| Q12 | Yêu cầu an toàn: hàng rào cứng hay cảm biến vùng? Tiêu chuẩn công ty áp dụng? | Hàng rào có cửa liên động như PDF (nhóm `14.SAFETY`) |

## Ưu tiên thấp

| # | Câu hỏi | Giả định mặc định |
|---|---|---|
| Q13 | Có cần mô phỏng sự cố (kẹt phôi, dừng máy, lỗi cobot) không? | Không, chỉ chu kỳ chuẩn |
| Q14 | Có cần xuất video cho từng cell hay chỉ toàn line? | Toàn line + 1 cell cận cảnh |
| Q15 | Cần thêm Line nào dùng cobot ngoài Line 4 không? | Chỉ Line 4 |
