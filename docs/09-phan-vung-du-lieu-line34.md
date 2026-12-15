# 09 · Phân vùng dữ liệu: vùng thay đổi và vùng giữ nguyên (14/12/2026)

Nguyên tắc (chủ dự án): chỉ thay khu vực Line 4 như ảnh (gantry cấp phôi, 3 cặp máy tiện, 3 cobot, băng/cụm vệ sinh phía phải); **layout tổng nhà máy giữ nguyên**. Chi tiết từng khoảng dòng: `data/line34_vung.json` (dòng tính trong từng file part của `src/line34/`).

## Các loại vùng
| Loại | Ý nghĩa |
|---|---|
| KEEP | Giữ nguyên, không sửa |
| BOUNDARY | Giữ nguyên nhưng có liên kết với vùng CHANGE (Line 3, dùng chung gantry) — kiểm lại khi sửa vùng kề |
| SHARED | Hạ tầng giao diện (UI, màu, chuột, góc nhìn): giữ, chỉ sửa chữ/nhãn |
| REUSE | Dữ liệu dùng lại (mesh CS66, MHZ2, KK100, EC66) — chỉ đổi khi thiết kế đổi |
| CHANGE | Sẽ thay theo thiết kế mới |

## Bản đồ
**KEEP (nhà máy tổng):** khung HTML + CSS; GLB người/clip/khoan/rod/fp56 + chuyển động ghi sẵn; i18n 105 khoá; Three.js; `FAC`; toolkit (`016` dòng 1–243); toàn bộ nhà máy host trong `018` dòng 1–773 (người vận hành, máy mài/đo, băng tải, khay + xe, dòng SP, người cấp phôi, người đo, kiểm tra cuối, Line 1–3 + Rod, gantry Line 1, đồ vật, xe SP đầy); `LINE12` (`024` 238–286).

**BOUNDARY:** `(D)` Line 3 (`022` 158–183) và `(G)` Line 3 sau lift + `L3PFIX` (`024` 389–493).

**SHARED:** `l4ui` (`009`), DOM (`010`), điều khiển hiển thị/tốc độ/màu/chuột/chiếu/khối góc nhìn/khởi động (`028` 375–572).

**CHANGE:**
| Mã | Nội dung | Vị trí |
|---|---|---|
| C01 | TG4C (OX, OZ), biên băng tải, mở đầu Line 4 tĩnh | `018` 774–782 |
| C02 | `TJ` quỹ đạo cobot bản COBOT cũ (thay/bỏ) | `019` |
| C03 | Động học CS66 + tool V | `020` |
| C04 | MHZ2, đài dao thay thế, băng con lăn 2 tầng, camera AI + vùng | `022` 1–157 |
| C05 | Gantry L3+L4 (khung cổng, X-Z-cobot, servo17x) | `022` 184–382 |
| C06 | servo20z (Z), hàng rào lưới vàng fence17 | `024` 1–237 |
| C07 | FEEDSIM chu trình gantry | `024` 287–388 |
| C08 | TG4 / TGL / SIM (nạp hình học, hợp đồng tên node, băng vấu/quả lô) | `024` 494–710 |
| C09 | Máy tiện (bar puller, đài dao, cửa), cụm vệ sinh + đo, IK cobot, cobot 1 EC66 | `026` |
| C10 | Bộ điều khiển cobot (SQ), L4OPS (người, camera AI, thay xe/tip, xem nhanh) | `028` 1–374 |
| C11 | Hình học thiết kế `tg4meta` + `tg4blob` | `029`, `030` |

**REUSE (blob):** `MZ` (MHZ2), `TPAD` (KK100), `MD` (CS66), `EK/ECM` (EC66; hợp nhất về CS66 nếu Q26 chốt).

## Điểm tiếp giáp với host (phải giữ khi thay)
- H01 `OLD4` và `LINEFG0` bị ẩn; H02 băng chéo + băng vào máy mài L4 và đoạn băng con lăn nối lift bị ẩn; H03 luồng phôi host `FL[0]` tắt, `n1[0]` tắt.
- H04 gantry dùng chung với Line 3 (luân phiên 2 lượt/line) — đổi thiết kế gantry phải giữ giao diện với Line 3.
- H05 SP ra từ băng tầng dưới/lift L4 phải khớp đầu vào mài G1→G2→G3 → rửa → kiểm tra cuối của host.
- H06 hệ toạ độ gắn: `f.x = x_dt + OX (−5901)`, `f.y = z_dt + 664`, `f.z = OZ (2584) − y_dt`.

## Cách bảo vệ vùng giữ nguyên
- `tools/check_frozen.py` băm (sha256) 24 khoảng KEEP/BOUNDARY/SHARED; mốc ở `data/line34_frozen_hash.json`.
- Quy trình: sửa chỉ ở vùng CHANGE → chạy `python3 -I tools/check_frozen.py src/line34 --baseline data/line34_frozen_hash.json` → phải báo "OK" trước khi commit. Số dòng vùng CHANGE được phép đổi, nhưng nếu dòng đầu/cuối của vùng KEEP kề bên dịch chuyển thì phải cập nhật `line34_vung.json` rồi ghi lại mốc.
- Bản mới nên đặt ở `src/line34-v2/` (sao từ `src/line34/`) để so khác biệt từng vùng.

## Việc cần chủ dự án xác nhận
1. Line 3 (BOUNDARY) giữ nguyên hoàn toàn, kể cả vị trí băng vấu/máy mài đã dời sang dãy M1?
2. Hàng rào lưới vàng và gantry cấp phôi nằm trong vùng thay (như ảnh) — đúng chưa?
3. `TJ` (quỹ đạo COBOT cũ) bỏ hẳn hay giữ làm tham chiếu?
