# Bước 5 chi tiết: sản xuất (70 Plan to produce)

[← Mục lục](README.md) · Tổng quan: [bước 5 ở luồng chính](../milk-powder-order-to-delivery.md#5-sản-xuất-70-plan-to-produce) · Trước: [bước 4](04-receiving.md) · Tiếp: [bước 6](06-shipping.md)

Bước này có bốn phần, chạy theo thứ tự: **5a** lệnh NLHH (13/11) → **5b** lệnh sản phẩm (16–17/11) → **5c** QC BTP (17–21/11) → **5d** kết thúc lệnh (23/11). QC không đạt nằm ở [nhánh ngoại lệ 2](../milk-powder-exceptions.md#2-qc-btp-không-đạt).

## Swimlane

```mermaid
sequenceDiagram
  participant KH as Kế hoạch
  participant KHO as Kho
  participant SX as Xưởng
  participant QC as QC
  participant QA as QA
  participant GT as Kế toán giá thành
  Note over KH,GT: 5a. Lệnh NLHH B-26-0501, 13/11
  KH->>KHO: Release B-26-0501 → raw material picking work
  KHO->>SX: Soạn 5 vi chất ra PROD-IN
  SX->>SX: Cân chia (dispensing), start, trộn
  SX->>KHO: Picking list + RAF 320 kg, lô NLHH-261113-01
  KHO->>KHO: Cất 16 bao vào NLHH-STORE
  Note over KH,GT: 5b. Lệnh SP-800 B-26-0502, 16–17/11
  KH->>KHO: Release B-26-0502 → raw material picking work
  KHO->>SX: Soạn 16 bao NLHH + NL chính + bao bì ra PROD-IN
  SX->>SX: Start, trộn, đóng lon
  SX->>KHO: Picking list + RAF 10.000 lon, lô 261117A, status CL
  KHO->>KHO: Cất vào FG-B01 (vẫn CL)
  Note over KH,GT: 5c. QC, 17–21/11
  KHO->>QC: Quality order QO-26-0301 tự sinh khi RAF
  QC->>QC: Lấy 10 lon mẫu, kiểm, nhập kết quả
  QC->>QA: Validate: Pass
  QA->>KHO: Đổi status lô 261117A: CL → KD
  Note over KH,GT: 5d. Kết thúc lệnh, 23/11
  GT->>GT: End B-26-0501, B-26-0502, xem variance
```

## Ví dụ xuyên suốt

| Thời điểm | Chứng từ D365 | Lô vào → lô ra | Bút toán (đ) |
|---|---|---|---|
| 13/11 | Picking list journal của B-26-0501 | VD-2611 1,6 kg · VM-2611 30,4 · KM-2611 128 · DHA-2611 32 · MD-2611 128 kg | Nợ 154 (NLHH) / Có 1522: 180.000.000 |
| 13/11 | RAF journal của B-26-0501 | → **NLHH-261113-01**, 320 kg = 16 bao, hạn 14/05/2027, status `KD` | Nợ 1523 / Có 154 (NLHH): 180.000.000 |
| 16/11 | Picking list journal của B-26-0502 | NLHH-261113-01 320 kg · SMP-2610A 4.000 · BEO-2610B 2.000 · LAC-2610C 1.680 kg · bao bì (không lô) | Nợ 154 (SANPHAM) / Có 1521 1.320.000.000, Có 1523 180.000.000, Có 1524 300.000.000 |
| 17/11 | RAF journal của B-26-0502 | → **261117A**, 10.000 lon, hạn 16/11/2028, status **`CL`** (BTP) | Nợ 155 / Có 154 (SANPHAM): 1.800.000.000 |
| 21/11 | Quality order QO-26-0301 Pass, đổi status | 261117A: `CL` → `KD` (thành phẩm) | Không có |
| 23/11 | End B-26-0501, B-26-0502 | | Variance = 0, vì thực tế bằng chuẩn |

Sau bước này: 1521, 1522, 1523, 1524 và 154 đều về 0. 155 = 1.800.000.000 (10.000 lon × 180.000). Lô **VD-2611** giờ nằm trong lô **261117A**. Cây truy xuất là *261117A ← NLHH-261113-01 ← VD-2611*.

## 5a. Lệnh NLHH (B-26-0501)

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | KH | Production control > Production orders > **All production orders** > B-26-0501 > **Estimate** | Hệ thống tính lượng NVL và giá thành dự toán | Status *Estimated* |
| 2 | KH | Cùng lệnh > **Schedule** > Operations scheduling (70.20.030.300) | Lệnh chạy trên MIX-P ngày 13/11. Sắp thứ tự trên schedule board (70.20.030.400): mẻ không dị ứng trước | Status *Scheduled* |
| 3 | KH | Cùng lệnh > **Release** (70.20.040.200); hoặc Warehouse management > Release to warehouse > Automatic release of production orders (70.20.040.100) | Release ra kho: sinh **raw material picking work** cho 5 vi chất, từ NVL-A01 tới PROD-IN | Status *Released* |
| 4 | KHO | Thiết bị cầm tay > menu **Soạn NVL** (60.40.030.400, 70.30.030.500) | Quét work → quét LP nguồn → **quét lô** (VD-2611…) → quét vị trí PROD-IN | Work *Closed*. Vi chất nằm ở PROD-IN |
| 5 | SX | B-26-0501 > **Dispensing** (production dispensing ticket, 70.30.030.450) | Cân VIT-D3 1,6 kg và VIT-MIX 30,4 kg trên cân có hiệu chuẩn, ghi lượng cân thực tế cho từng lô | Phiếu cân chia làm bằng chứng cho hồ sơ mẻ |
| 6 | SX | B-26-0501 > **Start** (70.30.010.100); hoặc Job card device (70.30.010.300) | Trong hộp thoại Start, để *Post picking list now* = No, vì tiêu hao sẽ ghi tay ở bước 7 | Status *Started* |
| 7 | SX | B-26-0501 > **View** > **Picking list journals** > New > **Create lines** (70.30.030.400) | *Proposal* = Remaining quantity. Kiểm từng dòng: **Batch number** đúng lô đã soạn, *Location* = PROD-IN. Sửa lượng nếu cân thực tế khác định mức. **Post** | Picking list journal. Lô vi chất trừ khỏi tồn |
| 8 | SX | Production control > Production orders journals > **Report as finished** (70.30.050.200) | Dòng mới: **Production** = B-26-0501, **Good quantity** = 320 kg, **Batch number** để trống (hệ thống cấp NLHH-261113-01), **Inventory status** = `KD`, **License plate** mới, **End job** = Yes. **Post** | Status *Reported as finished*. Lô NLHH ở PROD-OUT |
| 9 | KHO | Thiết bị cầm tay > menu **Cất hàng** | Quét LP → thiết bị chỉ **NLHH-STORE** (location directive cho nhóm NL-NLHH) → quét xác nhận | 16 bao nằm ở NLHH-STORE, status `KD` |

NLHH là nguyên liệu và không QC, nên RAF đặt thẳng status `KD`. Quality association chỉ khai báo cho SP-800, vì vậy lệnh này không sinh quality order.

## 5b. Lệnh sản phẩm (B-26-0502)

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | KH | B-26-0502 > Estimate → Schedule → **Release** (14/11) | Lệnh chạy MIX-1 ngày 16/11, CAN-1 ngày 16–17/11. Release sinh picking work cho 13 dòng công thức | Status *Released* |
| 2 | KHO | Thiết bị cầm tay > **Soạn NVL** (60.40.030.400) | Bao NLHH-01: thiết bị chỉ **NLHH-STORE**, lô xếp theo FEFO (chỉ có NLHH-261113-01). NL chính: chỉ lô SMP-2610A… Bao bì: không hỏi lô. Mọi thứ về PROD-IN | Work *Closed* |
| 3 | SX | B-26-0502 > **Start** 16/11 | *Post picking list now* = No | Status *Started* |
| 4 | SX | B-26-0502 > Picking list journal > Create lines > **Post** (70.30.030.400, hoặc 70.30.030.500 quét bằng thiết bị cầm tay) | Mỗi dòng có lô mang trúng **lô đã soạn**: NLHH-261113-01 320 kg, SMP-2610A 4.000 kg… THUNG 834 cái | Cây truy xuất nối 261117A với các lô vào |
| 5 | SX | Report as finished journal, 17/11 | **Good quantity** = 10.000 lon, **Batch** = 261117A (cấp tự động theo LO-SP), **Inventory status** = **`CL`**, **End job** = Yes. **Post** | Status *Reported as finished*. Lô BTP 261117A ở PROD-OUT. Quality order **QO-26-0301** tự sinh từ quality association |
| 6 | KHO | Thiết bị cầm tay > **Cất hàng** | Quét LP → **FG-B01** | 10.000 lon BTP ở FG-B01, status `CL`. MRP và phân bổ đơn bán bỏ qua lô này |

**Phát hiện lon lỗi ngay trên chuyền** (lon móp, ghép mí hỏng) thì ghi vào ô *Error quantity* của RAF journal (70.30.050.600) hoặc ghi phế phẩm (70.60.065.600), để lon lỗi không vào kho. Ví dụ này không có lon lỗi.

## 5c. QC BTP (QO-26-0301)

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | QC | Inventory management > Periodic tasks > Quality management > **Quality orders** (70.60.020.800) | Mở QO-26-0301: *Reference type* = Production, *Reference* = B-26-0502, **Batch** = 261117A, *Test group* = TG-SP800, *Quantity* = 10 lon (theo item sampling S10) | Lấy 10 lon mẫu, ủ vi sinh 72 giờ |
| 2 | QC | QO-26-0301 > **Results** | Ghi kết quả từng test: độ ẩm **2,4%** (≤ 3) · đạm **11,2 g/100 g** · vitamin D **9,8 µg/100 g** · Enterobacteriaceae **không phát hiện** · Salmonella **không phát hiện/25 g** | Mỗi kết quả có *Test result* = Pass. Batch attribute của 261117A được cập nhật (70.60.020.300) |
| 3 | QC | QO-26-0301 > **Validate**, ngày 21/11 | | Quality order status **Pass** |
| 4 | QA | Đổi inventory status của lô 261117A từ `CL` sang `KD`: thiết bị cầm tay, menu **Đổi status**; hoặc chức năng đổi status trên On-hand list | Chỉ QA có quyền chạy menu này. Một số phiên bản cho phép quality order tự đổi status khi validate; kiểm tra trên demo trước khi dựa vào tính năng đó | 10.000 lon `KD`: BTP thành **thành phẩm**, được bán |

**Mẫu kiểm phá hủy.** Thực tế 10 lon mẫu bị mở ra, không bán được nữa. Nếu test được đánh dấu *destructive*, D365 trừ 10 lon khỏi tồn khi validate, và đơn chỉ còn đủ 9.990 lon. Để số liệu tròn, ví dụ giả định mẫu không phá hủy. Khi chạy thật, phải cộng lượng mẫu vào cỡ mẻ: lệnh 10.010 lon cho đơn 10.000.

## 5d. Kết thúc lệnh

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | GT | All production orders > B-26-0501 > **End** (70.30.070.300) | Kết thúc lệnh NLHH trước. Bật *End job*. Hệ thống so giá thực tế với giá chuẩn | Status **Ended**. Variance 0 |
| 2 | GT | B-26-0502 > **End** | | Status **Ended**. Variance 0 |
| 3 | GT | B-26-0502 > **View** > **Price calculation** | Xem bảng so sánh dự toán và thực tế theo từng dòng công thức | Không có chênh lệch |

**Khi nào variance khác 0?** Khi lượng tiêu hao thực tế khác định mức (cân dư vitamin, hao hụt bột) hoặc giá mua khác giá chuẩn. Ví dụ: cân VIT-MIX 31,0 kg thay vì 30,4 kg thì lệnh NLHH có variance 0,6 × 1.500.000 = 900.000 đ, ghi vào 632 khi End.

## Trạng thái chứng từ

| Chứng từ | 13/11 | 16/11 | 17/11 | 21/11 | 23/11 |
|---|---|---|---|---|---|
| B-26-0501 (NLHH) | Released → Started → **Reported as finished** | | | | **Ended** |
| B-26-0502 (SP-800) | | Released (14/11) → **Started** | **Reported as finished** | | **Ended** |
| QO-26-0301 | | | Open | **Pass** | |
| Lô NLHH-261113-01 | `KD`, 320 kg | 0 kg (đã tiêu hao) | | | |
| Lô 261117A | | | `CL`, 10.000 lon | **`KD`**, 10.000 lon | |

## Kiểm tra

- Inventory management > Inquiries and reports > Tracing > **Item tracing** (70.70.030.100): truy ngược từ 261117A phải ra NLHH-261113-01, rồi tới VD-2611 và 4 lô vi chất khác. Truy xuôi từ VD-2611 (70.70.030.200) phải ra 261117A.
- B-26-0502 > **Production** > **Inventory transactions**: dòng nhập 10.000 lon lô 261117A, các dòng xuất NVL kèm lô.
- On-hand list ngày 18/11: 261117A ở status `CL`. Ngày 21/11 sau khi đổi: `KD`.
- Cost accounting > Inquiries and reports > **Work in process statement** (70.70.010.200): WIP của cả hai lệnh bằng 0 sau khi End.

## Điểm dễ sai

- **Để picking list tự chọn lô** (flushing *Start* hoặc *Finish* không có lô cụ thể). Hệ thống lấy bất kỳ lô nào ở PROD-IN, nên cây truy xuất có thể sai. Phải tiêu hao đúng lô đã soạn.
- **RAF SP-800 mà quên chọn status `CL`.** Lô vào thẳng `KD`, kho có thể soạn giao trước khi QC xong. Tốt nhất là đặt status mặc định cho đầu ra sản xuất, để người dùng không phải nhớ.
- **Ai cũng đổi được status.** Phải phân quyền: chỉ vai trò QA được dùng menu đổi status từ `CL` sang `KD`. Đây là nguyên tắc *người làm không tự kết luận* ở [nhánh trả hàng](../milk-powder-exceptions.md#ai-quyết-định).
- **End lệnh không theo thứ tự cấp.** Với giá chuẩn, bao NLHH luôn xuất theo 562.500 đ/kg, nên thứ tự End không làm đổi giá trị. Nhưng nếu sau này đổi sang giá thực tế (FIFO, bình quân), thì giá NLHH chỉ cuối cùng khi lệnh NLHH đã End. Nên tập thói quen End từ cấp thấp lên ngay từ đầu.
