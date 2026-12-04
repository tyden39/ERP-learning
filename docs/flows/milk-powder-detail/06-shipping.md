# Bước 6 chi tiết: giao hàng (60 Inventory to deliver)

[← Mục lục](README.md) · Tổng quan: [bước 6 ở luồng chính](../milk-powder-order-to-delivery.md#6-giao-hàng-60-inventory-to-deliver) · Trước: [bước 5](05-production.md) · Tiếp: [bước 7](07-cash-and-trace.md)

## Swimlane

```mermaid
sequenceDiagram
  participant BH as Bán hàng
  participant D365 as D365
  participant DP as Điều phối vận tải
  participant KHO as Kho (thiết bị cầm tay)
  participant QC as QC
  participant KHG as Khách NPP-HCM
  BH->>D365: Release SO-26-0412 ra kho (24/11)
  D365->>D365: Giữ lô 261117A theo FEFO, kiểm hạn còn lại ≥ 18 tháng
  D365-->>DP: Shipment SH-26-0145, load LD-26-0145
  DP->>D365: Chọn xe, nhà xe, tuyến
  D365-->>KHO: Wave WAV-26-0088 → pick work
  KHO->>D365: Soạn: quét LP, quét lô 261117A, đưa về PACK
  KHO->>QC: Yêu cầu COA cho lô 261117A
  QC-->>KHO: COA từ kết quả QO-26-0301
  KHO->>D365: Đóng gói, xếp xe (25/11)
  KHO->>D365: Confirm shipment → packing slip PS-26-0412
  DP->>KHG: Giao hàng + COA + phiếu xuất
  KHG-->>DP: Ký nhận (26/11)
  DP->>D365: Ghi proof of delivery
  D365-->>BH: SO chuyển Delivered, sẵn sàng xuất hóa đơn
```

## Ví dụ xuyên suốt

| | Trước (24/11 sáng) | Sau (26/11) |
|---|---|---|
| SO-26-0412 | Open order, chưa release | **Delivered**, document status **Packing slip** |
| Lô 261117A ở FG-B01 | 10.000 lon `KD` | 0 |
| Chứng từ kho | | Shipment SH-26-0145, load LD-26-0145, wave WAV-26-0088, packing slip PS-26-0412, bill of lading, COA |
| Bút toán (đ) | | Packing slip ghi giá vốn tạm Nợ 632 / Có 155: 1.800.000.000. Đảo lại khi có hóa đơn ở [bước 7](07-cash-and-trace.md) |

**Kiểm tra hạn còn lại:** lô 261117A hết hạn 16/11/2028, giao ngày 25/11/2026, vậy còn gần 24 tháng. Khách yêu cầu ≥ 18 tháng, nên đạt.

**Đóng gói:** 10.000 lon = 833 thùng đủ 12 lon + 1 thùng 4 lon = 834 thùng, đúng số thùng đã mua. Xếp thành 14 pallet, 60 thùng mỗi pallet (pallet cuối 54 thùng). Mỗi pallet là một license plate.

## Thao tác D365

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | BH | SO-26-0412 > **Warehouse** tab > **Release to warehouse** (65.20.025.250.400, 60.40.020.100) | Release nhiều đơn một lúc: Warehouse management > Release to warehouse > Automatic release of sales orders | Hệ thống **giữ hàng** (60.40.015.300): chọn lô `KD` có hạn sớm nhất (FEFO) và còn đủ số ngày khách yêu cầu. Sinh shipment và load |
| 2 | DP | Transportation management > Planning > **Load planning workbench** (60.60.010.100) | Gán nhà xe và loại xe 15 tấn cho LD-26-0145. Một điểm giao nên không cần chia tuyến. Nhiều điểm giao thì dùng Routing workbench (60.60.030.100) | Load sẵn sàng tạo wave |
| 3 | KHO | Warehouse management > Outbound waves > Shipment waves > **All waves** (60.40.025.200) | Với wave template `WT-SO` tự xử lý, wave sinh ngay khi release. Nếu không tự xử lý thì chọn wave > **Process**, rồi **Release** | Wave WAV-26-0088. Có 14 pick work, mỗi pallet một work |
| 4 | KHO | Thiết bị cầm tay > menu **Soạn đơn** (60.40.030.800) | Thiết bị dẫn đường: tới FG-B01 → quét LP → **quét lô** (phải là 261117A, quét lô khác thì bị từ chối) → xác nhận số lượng → đưa tới PACK | Pick work *Closed* |
| 5 | KHO | Warehouse management > Packing > **Pack** (60.40.040.100) | Quét LP tại bàn đóng gói, đóng container, in nhãn pallet (60.40.050.200) | Container closed |
| 6 | QC / KHO | Cùng màn hình Pack: chức năng **Certificate of analysis** (60.40.040.300) | Vì NPP-HCM thuộc nhóm khách cần COA, COA được in từ kết quả QO-26-0301 cho lô 261117A | Một COA đi kèm lô hàng |
| 7 | KHO | Warehouse management > Outbound > Loads > **All loads** > LD-26-0145 (60.40.060.100) | Thiết bị cầm tay > menu **Xếp xe**: quét từng pallet lên xe. In **bill of lading** (60.40.060.200) | Load status *Loaded* |
| 8 | KHO | Warehouse management > Outbound shipments > **All shipments** > SH-26-0145 > **Confirm** (60.40.090.100) | Xác nhận xuất ngày 25/11. Nếu bật post packing slip khi confirm thì packing slip tự post. Nếu không, post từ SO > Pick and pack > **Post packing slip** (60.40.050.100) | Packing slip **PS-26-0412**. Tồn lô 261117A về 0 |
| 9 | DP | All loads > LD-26-0145 > ghi nhận đã giao (60.40.090.200) | Ngày 26/11, đính kèm biên bản giao nhận khách ký | Có bằng chứng giao hàng (POD) |

## Trạng thái chứng từ

| Chứng từ | 24/11 | 25/11 | 26/11 |
|---|---|---|---|
| SO-26-0412: Status / Document status | Open order / Confirmation, release status *Released* | **Delivered** / **Packing slip** | |
| Shipment SH-26-0145 | Waved → In process | Loaded → **Shipped** | |
| Load LD-26-0145 | Waved → In process | Loaded → **Shipped** | Có POD |
| Wave WAV-26-0088 | Released → **Picked** | Loaded → **Shipped** | |
| Pick work (14) | Open → **Closed** | | |
| Lô 261117A | Reserved physical 10.000 lon | Đã xuất | |

## Kiểm tra

- SO-26-0412 > **Pick and pack** > **Packing slip journal**: có PS-26-0412, 10.000 lon, lô 261117A.
- Item tracing xuôi từ VD-2611: giờ đi tới **SO-26-0412 / NPP-HCM**, tức ra khỏi nhà máy. Đây là phạm vi mà nhánh thu hồi phải liên hệ khách.
- On-hand list: SP-800 bằng 0.
- PS-26-0412 > **Voucher**: Nợ 632 / Có 155, 1.800.000.000 (giá vốn tạm).

## Điểm dễ sai

- **Reservation hierarchy đặt lô dưới vị trí** (batch below location) mà không có quy tắc FEFO. Kho soạn lô gần nhất thay vì lô hết hạn sớm nhất. Kiểm tra cấu hình pick criteria và location directive dùng FEFO ở [bước 0](00-setup.md#11-quy-trình-kho).
- **Cho soạn lô `CL`.** Location directive và query của wave phải lọc status `KD`. Với kho WMS, inventory status bị chặn thì không reserve được, nên lỗi này thường do status `CL` được tạo mà không bật *Inventory blocking*.
- **Confirm shipment trước khi xe thật sự rời kho.** Tồn kho và giá vốn đã ghi giảm, nhưng hàng vẫn ở cửa kho. Nếu xe hủy chuyến thì phải đảo packing slip.
