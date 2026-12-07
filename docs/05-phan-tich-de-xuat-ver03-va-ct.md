# 05 · Phân tích đề xuất kỹ thuật ver 3.0 và bảng Time chart v02

> Nguồn: `B_NAV2610-02 Automatic Sozai Feeding for Fork Pipe Lathe Machine - Machine Solution ver03-01.pdf` (28 trang, Nam Việt, ver 3.0 ngày 03/12/2026) và `...Time chart v02-02.xlsx`.
> Tài liệu này **thay thế** phần cobot 77 s trong file 01 (đó là phương án cũ, xem mục 6).
> Script tái lập: `tools/analyze_ct.py`, dữ liệu: `data/ct_cobot_v02.csv`.

## 1. Phạm vi phương án mới

- **Mục tiêu dự án:** tự động hóa 6 máy tiện Fork Pipe, **cắt giảm 2 nhân sự** (hiện 3 OP vận hành 6 máy). Theo chủ dự án: còn **1 công nhân** cấp phôi vào băng tải tách phôi input, 3 công nhân cấp máy tiện bỏ, thay bằng cobot.
- **Sản phẩm:** ống rỗng Ø26,08 × ID Ø19, vật liệu SAE1536HT hoặc SAE1041M.

| Model | Chiều dài phôi | Chiều dài SP |
|---|---:|---:|
| K73P | 339,0 mm | 337,5 mm |
| K89L | 349,0 mm | 347,5 mm |

  Khối lượng SP ≈ 0,67 kg (tính: π/4·(26,08² − 19²)·339·7,85 g/cm³); đề xuất ghi tối đa 0,7 kg.
- **Cobot:** Elite, payload 6 kg, tầm với 914 mm (chốt **CS66**). Độ lặp lại yêu cầu ≤ ±0,1 mm; áp khí kẹp 0,4–0,6 MPa.
- **Máy tiện:** Tongtai HS-22, giữ nguyên đài dao. Thêm **cửa tự động** (xylanh đóng cửa) và **bar puller** gắn đài dao: kéo SP đã gia công ra trước một hành trình, cobot cấp phôi mới vào **một nửa** collet, bar puller đẩy phôi vào hết.
- **Lưu ý ver 3.0:** bỏ cơ cấu phụ trợ trong máy, đổi vị trí đo dưỡng, cấp mới băng tải chuyển sang công đoạn sau, thêm camera CCTV kiểm tra vùng an toàn.

## 2. Bố trí và thiết bị (layout tự động hóa)

Chiều dài line 10.000 mm. Mỗi cặp máy tiện đối diện qua trục băng tải, cobot đặt giữa; khoảng cách hai máy 980 mm (300 + Ø170 chân cobot + 300). Máy rộng 1.410 mm, khoảng hở 1.540 mm; chiều ngang tổng 2.000 mm; cụm output rộng 1.100 mm.

| # | Hạng mục | SL | Nhà cung cấp |
|---|---|---:|---|
| 1 | Cụm băng tải tách phôi | 1 | Astemo |
| 2 | Cụm băng tải 2 tầng in-output máy tiện (roller input trên, output dưới) | 1 | Nam Việt |
| 3 | Cụm trung gian | 3 | Nam Việt |
| 4 | Cụm cobot | 3 | Nam Việt |
| 5 | Cụm cải tiến máy tiện (cửa tự động + bar puller) | 6 | Nam Việt |
| 6 | Cụm chọc vệ sinh + đo dưỡng | 3 | Nam Việt |
| 7 | Cụm băng tải output sang công đoạn sau (băng tải dốc + băng tải belt) | 1 | Nam Việt |
| 8 | Cụm camera CCTV an toàn (vàng: máy chạy chậm; đỏ: máy dừng) | 3 | Nam Việt |
| 9 | PC + tủ điện + HMI | 2 | Nam Việt |

## 3. Quy trình mới (cho mỗi cobot, 2 máy tiện)

