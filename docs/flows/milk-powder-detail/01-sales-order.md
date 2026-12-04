# Bước 1 chi tiết: nhận đơn hàng (65 Order to cash)

[← Mục lục](README.md) · Tổng quan: [bước 1 ở luồng chính](../milk-powder-order-to-delivery.md#1-nhận-đơn-hàng-65-order-to-cash) · Tiếp: [bước 2](02-planning.md)

## Swimlane

```mermaid
sequenceDiagram
  participant KHG as Khách NPP-HCM
  participant BH as Admin bán hàng
  participant D365 as D365
  participant TD as Kiểm soát tín dụng
  participant KH as Kế hoạch
  KHG->>BH: Đơn đặt hàng 10.000 lon, giao 25/11
  BH->>D365: Tạo SO-26-0412, thêm dòng
  D365->>D365: Lấy giá từ trade agreement, tính VAT
  BH->>D365: Xác nhận đơn (confirm)
  D365->>D365: Kiểm tra hạn mức tại checkpoint confirm
  alt Vượt hạn mức
    D365->>TD: Đơn vào hàng chờ duyệt tín dụng
    TD-->>D365: Duyệt hoặc từ chối
  end
  D365-->>BH: Confirmation journal
  BH-->>KHG: Gửi xác nhận đơn
  D365-->>KH: Dòng SO thành nhu cầu cho lần chạy MRP tối nay
```

## Ví dụ xuyên suốt

| | Trước | Sau |
|---|---|---|
| Đơn bán | Chưa có | `SO-26-0412`, 1 dòng SP-800 × 10.000 lon × 360.000 đ = 3.600.000.000 đ + VAT 360.000.000 đ. Status *Open order*, document status *Confirmation* |
| Công nợ NPP-HCM | Dư nợ 800.000.000 đ (từ các đơn cũ), hạn mức 5.000.000.000 đ | Không đổi. Đơn chưa xuất hóa đơn thì chưa ghi công nợ |
| Tồn kho SP-800 | 0 | 0. Chưa giữ hàng (không có hàng để giữ) |
| Sổ cái | | Không có bút toán. Xác nhận đơn không ghi sổ |

Kiểm tra hạn mức: 800.000.000 dư nợ + 3.960.000.000 giá trị đơn gồm VAT = **4.760.000.000 < 5.000.000.000**, nên đạt.

## Thao tác D365

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | BH | Sales and marketing > Sales orders > All sales orders > **New** | Hộp thoại *Create sales order*: **Customer account** = NPP-HCM. *Invoice account* và *Currency* (VND) tự lấy từ khách. **Requested ship date** = 25/11/2026. **Site** = S1, **Warehouse** = NM1. Ô *Customer requisition* ghi số đơn đặt hàng của khách | Header SO-26-0412 (65.20.025.250.100) |
| 2 | BH | Trên SO, lưới **Sales order lines** | **Item number** = SP-800, **Quantity** = 10.000, **Unit** = lon. *Unit price* tự lên 360.000 từ trade agreement; giá khác thì kiểm tra lại agreement, không sửa tay. *Item sales tax group* = VAT10 | Dòng đơn (65.20.025.250.200). Tab *Delivery* của dòng có ngày giao cam kết |
| 3 | BH | Dòng đơn > **Product and supply** > *Delivery date control* | Xem ngày giao hệ thống tính được. Khi kho không có hàng, D365 cộng lead time, nên ngày tính ra có thể muộn hơn 25/11. Với MTO, đây là câu hỏi đầu tiên cần trả lời khách | Biết sớm đơn có giao kịp hay không. Xem tiếp ở bước 2 |
| 4 | BH | SO > **Sell** tab > **Generate** > **Confirm sales order** | Chọn *Quantity = All*, có thể in xác nhận gửi khách | Confirmation journal (65.20.025.250.300). Nếu credit management chặn ở checkpoint này thì đơn sang bước 5 |
| 5 | TD | Credit and collections > Credit management > **Credit management hold list** | Chỉ xảy ra khi đơn bị chặn. Xem lý do (vượt hạn mức, nợ quá hạn), rồi **Release** hoặc **Reject** | Đơn được tiếp tục hoặc bị giữ (65.50.050) |
| 6 | BH | SO > **General** > *Status* và **Detailed status** | Xác nhận đơn ở trạng thái *Open order*, document status *Confirmation* | (65.20.025.250.500) |

**Ba cách tạo đơn.** Ví dụ trên tạo tay (65.20.025.250). Nếu khách đã nhận báo giá thì vào **Sales quotations > All quotations > Follow up > Confirm** để báo giá tự thành đơn (65.20.025.125). Nếu nhà phân phối có hợp đồng khung thì mở **Sales agreements**, chọn dòng rồi **Release order** (65.20.025.175). Đơn tạo từ hợp đồng khung giữ giá và trừ dần vào lượng cam kết.

## Trạng thái chứng từ

| Chứng từ | Trường | Trước | Sau |
|---|---|---|---|
| SO-26-0412 | Status | | Open order |
| | Document status | | Confirmation |
| | Release status (kho WMS) | | Open, chưa release ra kho |
| Khách NPP-HCM | Credit hold | No | No |

Status của SO đi theo chuỗi *Open order → Delivered → Invoiced*. Document status cho biết **chứng từ cuối cùng đã ghi sổ**: *None → Confirmation → Picking list → Packing slip → Invoice*. Hai trường này hay bị nhầm với nhau. Bước 6 đẩy đơn sang *Delivered*, bước 7 sang *Invoiced*.

## Kiểm tra

- SO-26-0412 > **Totals**: 3.600.000.000 trước thuế, VAT 360.000.000, tổng 3.960.000.000.
- SO > **Sell** > **Journals** > *Sales order confirmation*: có một journal.
- Dòng đơn > **Inventory** > **On-hand**: SP-800 có 0 lon khả dụng. Đúng như mong đợi, và đó là lý do cần bước 2.

## Điểm dễ sai

- **Sửa giá tay trên dòng đơn.** Giá phải đến từ trade agreement. Sửa tay làm doanh thu lệch với hợp đồng và không có dấu vết để rà lại.
- **Không ghi Requested ship date.** MRP dùng ngày này để tính ngược ngày cần NVL. Ghi sai ngày thì mọi planned order ở bước 2 đều sai ngày theo.
- **Kiểm tra tín dụng chỉ ở lúc tạo đơn.** Hạn mức nên được kiểm lại ở cả lúc release ra kho và lúc xuất packing slip, vì giữa các thời điểm đó khách có thể đặt thêm đơn khác.
