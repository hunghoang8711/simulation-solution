# simulation-solution

Mô phỏng chuyển động 3D phương án **cobot tự động cấp phôi cho máy tiện trục Fork Pipe** (Line 4, Astemo Hanoi · PRO2).

## Trạng thái (07/12/2026)

- Đã kiểm tra dữ liệu đầu vào (2 HTML mô phỏng, 1 PDF 3D, ảnh mặt bằng).
- Kế hoạch triển khai: bản nháp v0.1, chờ trả lời các câu hỏi ưu tiên cao.
- G1 (chuẩn hóa mô hình) đang làm: đã tách `src/cobot/` và build tái tạo đúng từng byte; còn bảng ánh xạ PDF ↔ HTML.

## Điểm chính cần biết

- Chu kỳ cobot trong mô phỏng **77 s/cặp máy** so với **52,5 s** của người: Line 4 từ 8,75 s/SP xuống 12,83 s/SP.
- Tốc độ khớp trong quỹ đạo cobot vượt giới hạn catalog ở nhiều khớp, nên 77 s chưa chắc đạt được.
- PDF ghi cobot **EC66**, mô phỏng dùng **CS66**; cần xác nhận.
- Mô phỏng mới có 1 cell cobot, PDF phạm vi có 3.

## Tài liệu

| File | Nội dung |
|---|---|
| [docs/01-kiem-tra-du-lieu.md](docs/01-kiem-tra-du-lieu.md) | Kết quả kiểm tra dữ liệu, phát hiện F1–F9, phân tích chu kỳ |
| [docs/02-ke-hoach-trien-khai.md](docs/02-ke-hoach-trien-khai.md) | Kế hoạch theo giai đoạn G0–G5, mốc, tiêu chí nghiệm thu, rủi ro |
| [docs/03-cau-hoi-can-chot.md](docs/03-cau-hoi-can-chot.md) | Câu hỏi cần chốt và giả định mặc định |

## Dữ liệu và công cụ

| File | Nội dung |
|---|---|
| `data/pdf_assembly_tree.json` | Cây lắp ráp 3 cấp của PDF 3D (6.769 node) |
| `data/cobot_cycle_events.csv` | Lịch sự kiện chu kỳ cobot 77 s (cửa, trục chính, kẹp, nạp/rút) |
| `tools/extract_u3d_tree.py` | Trích cây lắp ráp từ PDF 3D |
| `tools/extract_cobot_data.py` | Trích sự kiện chu kỳ và tốc độ khớp từ HTML cobot |
| `tools/split_html.py`, `tools/build_html.py` | Tách HTML 18 MB thành `src/` và ghép lại (xem `src/README.md`) |

```bash
python3 -I tools/extract_u3d_tree.py  <fork-pipe.pdf>  data/pdf_assembly_tree.json
python3 -I tools/extract_cobot_data.py <MÔ_HÌNH_3D_-_COBOT.html> data/cobot_cycle_events.csv
```

## File nguồn

PDF 3D và 2 file HTML (16–18 MB mỗi file) **chưa được commit**; cách lưu trữ sẽ chốt theo Q1 ở file 03.
