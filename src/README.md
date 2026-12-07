# src/ · Mã nguồn tách từ file HTML mô phỏng

File HTML gốc (18 MB) là một file tự chứa. Để quản lý trên Git, nó được **tách thành các phần theo thứ tự** và ghép lại bằng script. Kết quả ghép **giống hệt từng byte** file gốc khi chưa sửa phần nào (kiểm bằng sha256 trong `manifest.json`).

## Thư mục `cobot/` (từ `MÔ_HÌNH_3D_-_COBOT.html`)

| Phần | Nội dung | Commit? |
|---|---|---|
| `000`–`001` | Đầu trang, CSS | Có |
| `002`–`007` | 6 mô hình GLB nhúng dạng base64 (công nhân, clip, motion, drill, rod, fp56) | Không (blob) |
| `009`–`011` | Khung giao diện (`body`), kiểm tra WebGL, **i18n JA/VI/EN** (`011-i18n`) | Có |
| `012`, `013`, `014` | Thư viện Three.js đóng gói (`013` là dòng 238 KB) | `013` không |
| `015` | Mã chính: khởi tạo, camera, tour, giao diện | Có |
| `016` | Thư viện đóng gói biến `FAC` (7,9 MB, chưa xác định tên) | Không (blob) |
| `017` | **Mô phỏng nhà máy và module cobot `COB`** (tìm `const COB=`) | Có |
| `018` | **Dữ liệu quỹ đạo cobot `TJ` + mesh CS66 `MD`** (1,67 MB) | Có |
| `019` | Phần cuối: vòng lặp, giao diện mô phỏng | Có |

Nơi sửa khi làm giai đoạn sau: `011` (chuỗi chữ), `017` (logic cell, tham số hóa `COB`), `018` (quỹ đạo).

## Dùng

```bash
# 1. Tách từ file gốc (cũng là cách khôi phục các blob không commit)
python3 -I tools/split_html.py "MÔ_HÌNH_3D_-_COBOT.html" src/cobot --keep-regex '^const TJ='

# 2. Sau khi sửa các phần .part.html, ghép lại
python3 -I tools/build_html.py src/cobot dist/mo-phong-cobot.html
```

Build in `IDENTICAL` nếu chưa sửa phần nào, hoặc liệt kê các phần đã sửa.

## Lưu ý

- Các `*.blob` bị `.gitignore`. **Giữ file HTML gốc ở nơi an toàn** (Release/LFS, xem Q1 ở `docs/03`), vì đó là nguồn khôi phục blob.
- Chưa tách riêng file `MÔ_HÌNH_3D_1.html` (nền không cobot). Cùng script áp dụng được khi cần: `src/base/`.
