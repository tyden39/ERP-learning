# Luồng sữa bột chi tiết: thao tác D365 từng bước

[Luồng chính](../milk-powder-order-to-delivery.md) trả lời câu hỏi *bước nào, mã nào*. Thư mục này đi sâu hơn một tầng và trả lời câu hỏi *ai làm, trên màn hình nào, nhập gì, chứng từ nào sinh ra, trạng thái đổi ra sao*. Cả thư mục dùng chung **một đơn hàng chạy xuyên suốt**, nên số lượng, số lô và số tiền ở file sau nối tiếp file trước.

Menu path và tên system process lấy từ `d365-bpc/catalog.jsonl` (cấp 4 scenario, cấp 5 system process). Tên trường và trạng thái chứng từ lấy theo giao diện D365 SCM tiêu chuẩn. Chỗ nào phụ thuộc phiên bản hoặc tính năng tùy chọn thì có ghi chú *kiểm tra trên demo*.

## Mục lục

| File | Bước | Nội dung chính |
|---|---|---|
| [00-setup.md](00-setup.md) | 0 | Dữ liệu gốc và tham số: kho, mã hàng, nhóm dimension, công thức, giá chuẩn, coverage, QC, kế toán |
| [01-sales-order.md](01-sales-order.md) | 1 | Tạo đơn bán, kiểm tra hạn mức tín dụng, xác nhận đơn |
| [02-planning.md](02-planning.md) | 2 | Chạy master planning, đọc planned order, firm |
| [03-purchasing.md](03-purchasing.md) | 3 | PO từ hợp đồng khung, duyệt, xác nhận với NCC, theo dõi |
| [04-receiving.md](04-receiving.md) | 4 | Nhận hàng bằng thiết bị cầm tay, ghi lô và hạn dùng, cất hàng, product receipt |
| [05-production.md](05-production.md) | 5 | Lệnh NLHH, lệnh sản phẩm, QC BTP, kết thúc lệnh |
| [06-shipping.md](06-shipping.md) | 6 | Release, wave, soạn FEFO, đóng gói, COA, xếp xe, xác nhận giao |
| [07-cash-and-trace.md](07-cash-and-trace.md) | 7 | Hóa đơn bán, hóa đơn NCC và đối chiếu 3 chiều, thanh toán, truy xuất lô |
| [08-period-close.md](08-period-close.md) | 8 | Khóa sổ tháng 11/2026 với số dư thật của ví dụ |

Mỗi file bước 1–8 có cùng bố cục:

1. **Swimlane**: ai bàn giao gì cho ai.
2. **Ví dụ xuyên suốt**: trạng thái trước và sau bước, với số liệu của đơn `SO-26-0412`.
3. **Thao tác D365**: bảng từng thao tác gồm vai trò, menu path, trường cần nhập, kết quả.
4. **Trạng thái chứng từ**: chứng từ đổi trạng thái thế nào.
5. **Kiểm tra**: xem ở đâu để biết bước đã làm đúng.

## Vai trò

| Mã | Vai trò | Phụ trách bước |
|---|---|---|
| `BH` | Admin bán hàng / CSKH | 1, 7 (gửi hóa đơn) |
| `TD` | Kiểm soát tín dụng (kế toán công nợ phải thu) | 1, 7 (thu tiền) |
| `KH` | Kế hoạch sản xuất (planner) | 2, 5 (firm, lập lịch, release) |
| `MH` | Mua hàng (buyer) | 3 |
| `KHO` | Thủ kho, nhân viên kho dùng thiết bị cầm tay | 4, 5 (cấp NVL, cất hàng), 6 |
| `DP` | Điều phối vận tải | 6 |
| `SX` | Tổ trưởng / công nhân vận hành xưởng | 5 |
| `QC` | Kiểm nghiệm (lấy mẫu, nhập kết quả) | 5, 6 (COA) |
| `QA` | Đảm bảo chất lượng (kết luận lô, đổi status) | 5 |
| `AP` | Kế toán công nợ phải trả | 7, 8 |
| `GT` | Kế toán giá thành | 5 (kết thúc lệnh), 8 |
| `TH` | Kế toán tổng hợp | 8 |

## Swimlane toàn luồng