1. OP cấp phôi vào băng tải tách phôi; phôi chạy theo roller input đến từng cụm trung gian.
2. Cụm trung gian: xylanh đẩy tách phôi, phôi lăn theo máng nghiêng về V đỡ, xylanh fix định vị (4 bước).
3. Cobot lấy phôi (tool 2 kẹp song song: 1 kẹp phôi mới, 1 kẹp SP), đến chờ trước cửa máy.
4. Cửa mở. Bar puller kéo SP ra trước một đoạn; cobot gắp SP, cấp phôi mới vào một nửa collet, bar puller đẩy phôi vào hết; cobot đưa SP ra ngoài cửa; cửa đóng, máy gia công đầu thứ nhất.
5. Cobot mang SP vừa lấy tới cụm vệ sinh-đo dưỡng, đặt lên jig V.
6. Sang máy còn lại: đảo đầu (cobot xoay 180°, đưa SP vào lại collet một nửa), máy gia công đầu thứ hai; rồi quay lại máy 1 đảo đầu, rồi cấp phôi máy 2, và về vị trí gốc.
7. Cụm vệ sinh-đo: xylanh đẩy SP vào máng, chọc + xì khí vệ sinh lòng, jig ép giữ, xylanh fix gốc, đẩy dưỡng go/no-go, sensor kiểm chiều sâu; SP NG rơi máng NG; SP OK đẩy về băng tải output, lên băng tải dốc sang công đoạn sau.

## 4. Time chart v02

Bảng gốc (đã nhập vào `data/ct_cobot_v02.csv`): 43 bước ngoài/trong máy; cụm trung gian và cụm vệ sinh-đo có bảng riêng.

| Chỉ số | Giá trị |
|---|---|
| Chu kỳ theo bảng (1 cobot, 2 máy, 2 SP) | **53,1 s** |
| Nhịp line theo bảng (3 cobot, 6 máy, 6 SP) | 53,1 / 6 = **8,9 s/SP** |
| Gia công đầu 1 / đầu 2 | 22 s / 16,6 s (38,6 s/SP/máy) |
| Cobot: số bước / tổng thời lượng | 31 bước / 37,5 s (71% chu kỳ) |
| Cụm trung gian | tách + lăn + fix ≈ 3,5 s; dồn phôi trên roller 4 s (giảm được khi tăng tốc BT roller) |
| Cụm vệ sinh-đo | cấp SP 3,5 s; vệ sinh 2 + 5 s; đo dưỡng 2 + 1 s |

### Kết quả kiểm tra bảng

| # | Phát hiện | Mức |
|---|---|---|
| N1 | **Máy chưa gia công xong khi cửa mở ở chu kỳ kế tiếp.** Máy 1 đầu 2 xong lúc 59,1 s nhưng cửa mở lúc 57,1 s (4 + 53,1); máy 2 đầu 1 xong lúc 73,1 s nhưng cửa mở lúc 71,1 s (18 + 53,1). Thiếu 2,0 s ở cả hai máy. Giữ nguyên trình tự thì **chu kỳ tối thiểu 55,1 s → 9,18 s/SP**, không phải 53,1 s / 8,9 s. | Cao |
| N2 | Bảng ghi chú: **chưa tính chu trình bar puller** (kéo phôi ra và đẩy phôi vào). Thời gian này nằm trong khoang máy, chưa có số liệu, sẽ cộng thêm vào chu kỳ. | Cao |
| N3 | Bảng yêu cầu đầu bài ghi "Cycle time **42,5 s/2 máy tiện**", khác 53,1 s của phương án và 52,5 s của người trong mô phỏng cũ. Chưa rõ 42,5 s là mục tiêu, số hiện tại hay nhầm. | Cao |
| N4 | Cobot chờ 15,6 s trong chu kỳ (bốn đoạn: 2,5 / 5,0 / 7,5 / 0,6 s). Còn dư địa sắp xếp lại, nhưng ràng buộc chính là thời gian máy, không phải cobot. | Thấp |
| N5 | Tải tool: tool 2,4 kg + phụ kiện 1 kg + 2 SP × 0,7 kg = **4,8 kg / 6 kg** (80%). Còn dư 1,2 kg; cần kiểm tra thêm trọng tâm và gia tốc. | Trung bình |
| N6 | Mô phỏng cũ dùng SP đặc Ø26 × 300 mm (1,25 kg). Thực tế là ống rỗng Ø26,08/Ø19, dài 337,5–347,5 mm (0,67 kg). Cần sửa hình học SP. | Trung bình |

## 5. Số liệu mài và rửa (câu Q4: tìm trong 2 file HTML)

Hai file HTML **không có CT cụm mài hay cụm rửa** (panel ghi "Chưa có số liệu CT"). Chỉ có tham số hoạt hình:

