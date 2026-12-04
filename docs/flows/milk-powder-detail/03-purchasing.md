# Bước 3 chi tiết: mua NVL và bao bì (75 Source to pay)

[← Mục lục](README.md) · Tổng quan: [bước 3 ở luồng chính](../milk-powder-order-to-delivery.md#3-mua-nvl-và-bao-bì-75-source-to-pay) · Trước: [bước 2](02-planning.md) · Tiếp: [bước 4](04-receiving.md)

## Swimlane

```mermaid
sequenceDiagram
  participant MH as Mua hàng
  participant D365 as D365
  participant QL as Trưởng phòng mua
  participant NCC as NCC (V-NLC, V-VICHAT, V-BAOBI)
  participant KHO as Kho
  MH->>D365: Firm 13 planned purchase order, gom theo NCC
  D365-->>MH: PO-26-1101 / 1102 / 1103, approval status Draft
  MH->>D365: Gắn PA-0007 cho PO-26-1101, kiểm giá
  MH->>QL: Submit workflow duyệt PO
  QL-->>D365: Approved
  MH->>D365: Confirm PO (purchase order confirmation)
  D365-->>NCC: Gửi PO (email / cổng NCC)
  NCC-->>MH: Xác nhận ngày giao
  D365-->>KHO: Dòng PO mở, hiện trên Arrival overview
```

## Ví dụ xuyên suốt

| PO | NCC | Dòng | Giao | Trước thuế (đ) | VAT (đ) | Tổng (đ) |
|---|---|---|---|---:|---:|---:|
| PO-26-1101 | V-NLC, theo hợp đồng khung PA-0007 | SMP 4.000 kg, BEO 2.000 kg, LAC 1.680 kg | 13/11 | 1.320.000.000 | 132.000.000 | 1.452.000.000 |
| PO-26-1102 | V-VICHAT | VIT-D3, VIT-MIX, KHOANG, DHA, MALTO | 10/11 | 180.000.000 | 18.000.000 | 198.000.000 |
| PO-26-1103 | V-BAOBI | LON, NAP, MUONG, NHAN, THUNG | 13/11 | 300.000.000 | 30.000.000 | 330.000.000 |
| | | | | **1.800.000.000** | **180.000.000** | **1.980.000.000** |

Sau bước này: 3 PO ở approval status *Confirmed*, status *Open order*. Hợp đồng PA-0007 đã dùng 4.000 trên 50.000 kg SMP cam kết. Sổ cái **chưa có bút toán**, vì PO là cam kết, chưa phải giao dịch.

## Thao tác D365

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | MH | Master planning > Planned orders > **Planned purchase orders** (50.35.200.920) | Lọc status *Approved*. Chọn cả 13 dòng > **Firm**. Trong hộp thoại firm, bật **gom theo NCC** (grouping by vendor) | 3 PO thay vì 13 (75.40.080.100.250) |
| 2 | MH | Procurement and sourcing > Purchase orders > All purchase orders > PO-26-1101 | Gắn dòng PO vào hợp đồng **PA-0007** để giá và lượng trừ vào cam kết. Nếu firm không tự gắn, gắn trên dòng PO | PO theo hợp đồng khung (75.40.030.700) |
| 3 | MH | Từng PO > **Lines** | Kiểm tra: đơn giá khớp giá chuẩn (khác thì sinh chênh lệch giá mua), *Delivery date* khớp planned order, *Site/Warehouse* = S1/NM1, *Item sales tax group* = VAT10 | PO sạch, sẵn sàng duyệt |
| 4 | MH | PO > **Workflow** > **Submit** | Áp dụng khi bật change management cho PO (Procurement and sourcing parameters). Quy tắc ví dụ: PO > 500 triệu phải qua trưởng phòng | Approval status *In review* |
| 5 | QL | Work item trong **Action center** hoặc trên PO > Workflow > **Approve** | | Approval status *Approved* |
| 6 | MH | PO > **Purchase** tab > **Confirm** | In hoặc gửi email PO cho NCC từ journal xác nhận | Purchase order confirmation journal. Approval status *Confirmed* |
| 7 | MH | PO > **Purchase** > *Confirmed delivery date* trên dòng | Ghi ngày NCC xác nhận. Nếu ngày xác nhận muộn hơn ngày yêu cầu, lần chạy MRP sau sẽ báo action message (50.35.700.200) | Ngày cung thật đi vào kế hoạch |
| 8 | MH | Procurement and sourcing > **Purchase order follow-up**; All purchase orders, lọc *Open order* (75.40.050) | Mỗi sáng xem PO sắp tới hạn hoặc trễ hạn, nhắc NCC | |

**Đi qua đề nghị mua (requisition) khi nào?** Khi công ty bắt buộc bộ phận dùng hàng xin duyệt ngân sách trước khi mua. Luồng khi đó là *planned purchase order → purchase requisition (75.40.010.100) → duyệt → PO (75.40.030.800)*. Với NVL sản xuất chạy theo MRP, phần lớn công ty bỏ qua bước này, vì MRP đã là căn cứ mua. Ví dụ này cũng bỏ qua.

## Trạng thái chứng từ

| Chứng từ | Trường | Sau firm | Sau duyệt | Sau confirm |
|---|---|---|---|---|
| PO-26-1101/1102/1103 | Approval status | Draft | Approved | **Confirmed** |
| | Status | Open order | Open order | Open order |
| | Document status | None | None | Purchase order |
| PA-0007 | Đã dùng / cam kết | | | 4.000 / 50.000 kg |

Status của PO đi theo chuỗi *Open order → Received → Invoiced*. Bước 4 đẩy PO sang *Received*, còn hóa đơn NCC ở bước 7 đẩy sang *Invoiced*. Sau *Confirmed*, mọi thay đổi trên PO (số lượng, ngày, giá) sẽ đưa PO về *Draft* và phải duyệt lại nếu bật change management. Đây là *change order* (75.40.050.600).

## Kiểm tra

- Mỗi PO > **Purchase** > **Journals** > *Purchase order confirmations*: có journal version 1.
- Released product SMP > **Plan** > **Net requirements**: cung là PO-26-1101 ngày 13/11, nhu cầu là B-26-0502 ngày 16/11, không còn planned order.
- PA-0007 > **Released order lines**: thấy dòng PO-26-1101.

## Điểm dễ sai

- **Firm từng dòng một**, ra 13 PO. NCC nhận 13 email, kế toán đối chiếu 13 hóa đơn. Luôn gom theo NCC.
- **Sửa đơn giá trên PO thay vì sửa trade agreement.** Khi dùng giá chuẩn, mọi khoản chênh giữa giá PO và giá chuẩn đều thành chênh lệch giá mua lúc ghi hóa đơn. Giá NCC đổi hẳn thì đổi trade agreement, rồi xem xét đổi giá chuẩn (90.50.048.100).
- **Không ghi confirmed delivery date.** MRP tiếp tục tin vào ngày yêu cầu. Khi NCC giao trễ, kế hoạch sản xuất không được cảnh báo kịp.
