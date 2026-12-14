# 08 · Cách file tham khảo hoạt động & quy trình tạo bản tương tự (14/12/2026)

Mục đích: khi chủ dự án gửi thiết kế mới, có thể dựng một HTML chuyển động tương tự `Line 3,4 FP.html` mà không phải khám phá lại. Chỉ nghiên cứu, **chưa sửa** file khách. Mã tham khảo: `src/line34/`; số dòng dưới đây theo bản `main` đã trích (3.012 dòng).

## 1. Kiến trúc 4 lớp
| Lớp | Nội dung | Vị trí |
|---|---|---|
| 1. Nền | Three.js nhúng sẵn (`three-lib`), 105 khoá i18n JA/VI/EN, giao diện: tốc độ ×0,5–4, tạm dừng, chụp ảnh, quay video, tour tự động, chọn góc nhìn (khối SolidWorks), chiếu P/I/O, bảng màu, ẩn/hiện, xoay/lật khối | dòng 2810–2990, ~240–330 |
| 2. Nhà máy host | Line 1–4 + Rod, người vận hành, băng tải, khay, xe; hoạt hình **ghi sẵn** (quỹ đạo `TJ`) | dòng 17–1020 |
| 3. Giải pháp mới (phần ta cần thay mỗi lần) | tĩnh Line 4, gantry cấp phôi, Line 4 "đối tác" động, L4OPS | dòng 1020–2800 |
| 4. Dữ liệu nhúng | `tg4meta`+`tg4blob` (hình học thiết kế), `MZ`, `TPAD`, `MD`, `EK/ECM`, `TJ`, `FAC`, 6 GLB cũ | các script/dòng dài |

Điểm mấu chốt: **hình học = dữ liệu (blob), chuyển động = mã tìm node theo tên**. Nghĩa là đổi thiết kế mà giữ tên node thì mã chạy tiếp; đổi tên/cấu trúc thì phải sửa regex.

## 2. Đường đi dữ liệu hình học (`TG4`, dòng 1953–2025)
1. `tg4meta` (JSON): `view`, `bbox`, `meshes[742]` (`p/n/c/i` = offset vị trí float32, pháp tuyến int8, màu uint8, chỉ số uint32; `nv`, `ni`), `instances[4970]` (`t` = node, `g` = mesh, `m` = ma trận 4×4 hàng, `o` = opacity), `tree[7487]` (`n` tên, `p` cha). Cây 3 cấp đầu: `data/line34_cay_node_3_cap.txt`.
2. `tg4blob`: base64 → deflate (`DecompressionStream`) → 23,9 MB nhị phân; Float32 vị trí, Int8 pháp tuyến, Uint8 màu đỉnh (màu CAD).
3. Màu CAD đổi sang bảng host (`CMAP`: 00cdcd→teal vỏ máy, 00ff0d→xám băng tải, 999999→nhôm, ffff00→vàng…), có đổi sRGB→tuyến tính.
4. Node **tĩnh** → gom thành `InstancedMesh` theo (mesh, vật liệu); node **động** (khai báo trong `TG4.dynIds`) → nhóm `TG_<id>` riêng để mô phỏng tịnh tiến/quay. Node ẩn khai báo trong `TG4.hideIds` (cobot EC66 gốc, phôi, SP, ISO-60 …).
5. Gắn vào nhà máy bằng `L4_TG`: `f.x = x_dt + OX`, `f.y = z_dt + 664`, `f.z = OZ − y_dt` (`OX = −5901`, `OZ = 2584`).

=> Quy trình chuyển PDF/STEP mới thành blob: giải/triangulate thiết kế → xuất cây + mesh + instance + ma trận → gói theo định dạng trên (`tools/` cần script mới; tách ngược blob hiện có đã làm được bằng Python).

## 3. "Hợp đồng tên node" mô phỏng đang dựa vào (`TGL`, dòng ~2045)
| Đối tượng | Regex / tên trong cây |
|---|---|
| Máy tiện | `^0\.Hs22_tongtai` (6 cái: `.`, `.1`, `.2` …) |
| Cửa máy | `^01\.chuyen-dong` |
| Cảm biến xylanh kiểm | `^01\.di-chuyen` |
| Đài dao / dao | `^Dao`, `REVOLVER-18427`, `3d_may-3dBdy1` |
| **Bar puller** | `^01\.bar-puller`, `bar_pullerBdy10/11` |
| Collet | `^collet` |
| Cụm vệ sinh + đo | `^05\.cum-ve-sinh_do-01(\.\d)?`: `01.NANG-HA` (thanh răng), `choi*` (chổi), `JIG-GO*`, `MGPM16-25Z_0__ROD`, `MGPM20-25Z_0__ROD`, `01.DI-CHUYEN` |
| Băng tải vấu | `0.BT_tach-phoi*`, `Nan.X`, `01-BT`, `gan` |
| Nâng/băng ra | `01.nang-ha`, `02.BT-DOC`, `03.BT-CONG-DOAN-SAU` |
| Chân đế cobot / bàn PC / camera | `02_chan_de*`, `01.PC-TABLE`, `CAM-CCTV*` |
| Ẩn | `EC___EC66*`, `0.PHOI`, `SP_Phoi*`, `0.SAN-PHAM`, `0.SP*`, `ISO-60` |

