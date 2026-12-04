# Bước 4 chi tiết: nhận hàng (60 Inventory to deliver)

[← Mục lục](README.md) · Tổng quan: [bước 4 ở luồng chính](../milk-powder-order-to-delivery.md#4-nhận-hàng-60-inventory-to-deliver) · Trước: [bước 3](03-purchasing.md) · Tiếp: [bước 5](05-production.md)

NVL không QC đầu vào, nên **cửa kho là chốt kiểm duy nhất**: thủ kho đếm số lượng, nhìn bao bì, đọc nhãn lô và hạn dùng. Nhận thiếu, giao trễ hoặc hàng hỏng nằm ở [nhánh ngoại lệ 1](../milk-powder-exceptions.md#1-nhận-thiếu-giao-trễ-hàng-hỏng-ở-cửa-kho).

## Swimlane

```mermaid
sequenceDiagram
  participant NCC as Xe NCC
  participant KHO as Thủ kho (thiết bị cầm tay)
  participant D365 as D365
  participant MH as Mua hàng
  participant KT as Kế toán
  NCC->>KHO: Giao hàng + phiếu giao của NCC
  KHO->>KHO: Đếm, nhìn bao bì, đọc nhãn lô và hạn
  KHO->>D365: Quét PO, mã hàng, số lượng, lô, hạn dùng, license plate
  D365-->>KHO: Hàng registered ở RECV, status KD, sinh put-away work
  KHO->>D365: Cất hàng: quét LP, xác nhận vị trí NVL-A0x
  KHO->>D365: Post product receipt theo số phiếu giao NCC
  D365-->>KT: Nợ 152x / Có 331 chưa có hóa đơn
  D365-->>MH: PO chuyển sang Received
```

## Ví dụ xuyên suốt

| Ngày | Product receipt | PO | Mã → lô NCC (hạn dùng) | Vị trí cất | Bút toán (đ) |
|---|---|---|---|---|---|
| 10/11 | PRC-26-2201 (phiếu giao NCC `DN-88120`) | PO-26-1102 | VIT-D3 → **VD-2611** (30/11/2027) · VIT-MIX → VM-2611 · KHOANG → KM-2611 · DHA → DHA-2611 · MALTO → MD-2611 | NVL-A01 | Nợ 1522 180.000.000 / Có 331 chưa HĐ |
| 13/11 | PRC-26-2202 (`NLC-5521`) | PO-26-1101 | SMP → SMP-2610A · BEO → BEO-2610B · LAC → LAC-2610C | NVL-A02…A05 | Nợ 1521 1.320.000.000 / Có 331 chưa HĐ |
| 13/11 | PRC-26-2203 (`BB-0907`) | PO-26-1103 | LON, NAP, MUONG, NHAN, THUNG (không quản lý lô) | NVL-B01…B03 | Nợ 1524 300.000.000 / Có 331 chưa HĐ |

Lô `VD-2611` đáng để ý: đây chính là lô vitamin D mà [nhánh thu hồi](../milk-powder-exceptions.md#4-thu-hồi-do-ncc-báo-lô-vi-chất-có-vấn-đề) giả định NCC báo lỗi. Dõi theo lô này qua bước 5 để thấy nó đi vào lon nào.

Sau bước này: 13 mã có tồn ở status `KD`, MRP và sản xuất dùng được ngay. 331 chưa có hóa đơn = 1.800.000.000.

## Thao tác D365

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | KHO | Warehouse management > Inbound > **Arrival overview** (60.30.010.100.010) | Sáng 10/11, lọc theo ngày: thấy PO-26-1102 sắp về. Có thể **Start arrival** để giữ cửa nhận | Biết trước xe nào tới |
| 2 | KHO | Ngoài cửa kho | Đếm số kiện, nhìn bao bì. Bao rách, ướt hoặc thiếu nhãn lô thì **từ chối ngay**, không quét | Chỉ hàng đạt mới vào hệ thống |
| 3 | KHO | Thiết bị cầm tay > menu **Nhận PO** (purchase order line receiving) | Quét hoặc nhập: **PO** = PO-26-1102 → **Item** = VIT-D3 → **Qty** = 1,6 kg → **Batch number** = VD-2611 (lấy từ nhãn NCC) → **Expiration date** = 30/11/2027 (hoặc ngày sản xuất, để hệ thống cộng shelf life) → **License plate** dán lên pallet. Làm lại cho từng mã | Dòng PO được registered tại `RECV`, inventory status mặc định `KD` (60.30.010.100.100) |
| 4 | KHO | Thiết bị cầm tay > menu **Cất hàng** (put away) | Quét license plate. Thiết bị chỉ vị trí theo location directive (NVL-A01), quét vị trí để xác nhận | Put-away work *Closed*, hàng ở NVL-A01 (60.30.030.100) |
| 5 | KHO | Procurement and sourcing > Purchase orders > All purchase orders > PO-26-1102 > **Receive** tab > **Product receipt** | **Quantity** = *Registered quantity*. **Product receipt** = DN-88120 (số phiếu giao của NCC, để kế toán đối chiếu). **Date** = 10/11 | Product receipt PRC-26-2201 được post (60.30.010.100.200) |
| 6 | KHO | Lặp lại bước 1–5 ngày 13/11 cho PO-26-1101 và PO-26-1103 | Bao bì không có lô, nên thiết bị không hỏi batch number | PRC-26-2202, PRC-26-2203 |

**Post product receipt theo lô thay vì từng PO.** Khi nhận nhiều PO một ngày, dùng *Post product receipts in batch* (thao tác con trong 60.30.010.100.200), hoặc post theo load nếu dùng transportation management.

**Nhận sai thì sửa thế nào.** Product receipt đã post thì không xóa được. Dùng **Correct** hoặc **Cancel** trên product receipt journal (60.30.010.100.300). Thao tác này sinh bút toán đảo, nên vẫn còn dấu vết.

## Trạng thái chứng từ

| Chứng từ | Trường | Trước | Sau register | Sau product receipt |
|---|---|---|---|---|
| Dòng PO | Status | Open order | Open order | **Received** |
| PO | Document status | Purchase order | Purchase order | **Product receipt** |
| Giao dịch kho | Receipt status | Ordered | **Registered** | **Received** |
| Put-away work | Work status | | Open | Closed |
| Lô VD-2611 | Inventory status | | KD | KD |

Phân biệt **registered** và **received**. Registered nghĩa là hàng đã nằm trong kho và có lô, dùng được, nhưng chưa ghi sổ. Received nghĩa là đã post product receipt, có bút toán, và PO đã ghi nhận số đã nhận. Hàng chỉ mới registered mà để qua cuối tháng thì tồn kho thực tế có, nhưng sổ cái không có.

## Kiểm tra

- Inventory management > Inquiries and reports > **On-hand list**, lọc NM1, bật hiển thị Batch number và Inventory status: 13 mã, đúng lô, status `KD`.
- Batch VD-2611 (Inventory management > Inquiries and reports > Batches): hạn 30/11/2027.
- PO-26-1102 > **Receive** > **Journals** > *Product receipt*: có PRC-26-2201. Mở **Voucher**: Nợ 1522 / Có 331 chưa HĐ, 180.000.000.

## Điểm dễ sai

- **Nhập số lô nội bộ tự bịa thay vì số lô NCC.** Khi NCC thu hồi, họ báo theo số lô của họ. Nếu không lưu số đó thì không truy được. Dùng chính số lô NCC làm batch number, hoặc lưu nó vào thuộc tính *vendor batch* của lô.
- **Register xong nhưng quên post product receipt.** Hàng vẫn dùng được nên không ai để ý, nhưng hóa đơn NCC sẽ không khớp được ba chiều ở bước 7. Bước 8 phải rà riêng các dòng *Registered* chưa *Received*.
- **Không nhập hạn dùng.** Lô không có hạn thì FEFO không xếp được thứ tự, và hàng hết hạn không bị chặn.