Mỗi mũi tên là một lần bàn giao, ghi kèm chứng từ hoặc tín hiệu được truyền. Sơ đồ đọc từ trên xuống theo thời gian.

```mermaid
sequenceDiagram
  autonumber
  participant KHG as Khách (NPP-HCM)
  participant BH as Bán hàng
  participant TD as Tín dụng
  participant KH as Kế hoạch
  participant MH as Mua hàng
  participant NCC as NCC
  participant KHO as Kho
  participant SX as Xưởng
  participant QC as QC/QA
  participant KT as Kế toán
  KHG->>BH: Đặt 10.000 lon, giao 25/11
  BH->>TD: SO-26-0412 chờ kiểm tra hạn mức
  TD-->>BH: Đạt, xác nhận đơn
  BH->>KH: Dòng SO là nhu cầu cho MRP
  KH->>MH: Planned purchase order (13 mã NVL, bao bì)
  KH->>SX: Batch order B-26-0501 (NLHH), B-26-0502 (SP-800)
  MH->>NCC: PO-26-1101/1102/1103
  NCC->>KHO: Giao hàng 10/11 (vi chất), 13/11 (NL chính, bao bì)
  KHO->>KT: Product receipt (Nợ 152 / Có 331 chưa HĐ)
  NCC->>KT: Hóa đơn NCC
  KH->>KHO: Release lệnh NLHH ra kho
  KHO->>SX: Soạn vi chất ra xưởng
  SX->>KHO: RAF lô NLHH-261113-01, cất vào NLHH-STORE
  KH->>KHO: Release lệnh SP-800
  KHO->>SX: Soạn bao NLHH + NL chính + bao bì
  SX->>KHO: RAF lô 261117A, status CL (BTP)
  KHO->>QC: Quality order QO-26-0301 tự sinh
  QC-->>KHO: Đạt, đổi status sang KD (thành phẩm)
  KT->>KT: Kết thúc lệnh, ghi variance
  BH->>KHO: Release đơn ra kho
  KHO->>DP: Load đã soạn và đóng gói
  DP->>KHG: Giao hàng 25/11, COA, POD 26/11
  KHO->>BH: Packing slip
  BH->>KHG: Hóa đơn bán 25/11
  KT->>KT: Khóa sổ tháng 11 (01–05/12)
  KHG->>KT: Thanh toán 25/12 (tháng sau)
  KT->>NCC: Thanh toán theo hạn (tháng sau)
```

## Ví dụ xuyên suốt: dữ liệu chung

Mọi số chứng từ, số lô, đơn giá và tên đối tác đều là **giả định**. Đơn giá không có VAT. VAT 10% cho cả mua và bán, giống luồng chính.

**Đơn hàng.** Khách `NPP-HCM` (nhà phân phối) đặt **10.000 lon SP-800** ngày 02/11/2026, giao ngày 25/11/2026, giá 360.000 đ/lon. Kho đầu kỳ không có NVL, NLHH hay thành phẩm, nên mọi thứ đều phải mua và sản xuất.