| Tham số | Giá trị | Ghi chú |
|---|---|---|
| Tốc độ băng tải sản phẩm sau tiện | 0,3 m/s | `VP=.3` |
| Người kiểm tra cuối | xem SP 7 s + cắm khay 1,4 s | Chưa tính đi lại; ≥ 8,4 s/SP, sát nhịp 8,9 s, cần xem lại nếu giữ người này |
| Panel sim | chỉ hiển thị CT cụm tiện và bottleneck = cụm tiện | |

Kết luận: giữ nguyên cách hiển thị hiện tại (bottleneck tính theo cụm tiện, mài/rửa "chưa có CT") cho đến khi có số liệu. Nếu muốn phân tích toàn line cần CT KC300 và máy rửa.

## 6. Quan hệ với phân tích trước (file 01)

| Mục ở file 01 | Trạng thái |
|---|---|
| F1 (cobot 77 s) | **Thay thế:** 77 s là phương án cũ; CT hiện hành 53,1 s (kiểm tra 55,1 s) |
| F2 (tốc độ khớp vượt catalog) | Cần chạy lại với quỹ đạo mới; thời gian từng đoạn trong CT mới là 0,5–2 s |
| F3 (EC66 / CS66) | **Đã chốt CS66** |
| F4 (sửa khoang máy 110 mm, cửa 452 mm) | **Thay thế:** không sửa khoang; dùng cửa tự động + bar puller, cobot chỉ cấp vào một nửa collet |
| F5 (1/3 cell) | Còn: cần dựng đủ 3 cell |
| F6 (22/16 s) | **Khớp:** CT mới 22 s / 16,6 s |
| F7 (thiếu CT mài/rửa) | Còn (mục 5) |
| F8 (i18n chưa có cobot) | Còn: phải cập nhật chữ cho phương án mới |
| F9 (thiếu file nguồn) | Một phần: đã có CT xlsx, ver 3.0; còn thiếu STEP/GLB, layout dwg, thời gian bar puller |

## 7. Danh sách thay đổi cho file HTML mới

1. Bỏ 3 người vận hành cặp máy tiện (L4); giữ người cấp phôi vào băng tải tách phôi, người mài, người rửa/kiểm tra như file gốc.
2. Thay băng tải vấu cấp phôi bằng băng tải 2 tầng (roller input / output) dài ~10 m dọc 3 cặp máy, thêm 3 cụm trung gian.
3. Dựng 3 cell cobot Elite CS66 giữa các cặp máy tiện, tool 2 kẹp, chân đế Ø170.
4. Máy tiện HS-22: thêm cửa tự động, bar puller trên đài dao; chu trình đài dao theo trình tự CT.
5. Dựng 3 cụm vệ sinh-đo dưỡng (jig V, jig ép, chọc/xì, go/no-go, máng NG) thay các bàn đo cũ.
6. Băng tải output → băng tải dốc → băng tải belt sang công đoạn sau.
7. Camera CCTV an toàn (2–3 cột vàng), PC + tủ điện + HMI.
8. Sửa hình học SP: ống Ø26,08/Ø19, dài 337,5 mm (K73P).
9. Quỹ đạo cobot mới theo CT v02: định nghĩa điểm dạy, giải động học ngược bằng script, kiểm tra tầm với và giới hạn khớp, xuất dữ liệu cho `COB`.
10. Cập nhật panel Cycle time, văn bản JA/VI/EN và các bước trình chiếu.

## 8. Kiểm tra lại bảng CT theo quy tắc E6 / E16 (cập nhật chiều 07/12)

> Tên ô theo **Excel** (ô = STT + 2): E6 là "Cửa mở" máy 1 (STT 4), E16 là "Cửa mở" máy 2 (STT 14), E5+F5 là cobot tới chờ cửa máy 1 (STT 3), E15+F15 là cobot tới chờ cửa máy 2 (STT 13). Ban đầu bản này ghi nhầm E4/E14 theo số STT; mô hình tính đã dùng đúng các bước nên kết quả không đổi.

Quy tắc chủ dự án: ô E6 (cửa mở máy 1) và E16 (cửa mở máy 2) được đổi, miễn bắt đầu sau khi cobot tới vị trí chờ (E5+F5 và E15+F15). Mô hình ràng buộc: `tools/optimize_ct.py`; lịch: `data/ct_schedule_v02.csv`.

**Kết luận 1: chu kỳ nhỏ nhất là 55,1 s, không phải 53,1 s, bất kể chọn E6 và E16.** Mỗi máy có một vòng khép kín: cửa mở/đóng 4 × 1,5 s = 6,0 s, cobot làm việc trong cửa 10,5 s, gia công 22 + 16,6 = 38,6 s, tổng 55,1 s. Hai vòng (máy 1 và máy 2) đều như vậy. Con số 53,1 s là chiều dài chuỗi bước của cobot (52,1 + 1,0), không tính vòng máy.

