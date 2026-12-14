# 07 · Kinh nghiệm rút ra (cập nhật 14/12/2026)

## Làm việc với file lớn
- HTML tự chứa 18–41 MB: tách theo dòng dài (`tools/split_html.py`), commit phần text, blob giữ ngoài; ghép lại phải **giống từng byte** (`tools/build_html.py`, kiểm bằng sha256).
- Dòng rất dài (bundle, GLB base64) làm Read/grep hỏng: thay bằng `/*LONGLINE …*/` khi đọc mã.
- Bundle `tg4blob` = zlib → base64; giải mã bằng Python (`-I`) để lấy mesh. Luôn giải nén file khách vào thư mục riêng, đặt script chỗ khác.
- Kiểm tra tải trang bằng Playwright + SwiftShader: cảnh báo GPU là bình thường; chỉ lỗi `pageerror` mới đáng lo.

## 3D PDF
- Cây nút U3D đọc được (6.769 nút); mesh nén CLOD không rút trực tiếp được bằng công cụ có sẵn. Cách nhanh nhất là dùng bản đã giải mã trong file tham khảo.
- Ghép phép biến đổi cục bộ U3D tự làm dễ sai toạ độ thế giới: chỉ tin bước đẩy cục bộ (pitch 2.950 mm).

## Bảng CT (Excel)
- Đọc đúng **ô Excel**, không theo STT (hàng Excel = STT + 2). Người dùng đã nhầm E4/E14 → E6/E16.
- Chu kỳ nhỏ nhất = vòng cứng mỗi máy (cửa 4×1,5 + cobot trong cửa 10,5 + gia công 38,6 = 55,1 s); chỉnh điểm start không giảm được. Giải bằng ràng buộc sai phân (Bellman-Ford) rồi kiểm lại bằng LibreOffice recalc.
- Luôn kiểm quy tắc "cửa mở sau khi cobot đến": bản gốc E6=4/E16=18 vi phạm 1 chỗ.

## Quy trình
- Trước khi dựng mô hình, chốt **phương án** (băng tải vs gantry) — hai tài liệu khách đưa khác nhau.
- Repo đang **public**: không đẩy file gốc của khách/nhà cung cấp, STEP, GLB, HTML gốc.
- Quyết định lưu ở docs/04, câu hỏi mở ở docs/03; mỗi lần nhận file mới → ghi phân tích vào `docs/0x`.
- Datasheet từ web bên thứ ba (tốc độ khớp CS66) không đủ tin; lấy từ nhà sản xuất khi chốt.
