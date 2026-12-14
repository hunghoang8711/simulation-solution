# 03 · Câu hỏi cần chốt

## Đã trả lời (07/12/2026)

| # | Trả lời của chủ dự án |
|---|---|
| Q1 | Nhờ tư vấn phương án lưu trữ; được phép lưu HTML lên GitHub. Tư vấn ở [02 mục 3](02-ke-hoach-trien-khai.md) |
| Q2 | Thiết kế theo **CS66** (3D PDF EC66 và CS66 giống nhau) |
| Q3 | Dùng Time chart v02 (đã gửi) |
| Q4 | Tìm số liệu từ 2 file HTML; bản mới chỉ còn 1 công nhân cấp phôi vào băng tải tách phôi input, bỏ 3 công nhân cấp máy tiện |
| Q5 | Máy theo 3D PDF; giữ đài dao, thêm bar puller kéo SP ra trước một nửa và đẩy phôi vào collet; cobot chỉ cấp SP vào một nửa collet |
| Q6 | Chỉ cần file HTML tương tự file tham khảo với chu trình tự động mới |
| Q19 | **Chốt theo bảng xlsx Time chart v02: chu kỳ 53,1 s.** Sẽ gửi lại STEP 3D các cụm sau |
| Q7, Q8 | Hết hiệu lực/đã trả lời: gia công 22 s / 16,6 s theo CT v02; HTML không có CT mài/rửa (file 05 mục 5) |
| Q9–Q12 | Cobot tool 2,4 kg + phụ kiện 1 kg theo đề xuất Nam Việt (file 05); các câu còn lại chuyển xuống dưới |

## Câu hỏi mới (Q16–Q22)

| # | Câu hỏi | Giả định mặc định |
|---|---|---|
| Q16 | Repo hiện **public**. Chuyển sang private được không? | Không đưa file gốc/blob/HTML build lên cho đến khi private |
| Q17 | "Cycle time 42,5 s/2 máy tiện" trong đầu bài là mục tiêu, số hiện tại hay nhầm? (CT phương án: 53,1 s) | Bỏ qua 42,5 s; so sánh với 52,5 s của người |
| Q18 | Thời gian bar puller (kéo SP ra, đẩy phôi vào) cho mỗi lần cấp? Time chart ghi chưa tính | Chưa cộng thêm vào chu kỳ; hoạt hình chạy trong khoảng cửa mở |
| Q20 | Có STEP/GLB của máy, cobot, các cụm? Mesh trong PDF 3D (U3D nén) không trích trực tiếp được | Tái dùng mô hình máy trong HTML; dựng cụm mới theo kích thước |
| Q21 | Ba cell chạy lệch pha (1/3 chu kỳ) hay cùng pha? | Lệch 1/3 chu kỳ để SP ra đều |
| Q22 | Giữ các line L1–L3 và Rod trong cảnh như file hiện tại? Hiển thị model K73P hay K89L? | Giữ nguyên toàn nhà máy; K73P (phôi 339 mm) |

## Các câu hỏi cũ còn hiệu lực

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

## Câu hỏi mới sau khi nhận file tham khảo Line 3,4 FP (14/12/2026)

| # | Câu hỏi | Giả định mặc định |
|---|---|---|
| Q23 | Bản giao theo phương án nào: băng tải + 1 công nhân (Nam Việt ver 3.0) hay gantry cấp phôi (file tham khảo)? | Băng tải + 1 công nhân theo Q4, tham khảo gantry chỉ để lấy cơ cấu chung |
| Q24 | Phạm vi: Line 4 hay Line 3+4? | Line 4 |
| Q25 | Có được dùng lại hình học đã giải mã trong file tham khảo (`tg4blob`) và mô hình CS66/MHZ2/KK100 không? | Có, nếu khách/chủ dự án đồng ý |
| Q26 | Cobot ở máy tiện: CS66 hoàn toàn (Q2) hay có ô EC66 như tham khảo? | CS66 |
| Q27 | Có giữ người ở bàn (thay xe, thay tip mỗi 300 SP) và vùng camera AI vàng/đỏ như tham khảo? | Giữ vùng camera AI; thay tip là tuỳ chọn |

**Đã trả lời 14/12/2026:** Q23 = theo file khách (gantry); Q24 = khu vực Line 4 như ảnh; Q25 = được dùng lại toàn bộ; Q16 = chưa private, private sau khi xong dự án; CT = 55,1 s. Q26, Q27 chưa trả lời (mặc định theo file khách vì file khách là bản mới nhất).
