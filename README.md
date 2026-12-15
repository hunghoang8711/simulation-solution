# simulation-solution

Mô phỏng chuyển động 3D phương án **cobot tự động cấp phôi cho máy tiện trục Fork Pipe** (Line 4, Astemo Hanoi · PRO2).

## Trạng thái (07/12/2026)

- Đã kiểm tra dữ liệu đầu vào (2 HTML mô phỏng, 1 PDF 3D, ảnh mặt bằng).
- Kế hoạch triển khai: bản nháp v0.1, chờ trả lời các câu hỏi ưu tiên cao.
- Đã nhận đề xuất Nam Việt ver 3.0 và Time chart v02: phạm vi chốt = file HTML mô phỏng Line 4 tự động (3 cobot CS66, 1 công nhân cấp phôi). Kế hoạch v0.2.
- **Repo đang public**: cần chuyển private trước khi đưa tài liệu gốc/blob lên (xem docs/02 mục 3).
- G1 (chuẩn hóa mô hình) đang làm: đã tách `src/cobot/` và build tái tạo đúng từng byte; còn bảng ánh xạ PDF ↔ HTML.

## Điểm chính cần biết

- CT phương án tự động **chốt theo bảng xlsx: 53,1 s/cặp máy → 8,9 s/SP**; kiểm tra cho thấy máy chưa kịp gia công ở chu kỳ kế tiếp (thiếu 2 s) nên tối thiểu **55,1 s → 9,18 s/SP**; chưa tính bar puller.
- Đầu bài ghi "42,5 s/2 máy tiện", khác 53,1 s: cần làm rõ.
- Cobot **CS66** (đã chốt); SP là ống Ø26,08/Ø19 dài 337,5 mm, không phải thanh đặc Ø26×300 như mô phỏng cũ.
- Mô phỏng cũ (77 s, 1 cell) bị thay thế; cần dựng 3 cell theo CT mới.

## Tài liệu

- `docs/06-phan-tich-ban-tham-khao-line34.md` — phân tích file tham khảo của khách (Line 3,4 FP), 14/12/2026
- `docs/07-kinh-nghiem.md` — kinh nghiệm rút ra
- `docs/08-cach-hoat-dong-ban-tham-khao-va-quy-trinh-tao-ban-moi.md` — cách file khách hoạt động, hợp đồng tên node, quy trình tạo bản mới
- `docs/09-phan-vung-du-lieu-line34.md` — phân vùng KEEP/CHANGE trong file khách, công cụ kiểm vùng giữ nguyên

| File | Nội dung |
|---|---|
| [docs/01-kiem-tra-du-lieu.md](docs/01-kiem-tra-du-lieu.md) | Kết quả kiểm tra dữ liệu, phát hiện F1–F9, phân tích chu kỳ |
| [docs/02-ke-hoach-trien-khai.md](docs/02-ke-hoach-trien-khai.md) | Kế hoạch theo giai đoạn G0–G5, mốc, tiêu chí nghiệm thu, rủi ro |
| [docs/03-cau-hoi-can-chot.md](docs/03-cau-hoi-can-chot.md) | Câu trả lời đã chốt và câu hỏi mới Q16–Q22 |
| [docs/04-nhat-ky-quyet-dinh.md](docs/04-nhat-ky-quyet-dinh.md) | Nhật ký quyết định |
| [docs/05-phan-tich-de-xuat-ver03-va-ct.md](docs/05-phan-tich-de-xuat-ver03-va-ct.md) | Phân tích đề xuất Nam Việt ver 3.0 và Time chart v02 |

## Dữ liệu và công cụ

| File | Nội dung |
|---|---|
| `data/pdf_assembly_tree.json` | Cây lắp ráp 3 cấp của PDF 3D (6.769 node) |
| `data/cobot_cycle_events.csv` | Lịch sự kiện chu kỳ cobot 77 s (cửa, trục chính, kẹp, nạp/rút) |
| `tools/extract_u3d_tree.py` | Trích cây lắp ráp từ PDF 3D |
| `tools/extract_cobot_data.py` | Trích sự kiện chu kỳ và tốc độ khớp từ HTML cobot |
| `data/ct_cobot_v02.csv` | Time chart v02 đã nhập |
| `tools/analyze_ct.py` | Đọc Time chart và kiểm tra chu kỳ |
| `tools/optimize_ct.py`, `data/ct_schedule_v02.csv` | Mô hình ràng buộc: chu kỳ nhỏ nhất và lịch đề xuất |
| `tools/split_html.py`, `tools/build_html.py` | Tách HTML 18 MB thành `src/` và ghép lại (xem `src/README.md`) |

```bash
python3 -I tools/extract_u3d_tree.py  <fork-pipe.pdf>  data/pdf_assembly_tree.json
python3 -I tools/extract_cobot_data.py <MÔ_HÌNH_3D_-_COBOT.html> data/cobot_cycle_events.csv
```

## File nguồn

PDF 3D và 2 file HTML (16–18 MB mỗi file) **chưa được commit**; cách lưu trữ sẽ chốt theo Q1 ở file 03.