**Kết luận 2: cặp giá trị gốc E6 = 4 và E16 = 18 không dùng được cùng nhau.** E6 = 4 làm cobot chỉ tới chờ máy 2 lúc 44,5 s (STT 33), trong khi bảng cho cửa máy 2 mở lúc 43,6 s (STT 34), lệch 0,9 s so với quy tắc "cửa mở sau khi cobot tới". Với E6 = 4 thì E16 phải ≥ 18,9 s.

**Giá trị đề xuất (C = 55,1 s):**

| Ô | Gốc | Đề xuất | Khoảng khả thi | Ghi chú |
|---|---:|---:|---|---|
| E6 (STT 4) | 4,0 | **3,0** | 3,0 – 5,1 (một mình) | = E5+F5, sớm nhất; kéo theo STT 5–13 và 23–33 sớm hơn 1,0 s |
| E16 (STT 14) | 18,0 | **17,9** (18,0 cũng được) | 17,9 – 20,0 | = đủ để máy 2 xong đầu 1 trước chu kỳ sau |
| E25 (STT 23, công thức) | 33,5 | 32,5 | | = máy 1 xong đầu 1 |
| E36 (STT 34, công thức) | 43,6 | 43,5 | | = máy 2 xong đầu 2 = cobot tới chờ |
| E45 (STT 43, công thức) | 52,1 | 52,0 | | cobot về gốc lúc 53,0 s |

**Tại sao chọn sớm nhất:** trong khoảng khả thi, chu kỳ không đổi (55,1 s) vì vòng máy khép kín; chọn mốc sớm nhất để SP ra khỏi máy ngay khi gia công xong (không chờ), không thêm thời gian chờ cho cobot trước cửa, và dành khoảng đệm cuối chu kỳ (2,1 s) cho sai lệch thực tế.

**Đã kiểm chứng bằng Excel:** nhập E6/E16 vào bản sao xlsx, tính lại công thức (LibreOffice) rồi kiểm tra ràng buộc: (4; 18) vi phạm 1 chỗ (E36 mở trước khi cobot tới); (3,0; 17,9) và (3,0; 18,0) không vi phạm, chu kỳ cần 55,1 s.

Cobot nghỉ ở vị trí gốc khoảng 2,1 s cuối chu kỳ.

**Cách đạt 53,1 s:** phải cắt 2,0 s trong **mỗi** vòng máy (chỉ đổi E6/E16 không đủ). Các hướng, cần Nam Việt/Astemo xác nhận:

| Hướng | Tiết kiệm tối đa mỗi vòng | Điều kiện |
|---|---:|---|
| Đóng cửa ngay khi cobot qua khung cửa, chồng lên bước rút ra (STT 8, 19, 28, 38) | 0,5 s × 2 = 1,0 s | Khoảng hở an toàn, cửa không kẹp cobot/tool |
| Bắt đầu mở cửa trước khi máy dừng hẳn (đồng thời hãm trục chính) | 0,5 s × 2 = 1,0 s | Máy cho phép mở cửa theo thời điểm này |
| Rút gia công mỗi đầu 1,0 s | 2,0 s | Thay đổi chương trình gia công |

Chu trình bar puller chưa có trong bảng sẽ cộng thêm vào cả hai vòng.

**Các điểm nhỏ khác cần để ý:**

- Cụm vệ sinh-đo nhận SP cách nhau 39,6 s và 15,5 s (C = 55,1), hoặc 13,5 s (C = 53,1). Chuỗi nối tiếp trong cụm là 13,5 s (cấp 3,5 + vệ sinh 7 + đo 3): ở 53,1 s không còn dư, cần xác nhận cụm chạy gối đầu được.
- Tên bước chưa thống nhất: STT 21 "Máy tiện 2 gia công đầu 2", STT 40 "Máy 2 gia công đầu thứ nhất" (chỉ khác cách gọi).
- Cột E ghi "Lũy tiến" nhưng là thời điểm bắt đầu; chỉ E6, E16 là số nhập tay, còn lại là công thức.
- Không thấy bước nào sai về thứ tự công nghệ: cobot luôn rỗng tool trước khi lấy phôi mới ở STT 1 và 31, đảo đầu ở STT 17 và 26 hợp lý.