Khi nhận thiết kế mới cần: giữ đúng tên này, hoặc cung cấp bảng ánh xạ tên cũ→mới.

## 4. Mô phỏng Line 4 (dòng 2026–2625) — trạng thái & chu trình
Trạng thái `S`: `t, fed, done, cyc[], log[], spd[3], TIPN=300, gaugeT`. Mỗi thành phần có **hàng đợi bước** `mkQ`: `{dur, upd(u)}` (nội suy mượt `ss`), `{cond}` (chờ), hàm (gọi tức thời).

**Luồng vật:** gantry thả 3 phôi vào băng vấu → băng quả lô 2 hàng (Q y=2916, P y=2980; chặn ở `cover 1` x −127, `cover 1.1` x 2761, `cover 2` x 5756) → cobot gắp (máy 1/2: cobot 1, 3/4: cobot 2, 5/6: cobot 3) hoặc xylanh đẩy sang hàng kế → máy tiện → máng → thanh răng vệ sinh + đo đầu 1, 2 → băng tầng dưới → lift MY1B25 → máng nghiêng → băng vấu chéo → vào máy mài.

**Máy tiện (mỗi máy):** chờ nạp → (nếu đủ `TIPN` SP: dừng chờ người thay tip) → đóng cửa 0,9 s → mâm xoay chọn đầu đẩy (0,5) → đầu đẩy đẩy phôi từ thò 100 còn 30 (lùi 60 / tiến 0,3 / đẩy 0,8 / lùi) → gia công đầu k: dao ngoài (0,5 + 0,6 + `(D−2,6)·0,6` s), lùi 0,4, dao trong (0,5 + `(D−2,6)·0,4`), về vị trí nghỉ (0,6) → về đầu kẹp (0,6) kéo phôi ra 200 mm (1 s) → cảm biến xuống (0,5) – dừng 0,4 – lên (0,5) → mở cửa 0,9 → chờ cobot (`m.ready`, `m.grip`, `m.clear`).
`D` lấy từ `MT.side[k−1]` (thời gian gia công đầu k, hiện là tham số chưa bóc ở bước này).

**Cobot (mỗi cell):** chuỗi cố định `SQ = [fetch M1, serve M1, chute, fetch M2, serve M2, chute, flip M1, flip M2]`.
- `fetch`: J1 xoay về băng lô, `WANT=true`, chờ phôi tới chặn, gắp (tay 2) → nhấc.
- `serve`: nếu máy còn SP → `unload` (vào máy bằng J2-J3-J4 với `VIN=600 mm/s`, rút dọc trục `VAX=400`, kẹp SP bằng G1, xoay tool đút phôi mới của G2, ra); nếu máy trống → `loadFirst` (gá phôi đầu tiên).
- `chute`: xoay sang máng, thả SP vào thanh răng.
- `flip`: vào máy kẹp phôi đã tiện đầu 1, rút, xoay J6 180°, đút đầu đã tiện vào collet, ra.
Điều kiện chờ: `wait(!m.part && door đóng→mở …)`, `m.ready`, `m.clear`; tốc độ khớp `VJ = 2,6 rad/s`; tốc độ cobot nhân `S.spd[c]` (vùng camera: 1 / 0,1 / 0).

**Cụm vệ sinh (thanh răng 8 trạm):** xylanh ép mở kẹp 0,35 s → nâng 40 → tiến 50 mm (0,6 s) → hạ → các trạm làm việc; trạm 3/4 dưỡng đầu 1 (Go/NoGo), 5/6 đầu 2; `EPU = 70` mm.

**Gantry (FEEDSIM, dòng 1746–1850):** chu trình mỗi line: X tới hàng phôi → hạ Z → cobot hạ tay chạm 3 phôi (`QG`) → hút → nhấc 43 mm (`QP`) → nâng tay (`QH`) → nâng Z (`ZT`) → X về vị trí thả → tay đi ngang 9 điểm IK → hạ Z → nhả 3 phôi vào 3 ô vấu. Luân phiên 2 lượt mỗi line. An toàn: vùng `ROAD ± (200+250)` chỉ đi khi Z nâng 450 và cobot gập `QT`.

