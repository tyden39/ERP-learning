# Luồng sữa bột: các nhánh ngoại lệ

Phần tiếp theo của [luồng chính](milk-powder-order-to-delivery.md). Luồng chính chỉ đi theo đường suôn sẻ: hàng về đủ, QC đạt, khách nhận hàng. Tài liệu này nói về 4 trường hợp lệch khỏi đường đó, theo thứ tự xảy ra trong luồng:

1. [Nhận thiếu, giao trễ, hàng hỏng ở cửa kho](#1-nhận-thiếu-giao-trễ-hàng-hỏng-ở-cửa-kho) (bước 3–4)
2. [QC BTP không đạt](#2-qc-btp-không-đạt) (bước 5)
3. [Khách trả hàng hoặc khiếu nại](#3-khách-trả-hàng-hoặc-khiếu-nại) (sau bước 6)
4. [Thu hồi do NCC báo lô vi chất có vấn đề](#4-thu-hồi-do-ncc-báo-lô-vi-chất-có-vấn-đề) (bất kỳ lúc nào)

Giả định giữ nguyên như luồng chính. NVL **không QC đầu vào**. BTP và thành phẩm là cùng một mã hàng và cùng số lô, chỉ khác inventory status. NLHH (premix) là nguyên liệu, không QC. Mọi mã `xx.xx.xxx` đều có trong `d365-bpc/catalog.jsonl`.

## Công cụ dùng chung: chặn tồn kho

Ba nhánh sau cùng dùng một cơ chế là đưa lô về trạng thái không dùng được. D365 có 4 cách làm việc này. Ví dụ sữa bột dùng **inventory status**, vì luồng chính đã dùng nó để phân biệt BTP với thành phẩm.

| Cách | Mã | Khi nào dùng |
|---|---|---|
| **Inventory status** (ví dụ `Cách ly`, `Chặn`) | 60.50.060.300, 70.60.010.300 | Mặc định. MRP và phân bổ đơn bán đều bỏ qua lô ở status bị chặn |
| Inventory blocking | 60.50.060.200, 70.60.010.200 | Chặn tạm một lượng cụ thể mà không đổi status |
| Batch disposition code | 60.50.060.100, 70.60.010.100 | Chặn theo cả lô, ghi kèm lý do trên lô |
| Quarantine order | 60.50.060.500, 70.60.010.400 | Khi phải chuyển hàng sang kho cách ly riêng |

Trong ví dụ này có ba status: `Khả dụng`, `Cách ly` (BTP chờ QC, hàng trả về chờ QA kết luận) và `Chặn` (đã có kết luận không dùng, chờ hủy hoặc trả NCC).

## 1. Nhận thiếu, giao trễ, hàng hỏng ở cửa kho

Vì NVL không có QC đầu vào, **cửa kho là chốt kiểm duy nhất**. Thủ kho đếm số lượng và nhìn bao bì: bao rách, ướt, không có nhãn lô hoặc hạn dùng. Thủ kho không kiểm chất lượng bên trong bao.

```mermaid
flowchart LR
  PO["75.40.030 PO bột sữa gầy<br/>20.000 kg"]
  DOCK{"Kiểm ở cửa kho<br/>đếm + nhìn bao bì"}
  OK["60.30.010.100 Nhận<br/>khả dụng ngay"]
  SHORT["Nhận 15.000 kg<br/>PO còn mở 5.000 kg"]
  DMG["Bao rách / ướt / thiếu nhãn lô"]
  WAIT["75.40.050 Theo dõi phần còn lại"]
  CANCEL["75.40.050.200 Hủy phần còn lại"]
  MRP["50.35.700 MRP nhận tín hiệu thay đổi"]
  MOVE["70.20.010.200 Dời ngày lệnh mẻ"]
  REFUSE["Từ chối, không nhận"]
  RTV["75.40.070.300 PO return<br/>60.40.080.200 xuất trả NCC"]
  CR["75.50.080.100 Ghi có từ NCC"]
  PO --> DOCK
  DOCK -- "đủ, nguyên vẹn" --> OK
  DOCK -- "thiếu" --> SHORT
  DOCK -- "hỏng" --> DMG
  SHORT --> WAIT --> MRP
  SHORT --> CANCEL --> MRP
  MRP --> MOVE
  DMG -- "phát hiện trước khi nhận" --> REFUSE
  DMG -- "phát hiện sau khi đã nhận" --> RTV --> CR
```

| Việc | Mã | Ghi chú sữa bột |
|---|---|---|
| Nhận một phần theo PO | 60.30.010.100 Receive a purchase order in a warehouse | Chỉ nhận số thực tế. Dòng PO vẫn mở cho phần còn thiếu |
| NCC hẹn giao bù, đổi ngày hoặc số lượng | 75.40.050.600 Create change orders for open purchases | Bột sữa gầy nhập khẩu có thể trễ vài tuần |
| NCC không giao bù | 75.40.050.200 Cancel the remaining quantity on a purchase order | Đóng dòng PO, MRP sẽ sinh planned PO mới nếu vẫn thiếu |
| MRP tính lại | 50.35.700.200 Change dates on existing orders, 50.35.700.300 Change quantities on existing orders | Lần chạy MRP sau thấy lượng cung giảm hoặc đến trễ |
| Dời lệnh mẻ phụ thuộc | 70.20.010.200 Change dates on existing production or batch orders | Với MTO, ngày giao cho khách cũng phải dời. Báo khách sớm |
| Trả hàng hỏng đã nhận | 75.40.070.300 Create a purchase order return, 60.40.080.200 Use a product receipt on the purchase order to return goods to the vendor | Trước khi trả, chuyển lô sang status `Chặn` để không ai soạn nhầm |
| Nhận ghi có của NCC | 75.50.080.100 Manage supplier credits | Đối chiếu 3 chiều theo số nhận thực tế, không theo số trên PO |
| Ghi nhận cho đánh giá NCC | 75.30.040.700 Analyze supplier quality outcomes | Đầu vào để chọn NCC cho hợp đồng khung sau |

**Từ chối hay nhận rồi trả?** Từ chối ngay ở cửa kho thì không có giao dịch kho và không có bút toán. Nếu đã nhận rồi mới phát hiện, ví dụ bao ướt nằm giữa pallet, thì phải ghi PO return và chờ NCC ghi có.

| Thời điểm | Bút toán |
|---|---|
| Từ chối trước khi nhận | Không có |
| Xuất trả hàng đã nhận | Nợ Hàng mua chưa có hóa đơn / Có Kho NVL (đảo phiếu nhận) |
| NCC ghi có (nếu đã có hóa đơn) | Nợ Phải trả NCC / Có Hàng mua chưa có hóa đơn |

## 2. QC BTP không đạt

Đây là nhánh "✗ Không đạt" ở bước 5 của luồng chính. Lô BTP đã báo hoàn thành và đang nằm trong kho ở status `Cách ly`. Lô không đạt thì **không bao giờ chuyển sang `Khả dụng`**. Thay vào đó phải quyết định xử lý lô.

```mermaid
flowchart LR
  QC{"70.60.020 QC BTP<br/>không đạt"}
  NC["70.60.070.100 Ghi non-conformance"]
  RE{"Kiểm lại mẫu?"}
  OK2["Đạt khi kiểm lại<br/>→ thành phẩm"]
  WHY{"Lỗi loại gì?"}
  RW["70.60.060.100 Lệnh mẻ tái chế<br/>đổi nhãn, in lại số lô"]
  SC["60.50.090.200 / 70.60.065.500<br/>Hủy theo quality order"]
  CAPA["70.60.080.120 CAPA"]
  MRP["MRP: lô bị chặn không còn là cung<br/>→ planned batch order bù"]
  QC --> NC --> RE
  RE -- "đạt" --> OK2
  RE -- "vẫn không đạt" --> WHY
  WHY -- "lỗi bao bì, nhãn, in số lô" --> RW
  WHY -- "vi sinh, chỉ tiêu dinh dưỡng" --> SC
  RW --> QC
  SC --> CAPA
  SC --> MRP
```

**Lỗi nào thì tái chế được?** Với sữa bột trẻ em, lỗi nằm **trong bột** thì không tái chế: vi sinh vượt ngưỡng, độ ẩm, đạm hoặc vi chất lệch chuẩn. Lon đã ghép mí không thể mở ra trộn lại để bán cho trẻ em. Chỉ những lỗi **ở bên ngoài lon** mới làm lại được: nhãn sai, in sai số lô hoặc hạn dùng, móp lon, thiếu muỗng.

| Việc | Mã | Ghi chú sữa bột |
|---|---|---|
| Ghi nhận lỗi | 70.60.070.100 Report production quality non-conformance | Gắn với lệnh mẻ và số lô BTP |
| Giữ lô ở trạng thái cách ly | 70.60.010.300 Use an inventory status to record the production outcome | Đã làm từ lúc RAF. Đổi sang `Chặn` khi đã kết luận hủy |
| Kiểm lại mẫu | 70.60.020.200 Perform a routine production quality inspection | Chỉ được kiểm lại **một lần**. Kiểm lại vẫn không đạt thì phải xử lý lô, không kiểm tiếp |
| Tái chế lỗi ngoài lon | 70.60.060.100 Use a rework batch order to rework production | Lệnh tái chế tiêu hao lô BTP lỗi + nhãn mới, ra lô BTP mới. Lô mới phải QC lại từ đầu |
| Hủy lỗi trong bột | 70.60.065.500 Use a Quality order to scrap production, 60.50.090.200 Scrap inventory that failed a quality test from a quality order | Hủy cả lô, có biên bản |
| Ghi chi phí chất lượng | 70.60.030.100 Record the cost of quality manually on a non conformance | Để báo cáo tổng thiệt hại do lỗi |
| Tìm nguyên nhân, khắc phục | 70.60.080.120 Use CAPA management to record details about CAPA cases | Truy xuất ngược (70.70.030.100) xem lô NVL và lô NLHH nào đã dùng. Hồ sơ mẻ (70.70.020.300) xem thông số máy |
| Bù hàng cho đơn | 70.20.020.600 Firm planned batch order | MRP không còn tính lô bị chặn là cung, nên tự sinh planned batch order bù. Với MTO, phải báo khách giao trễ |

**Nếu phát hiện lỗi ngay trên chuyền, trước khi báo hoàn thành:** có thể ghi số lon lỗi là phế phẩm ngay trên RAF journal (70.60.065.600 Use a Report as Finished Journal to scrap production). Khi đó lon lỗi không vào kho, và chi phí của chúng nằm trong giá thành lệnh, nên sẽ hiện ra ở variance khi kết thúc lệnh.

**Hủy sau khi đã RAF thì không sửa giá thành lệnh.** Lô đã nhập kho với giá của lệnh. Hủy là một giao dịch kho riêng, ghi vào chi phí hủy hàng. Vì vậy báo cáo variance của lệnh có thể trông bình thường dù cả lô bị hủy. Phải xem thêm báo cáo chi phí chất lượng.

| Thời điểm | Bút toán |
|---|---|
| Hủy lô BTP | Nợ Chi phí hủy hàng / Có Kho thành phẩm |
| Lệnh tái chế tiêu hao lô lỗi + nhãn mới | Nợ WIP / Có Kho thành phẩm, Có Kho bao bì |
| Lệnh tái chế báo hoàn thành | Nợ Kho thành phẩm / Có WIP |

## 3. Khách trả hàng hoặc khiếu nại

Khách (thường là nhà phân phối) trả lại lon vì giao nhầm, giao dư, đặt dư, hàng sắp hết hạn, lon móp hoặc hở mí, hoặc người tiêu dùng khiếu nại chất lượng. Hàng trả về **không mặc định cách ly**. Status lúc nhận phụ thuộc vào lý do trả. Ai được quyết định status đó là một phần của quy trình, nên phải chốt trước.

### Ai quyết định

| Vai trò | Làm gì | Trong D365 |
|---|---|---|
| **CSKH / admin bán hàng** | Nhận yêu cầu của khách, lập đơn trả hàng, chọn **mã lý do** | Return reason code trên đơn trả hàng |
| **QA (đảm bảo chất lượng)** | Ban hành bảng quy tắc "lý do → status khi nhận" bên dưới. Kết luận bán lại hay hủy với mọi lô bị cách ly | Duyệt quality order, đổi status từ `Cách ly` sang `Khả dụng` hoặc `Chặn` |
| **Thủ kho** | Nhận hàng, đối chiếu số lô, đặt status theo bảng quy tắc. Nếu lon thực tế không khớp lý do (ví dụ lý do "giao dư" nhưng lon móp) thì nhận vào `Cách ly` và báo QA | Chọn inventory status và disposition code khi đăng ký hàng về |

Thủ kho chỉ làm theo bảng, không tự phán đoán chất lượng. QA là người duy nhất được đưa hàng trả về từ `Cách ly` sang `Khả dụng`. Nguyên tắc: **người lập đơn trả hàng không phải là người quyết định bán lại**.

### Bảng quy tắc: lý do → status khi nhận

| Lý do trả | Ví dụ | Status khi nhận | Xử lý tiếp |
|---|---|---|---|
| Lỗi giao hàng, hàng chưa nằm ở kho khách | Giao nhầm mã hoặc lô, giao dư, khách từ chối nhận ngay khi xe tới | `Khả dụng` | Cất lại kho, bán tiếp. Lô vẫn được FEFO bình thường |
| Lý do thương mại, hàng đã nằm ở kho khách | Đặt dư, hạn còn ngắn hơn mức khách nhận, ngừng phân phối | `Cách ly` | QA xem hồ sơ bảo quản của khách và hạn còn lại, rồi quyết định bán lại hay hủy |
| Hư hỏng bao bì | Lon móp, hở mí, rách nhãn | `Chặn` | Hủy. Nếu nhiều lon cùng lô bị lỗi giống nhau thì QA mở non-conformance |
| Khiếu nại chất lượng | Vón cục, mùi lạ, trẻ dùng bị phản ứng | `Cách ly` | QA kiểm mẫu lưu và mẫu trả về, truy xuất ngược. Có thể dẫn tới [nhánh 4](#4-thu-hồi-do-ncc-báo-lô-vi-chất-có-vấn-đề) |

```mermaid
flowchart LR
  CASE["Yêu cầu trả / khiếu nại<br/>20.30.040.100 (nếu dùng Customer Service)"]
  RMA["CSKH: 65.20.400.175 / 65.20.400.200<br/>Lập đơn trả hàng, mã lý do, số lô"]
  RCV{"Thủ kho: 60.30.010.300<br/>Nhận hàng, đặt status theo bảng"}
  AV["Khả dụng<br/>bán tiếp"]
  Q["Cách ly"]
  BL["Chặn"]
  INSP{"QA: 65.20.400.400<br/>Kiểm hàng trả"}
  SCRAP["60.20.070.200 Hủy"]
  CN["65.20.400.675 Credit note"]
  REP["65.20.400.300 Đơn bán thay thế"]
  TRACE["70.70.030.100 Truy xuất ngược<br/>→ CAPA"]
  CASE --> RMA --> RCV
  RCV -- "lỗi giao hàng" --> AV
  RCV -- "thương mại, đã ở kho khách<br/>khiếu nại chất lượng" --> Q
  RCV -- "hư bao bì" --> BL --> SCRAP
  Q --> INSP
  INSP -- "đạt" --> AV
  INSP -- "không đạt" --> SCRAP
  INSP -- "lỗi chất lượng" --> TRACE
  RCV --> CN
  RCV --> REP
```

| Việc | Mã | Ghi chú sữa bột |
|---|---|---|
| Thiết lập luồng nhận hàng trả | 60.10.010.600 Define return order receiving flow | Mã lý do, disposition code, các status `Khả dụng` / `Cách ly` / `Chặn` theo bảng quy tắc trên |
| Ghi nhận khiếu nại | 20.30.040.100 Create a case manually for a customer complaint | Scenario này thuộc D365 Customer Service. Nếu không dùng app đó thì ghi khiếu nại ngay trên đơn trả hàng |
| Lập đơn trả hàng (RMA) | 65.20.400.175 Process item arrivals for product returns, 65.20.400.200 Create a warehouse return for items received at the warehouse | CSKH chọn mã lý do. Ghi đúng số lô khách trả, đối chiếu với lô đã giao trên packing slip |
| Nhận hàng trả vào kho | 60.30.010.300 Receive returned goods in a warehouse | Thủ kho đặt status theo bảng quy tắc. Hàng `Cách ly` và `Chặn` để ở vị trí riêng |
| Kiểm hàng trả bị cách ly | 65.20.400.400 Use quality order to inspect returned products, 65.20.400.425 Use quarantine to inspect returned products | QA kết luận. Chỉ bán lại khi lon nguyên vẹn, có hồ sơ bảo quản, và hạn còn đủ dài theo yêu cầu khách |
| Hủy hàng trả | 60.20.070.200 Scrap inventory that failed a quality test from a quality order | |
| Ghi có cho khách | 65.20.400.675 Create credit notes | Trên đơn trả hàng, disposition code quyết định ghi có, đổi hàng hay hủy |
| Gửi hàng thay thế | 65.20.400.300 Create a new sales order to replace products | Đơn mới đi lại luồng chính từ bước 6: phân bổ FEFO, soạn, giao |
| Nếu là lỗi chất lượng | 70.70.030.100 Perform a backward trace, 70.60.080.120 CAPA | Từ số lô khách trả, tìm lệnh mẻ, lô NLHH, lô NVL. Nếu lỗi có thể lan sang lô khác thì chuyển sang [nhánh 4](#4-thu-hồi-do-ncc-báo-lô-vi-chất-có-vấn-đề) |

| Thời điểm | Bút toán |
|---|---|
| Nhận hàng trả | Nợ Kho thành phẩm / Có Giá vốn (theo giá vốn lúc bán) |
| Credit note | Nợ Hàng bán bị trả lại (giảm doanh thu) / Có Phải thu |
| Hủy hàng trả | Nợ Chi phí hủy hàng / Có Kho thành phẩm |

## 4. Thu hồi do NCC báo lô vi chất có vấn đề

Đây là nhánh nặng nhất. Nó cho thấy **cái giá của giả định "NVL không QC đầu vào"**: nhà máy không tự phát hiện được lô vitamin lỗi, nên chỉ biết khi NCC báo. Lúc đó lô vitamin có thể đã đi qua NLHH, vào lon, và tới tay khách.

Ví dụ: NCC báo lô vitamin D `VD-2611` bị nhiễm. Một lô vitamin chạy qua 2 lệnh NLHH, mỗi lô NLHH chạy qua nhiều lệnh sản phẩm.

```mermaid
flowchart LR
  N["65.20.400.475<br/>NCC báo thu hồi lô VD-2611"]
  T["70.70.030.200 Truy xuất xuôi<br/>65.20.400.525 truy xuất nâng cao"]
  subgraph HIT["Phạm vi bị ảnh hưởng"]
    R1["Vitamin VD-2611 còn trong kho"]
    R2["Bao NLHH trong NLHH-STORE<br/>và bao lẻ ở xưởng"]
    R3["Lon BTP / thành phẩm trong kho"]
    R4["Lon đã giao cho khách"]
  end
  B["60.50.060.300 Chuyển tất cả sang status Chặn<br/>bỏ phân bổ khỏi đơn bán đang mở"]
  NOTI["65.20.400.550 / 65.20.400.600<br/>Báo khách"]
  RET["Nhánh 3: khách trả hàng"]
  SC["60.20.070.300 Hủy"]
  RTV["75.40.070.300 Trả vitamin cho NCC<br/>75.50.080.100 đòi bồi hoàn"]
  EV["75.30.040.300 Đánh giá NCC"]
  N --> T --> HIT
  R1 --> B
  R2 --> B
  R3 --> B
  R4 --> NOTI --> RET --> SC
  B --> SC
  B --> RTV --> EV
```

| Việc | Mã | Ghi chú sữa bột |
|---|---|---|
| Nhận thông báo thu hồi từ NCC | 65.20.400.475 Receive notice from a supplier about product recall | NCC báo số lô của họ. Lô này đã được ghi lúc nhận hàng ở bước 4 |
| Truy xuất xuôi | 70.70.030.200 Perform a forward trace, 65.20.400.525 Perform an advanced product trace | Từ lô vitamin → các lô NLHH → các lô lon → các đơn bán và khách. Đây là lý do NLHH phải có lô riêng và tiêu hao phải ghi đúng lô bao |
| Chặn mọi tồn kho bị ảnh hưởng | 60.50.060.300 Use inventory statuses to handle quarantined inventory | Gồm cả 3 loại: vitamin còn lại, bao NLHH (cả bao lẻ ở xưởng), lon trong kho. Lô bị chặn tự rơi khỏi MRP và phân bổ |
| Gỡ phân bổ của đơn đang mở | 60.40.015.300 Use Reservations | Đơn đã giữ lô bị chặn phải phân bổ lại sang lô khác. Với MTO có thể phải sản xuất lại |
| Lập danh sách khách và báo | 65.20.400.550 Export a list of customers in a product call and send to third party for notification, 65.20.400.600 Use Outlook to send notice to customers about product recalls | Danh sách lấy từ kết quả truy xuất, theo số lô trên packing slip |
| Thu hồi hàng từ khách | Như [nhánh 3](#3-khách-trả-hàng-hoặc-khiếu-nại) | Đơn trả hàng theo từng khách, credit note, không kiểm để bán lại: hủy hết |
| Hủy | 60.20.070.300 Scrap inventory | Lon, bao NLHH và vitamin còn lại nếu NCC không nhận lại |
| Trả NCC và đòi bồi hoàn | 75.40.070.300 Create a purchase order return, 75.50.080.100 Manage supplier credits | Bồi hoàn thường gồm cả chi phí thu hồi, không chỉ giá lô vitamin. Phần này theo hợp đồng |
| Đánh giá NCC | 75.30.040.300 Evaluate and review supplier recalls, 75.30.040.720 Review vendor CAPA cases | |
| Xem lại giả định không QC đầu vào | 60.30.060.200 Use an inventory status to quarantine inventory (lúc nhận hàng) | Nếu NCC hay có sự cố, có thể chuyển riêng vi chất sang "nhận vào `Cách ly`, chờ COA của NCC mới mở". Bột sữa gầy và bao bì vẫn giữ như cũ |

**Vì sao NLHH làm phạm vi thu hồi lớn hơn.** Một bao NLHH chỉ chiếm dưới 5% mỗi mẻ, nhưng một lô NLHH chạy qua nhiều mẻ sản phẩm. Vì vậy một lô vitamin có thể lan ra hàng chục lô lon. Cỡ lô NLHH càng lớn thì phạm vi thu hồi càng rộng. Đây là một lý do để giữ cỡ mẻ NLHH vừa phải (50.25.725.600), đổi lại phải chạy lệnh NLHH nhiều lần hơn.

**Nhà máy tự phát hiện** (ví dụ khiếu nại ở nhánh 3 cho thấy lỗi có hệ thống) thì bắt đầu từ 65.20.400.450 Determine a product requires a recall. Truy xuất ngược trước để tìm nguyên nhân, rồi mới truy xuất xuôi để tìm phạm vi. Các bước sau đó giống như trên.

| Thời điểm | Bút toán |
|---|---|
| Hủy tồn kho bị ảnh hưởng | Nợ Chi phí hủy hàng / Có Kho NVL, Kho thành phẩm |
| Hàng khách trả về, credit note | Như nhánh 3 |
| Trả vitamin cho NCC | Nợ Phải trả NCC (hoặc Hàng mua chưa có hóa đơn) / Có Kho NVL |
| NCC bồi hoàn chi phí thu hồi | Nợ Phải thu NCC (hoặc trừ vào Phải trả) / Có Thu nhập khác hoặc giảm chi phí |

## Nhánh ngoại lệ đổi gì trong MRP

Cả 4 nhánh đều tác động lên MRP qua cùng một đường: **lượng cung khả dụng giảm**. MRP không cần biết lý do. Lô bị chặn, PO bị hủy phần còn lại, hoặc lô bị hủy đều làm cung giảm, và lần chạy MRP sau sẽ sinh planned order bù (50.35.700). Việc của người lập kế hoạch là xem lại các planned order bù này trước khi firm, vì chúng thường cần làm gấp và có thể làm xáo trộn lịch sản xuất đã tối ưu (70.20.030.400).

## Tóm tắt các nhánh

| Nhánh | Phát hiện ở | Status chặn | Kết thúc bằng | Ai chịu chi phí |
|---|---|---|---|---|
| 1. Nhận thiếu, hỏng | Cửa kho | `Chặn` (nếu đã nhận) | Trả NCC, MRP bù | NCC |
| 2. QC BTP không đạt | QC sau RAF | `Cách ly` → `Chặn` | Tái chế hoặc hủy, CAPA | Nhà máy |
| 3. Khách trả hàng | Khách | Tùy lý do: `Khả dụng`, `Cách ly` hoặc `Chặn` | Bán lại hoặc hủy, credit note | Nhà máy hoặc khách, tùy nguyên nhân |
| 4. Thu hồi do NCC | NCC báo | `Chặn` toàn phạm vi | Hủy, trả NCC, đòi bồi hoàn | NCC, theo hợp đồng |