**Công thức** (chi tiết ở [00-setup.md](00-setup.md#7-công-thức)):

| Công thức | Cho | Thành phần |
|---|---|---|
| `NLHH-01` premix | 100 kg | VIT-D3 0,5 kg · VIT-MIX 9,5 kg · KHOANG 40 kg · DHA 10 kg · MALTO 40 kg |
| `SP-800` lon 800 g | 1.000 lon (800 kg bột) | SMP 400 kg · BEO 200 kg · LAC 168 kg · NLHH-01 32 kg (4%) · LON, NAP, MUONG, NHAN mỗi loại 1.000 · THUNG 83,4 |

**Nhu cầu bung ra cho 10.000 lon và giá mua** (đơn giá bằng giá chuẩn, nên không có chênh lệch giá mua):

| Mã | Tên | SL | ĐVT | Đơn giá (đ) | Thành tiền (đ) | NCC | Tài khoản |
|---|---|---:|---|---:|---:|---|---|
| SMP | Bột sữa gầy | 4.000 | kg | 204.000 | 816.000.000 | V-NLC | 1521 |
| BEO | Bột béo thực vật | 2.000 | kg | 210.000 | 420.000.000 | V-NLC | 1521 |
| LAC | Lactose | 1.680 | kg | 50.000 | 84.000.000 | V-NLC | 1521 |
| VIT-D3 | Vitamin D3 | 1,6 | kg | 2.000.000 | 3.200.000 | V-VICHAT | 1522 |
| VIT-MIX | Vitamin hỗn hợp | 30,4 | kg | 1.500.000 | 45.600.000 | V-VICHAT | 1522 |
| KHOANG | Khoáng hỗn hợp | 128 | kg | 250.000 | 32.000.000 | V-VICHAT | 1522 |
| DHA | DHA | 32 | kg | 2.900.000 | 92.800.000 | V-VICHAT | 1522 |
| MALTO | Maltodextrin (chất mang) | 128 | kg | 50.000 | 6.400.000 | V-VICHAT | 1522 |
| LON | Lon rỗng | 10.000 | cái | 20.000 | 200.000.000 | V-BAOBI | 1524 |
| NAP | Nắp | 10.000 | cái | 3.000 | 30.000.000 | V-BAOBI | 1524 |
| MUONG | Muỗng | 10.000 | cái | 2.000 | 20.000.000 | V-BAOBI | 1524 |
| NHAN | Nhãn | 10.000 | cái | 2.915 | 29.150.000 | V-BAOBI | 1524 |
| THUNG | Thùng carton 12 lon | 834 | cái | 25.000 | 20.850.000 | V-BAOBI | 1524 |
| | **Cộng** | | | | **1.800.000.000** | | |

**Giá chuẩn** (từ cost rollup ở bước 0): NLHH-01 = 180.000.000 / 320 kg = **562.500 đ/kg**. SP-800 = 132.000 NL chính + 18.000 NLHH + 30.000 bao bì = **180.000 đ/lon**. Đây đúng là bảng bút toán của luồng chính (30 và 60 triệu) nhân 60, nên có thể đối chiếu hai tài liệu với nhau.

**Chuỗi chứng từ:**

| Ngày | Chứng từ | Số | Bước |
|---|---|---|---|
| 02/11 | Đơn bán | SO-26-0412 | [1](01-sales-order.md) |
| 02/11 | Lần chạy MRP | plan `MP` | [2](02-planning.md) |
| 03/11 | Batch order NLHH / sản phẩm | B-26-0501 / B-26-0502 | [2](02-planning.md) |
| 03/11 | PO NL chính (từ hợp đồng khung PA-0007) / vi chất / bao bì | PO-26-1101 / 1102 / 1103 | [3](03-purchasing.md) |
| 10/11 | Product receipt vi chất (PO-26-1102) | PRC-26-2201 | [4](04-receiving.md) |
| 13/11 | Product receipt NL chính (PO-26-1101) / bao bì (PO-26-1103) | PRC-26-2202 / PRC-26-2203 | [4](04-receiving.md) |
| 11/11, 14/11 | Hóa đơn NCC: V-VICHAT / V-NLC, V-BAOBI | VI-26-0601 / 0602, 0603 | [7](07-cash-and-trace.md) |
| 13/11 | Lô NLHH | NLHH-261113-01 (16 bao × 20 kg) | [5](05-production.md) |
| 17/11 | Lô BTP / thành phẩm | 261117A (10.000 lon) | [5](05-production.md) |
| 17/11 → 21/11 | Quality order | QO-26-0301 | [5](05-production.md) |
| 24/11 | Wave / load / shipment | WAV-26-0088 / LD-26-0145 / SH-26-0145 | [6](06-shipping.md) |
| 25/11 | Packing slip / hóa đơn bán | PS-26-0412 / INV-26-0412 | [6](06-shipping.md), [7](07-cash-and-trace.md) |
| 01–05/12 | Khóa sổ tháng 11 | | [8](08-period-close.md) |
| 11/12 → 25/12 | Thanh toán NCC, nộp VAT, khách trả tiền | | [7](07-cash-and-trace.md) |

Lead time trong ví dụ được rút ngắn để cả vòng nằm gọn trong tháng 11. Ví dụ giả định V-NLC giao từ kho trong nước sau 7 ngày, không phải nhập khẩu 2–3 tháng như ghi chú ở luồng chính.