**L4OPS:** người ở bàn `DESK=[−3660, 500]`: thay xe phôi khi gantry hết, thay tip khi `TIPN`; camera AI 3 vùng vàng 2×2 m (10%) / đỏ 1,5×1,5 m (dừng); "xem nhanh".

## 5. Động học cobot (`ik_tg.js`, dòng ~1860–1901)
- Mô hình CS66 6 trục, trục khớp `AXq` (mm): J1 (0,1,0) gốc 0; J2 (1,0,0) tại y 162; J3 tại y 589; J4 tại y 980; J5 (0,1,0) lệch x −147; J6 tại y 1076. Nghĩa là: vai 162, cánh tay 427, cẳng tay 391, cổ tay ~96/147, mặt bích tại 1076.
- Tool chữ V: `GY = 134,35`, `GZ = 164,35` (hai xylanh MHZ2 lệch 90°).
- IK số Jacobian-damped (`K.ik`), hạt giống nhiều nhánh `SEEDS`, `wrap` góc, `ikNear` chọn nghiệm gần cấu hình trước, `IKF` đếm lỗi IK; `cartT` nội suy tịnh tiến + xoay, `swapT` xoay tool 90°. Quỹ đạo được **giải lúc nạp trang** (không tra bảng), nên đổi vị trí máy/bàn đế thì quỹ đạo tự tính lại.
- Giới hạn khớp chưa kiểm trong mã; cần script riêng (xem mục 8).

## 6. Quy trình tạo bản mới từ thiết kế khách gửi
1. **Nhận thiết kế**: 3D PDF/STEP/GLB mới + bảng CT hiện hành (đang theo 55,1 s) + danh sách thay đổi.
2. **So cây node** mới với `data/line34_cay_node_3_cap.txt`; lập bảng ánh xạ tên (mục 3).
3. **Chuyển hình học**: giải mã U3D (hoặc triangulate STEP/GLB) → `tg4meta`+`tg4blob` cùng định dạng; kiểm bbox, số mesh.
4. **Cập nhật mã** (nhánh `src/line34-v2/`): `TGL` regex, tọa độ `PX`, `STOP`, `BY/BZ`, `ZR`, `OX/OZ`; tham số máy (`MT.side`, thời gian cửa/đài dao/bar puller theo CT); `TIPN`; thanh răng/dưỡng.
5. **Chạy IK**, xem `IKF.n` (số điểm không giải được) = 0.
6. **Đo chu kỳ**: dùng `window.__S`/`S.cyc` (`tools/make_hook_html.py`) trên máy có GPU; so với CT 55,1 s; chỉnh thời gian từng bước đến khi khớp bảng.
7. **Kiểm hình ảnh** bằng chụp ảnh (Playwright) các góc: cobot trong máy, thanh răng, gantry; kiểm va chạm bằng mắt/số.
8. Đóng gói bằng `tools/split_html.py` → commit → build lại byte-identical.

## 7. Những gì tôi cần từ chủ dự án khi gửi thiết kế mới
- File 3D (ưu tiên GLB/STEP có cây tên; PDF 3D vẫn dùng được) và **danh sách cụm đổi** so với bản trước.
- Bảng CT dạng xlsx (ô E start, F thời lượng) + ghi chú thời gian bar puller, cửa, đài dao.
- Vị trí/ kích thước vùng an toàn, số xe phôi, TIPN, ai làm thay xe/thay tip.
- Xác nhận cobot cuối cùng (CS66 hay EC66 ở ô 0) và kẹp (MHZ2-20D hay 25D).
- Ghi rõ phần "đề xuất, chờ duyệt" (băng con lăn 2 tầng, camera) là bản chốt hay còn đổi.

## 8. Rủi ro / việc chưa làm
- Chưa đo chu kỳ thực (SwiftShader chậm ~0,02 s/s). Cần máy GPU hoặc chạy mô phỏng không vẽ (tách `S.step` khỏi render).
- `FAC` (7,9 MB), Line 3, tour hướng dẫn chưa đọc.
- Cobot ô 0 dùng EC66 + quỹ đạo riêng (`PLS`/`mkRobotEC`) khác 2 ô còn lại → bản mới nên thống nhất.
- Thời gian trong mô phỏng (cửa 0,9, kéo 1,0 …) lệch CT v02 (cửa 1,5): phải hiệu chỉnh theo CT 55,1 s.
- Hình học 3D lấy từ PDF thiết kế của Nam Việt: mọi thay đổi thiết kế cơ khí phải tạo lại blob.
- Kiểm tra giới hạn tốc độ/khớp thật của CS66 chưa làm (datasheet chính hãng chưa có).
