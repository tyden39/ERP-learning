# Bước 8 chi tiết: khóa sổ tháng 11/2026 (90 Record to report)

[← Mục lục](README.md) · Tổng quan: [bước 8 ở luồng chính](../milk-powder-order-to-delivery.md#8-khóa-sổ-cuối-kỳ-90-record-to-report) · Trước: [bước 7](07-cash-and-trace.md)

Bước 8 chạy **một lần cho cả tháng**, từ 01/12 tới 05/12/2026. Bước này không ghi lại giao dịch nào của bước 1–7. Nó chốt những gì còn dở, đối chiếu sổ phụ với sổ cái, kết chuyển thuế, rồi khóa kỳ. Khác với luồng chính, ví dụ này kết thúc tháng 11 mà **chưa thu và chưa trả tiền**, nên còn số dư thật để đối chiếu.

## Swimlane

```mermaid
sequenceDiagram
  participant TH as Kế toán tổng hợp
  participant GT as Kế toán giá thành
  participant AP as Kế toán phải trả
  participant TD as Kế toán phải thu
  participant D365 as D365
  GT->>D365: 01/12 rà lệnh mẻ chưa End
  AP->>D365: Rà hóa đơn NCC chờ, hàng nhận chưa có hóa đơn
  TD->>D365: Rà packing slip chưa xuất hóa đơn
  TH->>D365: Giới hạn module được ghi vào kỳ 11
  GT->>D365: 02/12 inventory close tới 30/11
  GT->>TH: Đối chiếu kho, sản xuất
  AP->>TH: Đối chiếu AP
  TD->>TH: Đối chiếu AR
  TH->>D365: 03/12 settle VAT tháng 11
  TH->>D365: 04/12 báo cáo tài chính
  TH->>D365: 05/12 đặt kỳ 11 On hold
```

## Số dư cần giải thích ngày 30/11

Chỉ tính giao dịch của ví dụ, không tính dư nợ đầu kỳ 800 triệu của NPP-HCM. Đơn vị: đồng.

| Tài khoản | Số dư | Vì sao | Đối chiếu với |
|---|---:|---|---|
| 1521, 1522, 1523, 1524 | 0 | NVL và NLHH đã tiêu hao hết | Inventory value report |
| 154 (NLHH, SANPHAM) | 0 | Hai lệnh đã End | Production reconciliation, WIP statement |
| 155 | 0 | Đã giao hết 10.000 lon | Inventory value report |
| 331 chưa có hóa đơn | 0 | Ba product receipt đều đã có hóa đơn | Danh sách hàng nhận chưa có hóa đơn |
| 331 theo NCC | Có 1.980.000.000 | Chưa tới hạn trả (11/12, 14/12) | AP ledger reconciliation |
| 131 | Nợ 3.960.000.000 | Chưa tới hạn thu (25/12) | AR ledger reconciliation |
| 1331 | Nợ 180.000.000 | VAT đầu vào | Bước settle VAT |
| 33311 | Có 360.000.000 | VAT đầu ra | Bước settle VAT |
| 511 | Có 3.600.000.000 | Doanh thu | Báo cáo kết quả kinh doanh |
| 632 | Nợ 1.800.000.000 | Giá vốn, variance 0 | Cost management workspace |

Kiểm tra nhanh: tài sản (131 = 3.960) − nợ phải trả (331 = 1.980, VAT phải nộp sau settle = 180) = **1.800**, bằng lãi gộp 3.600 − 1.800 (triệu đồng).

## Thao tác D365

| # | Ngày | Vai trò | Việc | Menu path | Trong ví dụ |
|---|---|---|---|---|---|
| 1 | 01/12 | GT | Kết thúc lệnh mẻ (90.60.020.100) | Production control > Production orders > All production orders, lọc status *Reported as finished* | Không còn lệnh nào. B-26-0501 và B-26-0502 đã End từ 23/11 |
| 2 | 01/12 | AP | Chốt AP (90.60.020.300) | Accounts payable > Invoices > **Pending vendor invoices**: phải trống | Ba hóa đơn đã post |
| 3 | 01/12 | AP | Rà hàng nhận chưa có hóa đơn (90.50.060.400) | Số dư 331 chưa có hóa đơn, và danh sách PO ở status *Received* | 0, nên không cần trích trước. Nếu VI-26-0602 về sau 30/11 thì số dư là 1.320.000.000 và đã được ghi sẵn nhờ bật post product receipt |
| 4 | 01/12 | TD | Chốt AR (90.60.020.400) | All sales orders, lọc status *Delivered* (đã giao chưa xuất hóa đơn) | Không còn đơn. SO-26-0412 đã *Invoiced* |
| 5 | 01/12 | AP | Đánh giá lại ngoại tệ (90.60.060.200, 90.60.060.400) | Accounts payable > Periodic tasks > Foreign currency revaluation | Bỏ qua, vì ví dụ không có công nợ ngoại tệ. Nếu PO-26-1101 tính bằng USD thì phải chạy, và chênh lệch tỷ giá vào 413 |
| 6 | 01/12 | TH | Giới hạn module được ghi vào kỳ 11 (sau khi việc 1–5 xong) | General ledger > Ledger setup > **Ledger calendars** > kỳ 11/2026 > *Module access* (90.60.100.100.310) | Chỉ để General ledger và Inventory còn ghi được (cho inventory close và bút toán điều chỉnh). Bán hàng, mua hàng, AP, AR ngừng ghi vào kỳ 11 |
| 7 | 02/12 | GT | **Inventory close** (90.60.020.500) | Cost management > Periodic tasks > **Closing and adjustment** > Close procedure > *Close inventory*, ngày 30/11/2026 | Chạy dạng batch. Với giá chuẩn, không có điều chỉnh kết toán. Sau bước này không ghi lùi giao dịch kho vào tháng 11 được nữa |
| 8 | 02/12 | GT | Đối chiếu kho (90.60.040.300) | Cost management > Inquiries and reports > Inventory value reports > **Inventory value**, ngày 30/11 | Giá trị tồn từng item group = 0 = số dư 1521–1524, 155 |
| 9 | 02/12 | GT | Đối chiếu sản xuất (90.60.040.400) | Production control > Inquiries and reports > **Reconciliation** | WIP = 0 = số dư 154 của cả hai dimension |
| 10 | 02/12 | AP | Đối chiếu AP (90.60.040.200) | Accounts payable > Inquiries and reports > **Ledger reconciliation report** | Sổ phụ NCC 1.980.000.000 = 331 |
| 11 | 02/12 | TD | Đối chiếu AR (90.60.040.100) | Accounts receivable > Inquiries and reports > **Ledger reconciliation report** | Sổ phụ khách 3.960.000.000 (+ dư đầu kỳ) = 131 |
| 12 | 02/12 | TH | Truy chênh lệch nếu có (90.70.120.100) | General ledger > Inquiries and reports > **Accounting source explorer** | Không có chênh lệch. Khi có, lần từ tài khoản → voucher → chứng từ gốc (PRC, picking list, RAF, PS, INV) |
| 13 | 03/12 | TH | Settle VAT (90.50.090.100) | Tax > Declarations > Sales tax > **Settle and post sales tax**: settlement period tháng, từ 01/11 tới 30/11, ngày giao dịch 30/11 | Kết quả thuần: Nợ 33311 / Có 1331, 180.000.000. Còn phải nộp 180.000.000, hạn 20/12 |
| 14 | 03/12 | GT | Phân tích giá thành (90.70.065.500) | Cost management workspace | Variance 0 trên cả hai lệnh. Giá vốn 180.000 đ/lon đúng chuẩn |
| 15 | 04/12 | TH | Báo cáo tài chính (90.60.090.700) | General ledger > Inquiries and reports > **Financial reports** | Bảng cân đối và kết quả kinh doanh tháng 11 |
| 16 | 05/12 | TH | Khóa kỳ (90.60.100.300, 90.60.100.100) | Ledger calendars > kỳ 11/2026 > Period status = **On hold** | Không ai ghi vào tháng 11 được nữa. **Permanently closed** thì không mở lại được, nên thường chỉ làm sau khi kiểm toán năm |

**Kết chuyển 911.** D365 không có bút toán kết chuyển 511, 632 sang 911 hằng tháng như sổ sách kế toán Việt Nam. Doanh nghiệp thường làm một trong hai cách: lập bút toán kết chuyển bằng general journal, hoặc để báo cáo kết quả kinh doanh đọc thẳng số dư 511 và 632 rồi chỉ kết chuyển khi khóa năm. Nếu cần sổ sách theo đúng chế độ kế toán Việt Nam, kiểm tra gói localization đang dùng.

**Theo dõi danh sách việc.** Toàn bộ 16 việc trên có thể đưa vào template `CLOSE-THANG` của *Financial period close workspace* (đã thiết lập ở [bước 0](00-setup.md#13-kế-toán-chung)), có người phụ trách, hạn và trạng thái từng việc.

## Kiểm tra

- Ledger calendars: kỳ 11/2026 ở status *On hold*.
- Cost management > Periodic tasks > Closing and adjustment: có một dòng close ngày 30/11/2026, status *Ended*.
- Trial balance ngày 30/11 khớp bảng số dư ở trên. Sau settle VAT: 1331 = 0, 33311 = Có 180.000.000.

## Điểm dễ sai

- **Chạy inventory close trước khi End hết lệnh.** Lệnh còn dở thì WIP còn treo. Variance sẽ rơi sang tháng sau và báo cáo giá thành tháng 11 bị sai.
- **Khóa module bán hàng quá sớm.** Đơn đã giao ngày 30/11 nhưng chưa kịp xuất hóa đơn thì doanh thu và giá vốn rơi sang tháng 12. Làm xong việc 1–5 rồi mới giới hạn module.
- **Đặt kỳ sang Permanently closed để "cho chắc".** Kiểm toán phát hiện sai sót thì không mở lại được, chỉ có thể điều chỉnh vào kỳ sau.
