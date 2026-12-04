# Bước 2 chi tiết: lập kế hoạch (50 Forecast to plan)

[← Mục lục](README.md) · Tổng quan: [bước 2 ở luồng chính](../milk-powder-order-to-delivery.md#2-lập-kế-hoạch-50-forecast-to-plan) · Trước: [bước 1](01-sales-order.md) · Tiếp: [bước 3](03-purchasing.md)

## Swimlane

```mermaid
sequenceDiagram
  participant D365 as D365 (batch job đêm)
  participant KH as Kế hoạch
  participant MH as Mua hàng
  participant SX as Xưởng
  D365->>D365: 22:00 02/11 chạy master planning plan MP
  D365-->>KH: 2 planned batch order + 13 planned purchase order
  KH->>KH: Rà ngày, số lượng, action message, futures
  KH->>D365: Firm 2 planned batch order
  D365-->>SX: B-26-0501 (NLHH), B-26-0502 (SP-800), status Created
  D365-->>MH: 13 planned purchase order chờ firm (bước 3)
```

## MRP tính như thế nào trong ví dụ

MRP bắt đầu từ nhu cầu, tính lùi theo lead time và margin đã đặt ở [bước 0](00-setup.md#9-kế-hoạch), rồi bung công thức từng cấp:

| Cấp | Nhu cầu | Ngày cần (requirement) | Trừ margin, lead time | Planned order |
|---|---|---|---|---|
| 0 | SO-26-0412: 10.000 lon SP-800, ship 25/11 | 24/11 (issue margin 1 ngày) | Receipt margin 7 ngày → xong 17/11. Lead time 1 ngày → bắt đầu 16/11 | **Planned batch** SP-800 10.000 lon, 16/11 → 17/11 |
| 1 | Bung công thức SP-800 × 10: NLHH-01 320 kg | 16/11 (ngày bắt đầu lệnh cha) | Receipt margin 3 ngày → xong 13/11. Lead time 0 → bắt đầu 13/11 | **Planned batch** NLHH-01 320 kg, 13/11 |
| 1 | SMP 4.000, BEO 2.000, LAC 1.680 kg | 16/11 | Receipt margin 3 → giao 13/11. Lead time 7 → đặt 06/11 | 3 **planned purchase** cho V-NLC |
| 1 | LON, NAP, MUONG, NHAN 10.000; THUNG 834 | 16/11 | Receipt margin 3 → giao 13/11. Lead time 9 → đặt 04/11 | 5 **planned purchase** cho V-BAOBI |
| 2 | Bung công thức NLHH-01 × 3,2: VIT-D3 1,6 · VIT-MIX 30,4 · KHOANG 128 · DHA 32 · MALTO 128 kg | 13/11 | Receipt margin 3 → giao 10/11. Lead time 7 → đặt 03/11 | 5 **planned purchase** cho V-VICHAT |

Tồn kho khả dụng của mọi mã đều bằng 0, nên lượng cần mua đúng bằng lượng bung ra. Nếu có tồn, MRP trừ tồn trước. Tồn ở status `CL` hoặc `CHAN`, và lô sẽ hết hạn trước ngày cần, đều **không** được tính.

Vi chất có ngày đặt hàng là 03/11, tức ngày mai. Nếu ngày tính ra rơi vào quá khứ, MRP sẽ báo **futures date** (xem bảng kiểm tra bên dưới).

## Thao tác D365

| # | Vai trò | Menu path | Làm gì, trường chính | Kết quả |
|---|---|---|---|---|
| 1 | (batch job) | Master planning > Master planning > Run > **Master planning** | Plan = `MP`. Bật *Track processing time* khi cần đo thời gian chạy. Chạy theo lịch 22:00 hằng ngày | 15 planned order |
| 2 | KH | Master planning > Planned orders > **Planned orders** (50.35.250.100) | Lọc *Reference* = Planned batch orders. Kiểm tra số lượng, ngày bắt đầu và ngày kết thúc, công thức đang dùng | 2 planned batch order, status *Unprocessed* |
| 3 | KH | Cùng màn hình, tab **Pegging** của từng planned order | Xem planned order phục vụ cho nhu cầu nào: SP-800 → SO-26-0412; NLHH-01 → planned batch SP-800 | Biết chắc đây là cung cho đơn MTO |
| 4 | KH | Dòng SO-26-0412 > **Product and supply** > **Explosion** | Xem cây cung ứng đầy đủ từ đơn bán xuống NVL, kèm ngày từng cấp | Cái nhìn ngược lại so với bước 3 |
| 5 | KH | Master planning > Master planning > **Action messages** · Planned orders > cột **Futures date** | Không có action message (đây là lần chạy đầu). Không có futures, vì mọi ngày đặt hàng đều ≥ 03/11 | Nếu có futures: ngày giao cho khách không giữ được, phải báo bán hàng |
| 6 | KH | Planned orders, chọn 2 planned batch order > **Firm** (70.20.020.600) | Thứ tự firm: NLHH-01 trước rồi SP-800. Trạng thái lệnh tạo ra theo Master planning parameters (ví dụ để *Created*) | **B-26-0501** NLHH-01 320 kg, **B-26-0502** SP-800 10.000 lon. Planned order bị xóa khỏi plan |
| 7 | KH | Planned orders, chọn 13 planned purchase order > **Change status** → *Approved* | Không firm. Mua hàng sẽ firm ở [bước 3](03-purchasing.md), vì người mua cần chọn cách gom PO và kiểm tra hợp đồng | Status *Approved*, chờ mua hàng |

**Ai firm planned purchase order?** Nhiều công ty để kế hoạch firm luôn cả planned purchase order. Ví dụ này tách vai trò: kế hoạch chỉ đánh dấu *Approved*, còn mua hàng firm, vì đó là lúc cam kết tiền với NCC.

## Trạng thái chứng từ

| Chứng từ | Trước | Sau |
|---|---|---|
| Planned batch order (2) | | Unprocessed → firm xong thì không còn trong plan |
| Planned purchase order (13) | | Unprocessed → **Approved** |
| B-26-0501, B-26-0502 | | Batch order, status **Created** |

Status của batch order đi theo chuỗi *Created → Estimated → Scheduled → Released → Started → Reported as finished → Ended*. Bước 5 đi hết chuỗi này. Không được bỏ qua bước, nhưng một thao tác có thể chạy gộp các bước trước đó. Ví dụ, Release một lệnh đang *Created* sẽ tự Estimate và Schedule.

## Kiểm tra

- Production control > Production orders > **All production orders**, lọc theo SO-26-0412 hoặc theo item: có B-26-0501 và B-26-0502.
- B-26-0502 > **Formula lines**: dòng NLHH-01 cần 320 kg, ngày cần 16/11.
- Chạy lại master planning: B-26-0501 và B-26-0502 giờ là **cung đã firm**. MRP không sinh thêm planned batch order cho SO-26-0412 nữa.

## Điểm dễ sai

- **Firm lệnh SP-800 mà quên lệnh NLHH.** Lệnh sản phẩm sẽ không có NLHH để soạn, vì planned batch NLHH chỉ là kế hoạch. Luôn firm từ cấp thấp lên.
- **Dùng line type Pegged supply cho NLHH.** Khi đó mỗi lệnh SP-800 tự sinh lệnh NLHH con, tồn NLHH không dùng chung được. Ví dụ này dùng Item, như đã chốt ở [luồng chính](../milk-powder-order-to-delivery.md#cách-khai-báo-nlhh-trong-công-thức-sản-phẩm).
- **Không đặt receipt margin cho SP-800.** Thiếu margin thì MRP coi lô là khả dụng ngay khi RAF, quên mất 4 ngày chờ QC. Kết quả là ngày giao hứa với khách bị sớm hơn thực tế.
