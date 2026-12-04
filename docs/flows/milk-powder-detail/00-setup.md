# Bước 0 chi tiết: thiết lập để luồng chạy được

[← Mục lục](README.md) · Tổng quan: [bước 0 ở luồng chính](../milk-powder-order-to-delivery.md#bước-0-dữ-liệu-gốc-phải-có-trước-khi-chạy-luồng)

Làm theo thứ tự dưới đây, vì mục sau dùng dữ liệu của mục trước. Ví dụ: mã hàng cần nhóm dimension đã có, công thức cần mã hàng đã có, cost rollup cần công thức và giá mua đã có. Giá trị trong cột "Ví dụ" là của nhà máy giả định trong [README](README.md).

## 1. Tổ chức và kho

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Site (70.10.010.300) | Inventory management > Setup > Inventory breakdown > Sites | `S1` Nhà máy Bình Dương |
| Kho | Inventory management > Setup > Inventory breakdown > Warehouses | `NM1`, bật **Use warehouse management processes**. Đây là kho WMS, nên nhận, cấp, soạn hàng đều sinh *work* cho thiết bị cầm tay |
| Vị trí kho | Warehouse management > Setup > Warehouse > Locations | Xem bảng vị trí bên dưới |
| Production input location | Trên warehouse `NM1` hoặc trên resource | `PROD-IN`: NVL soạn ra xưởng nằm ở đây. Picking list journal tiêu hao từ vị trí này |
| Inventory status (60.50.060.300) | Warehouse management > Setup > Inventory > Inventory statuses | `KD` Khả dụng (không chặn) · `CL` Cách ly (bật **Inventory blocking**) · `CHAN` Chặn (bật **Inventory blocking**). Status mặc định của `NM1` là `KD` |

| Vị trí | Dùng cho |
|---|---|
| `RECV` | Cửa nhận hàng. Hàng nhận xong nằm đây chờ cất |
| `NVL-A01…` | Kệ NVL và bao bì |
| `NLHH-STORE` | Bao NLHH. Luồng chính bắt buộc NLHH luôn vào đây trước khi ra xưởng |
| `PROD-IN` | Đầu vào xưởng |
| `PROD-OUT` | Đầu ra xưởng. RAF đặt hàng ở đây, rồi sinh work cất đi |
| `FG-B01…` | Kệ thành phẩm. BTP `CL` và thành phẩm `KD` nằm chung, phân biệt bằng status |
| `PACK` | Bàn đóng gói, in COA |
| `DOCK-OUT` | Cửa xuất, xếp xe |

## 2. Đơn vị tính

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Đơn vị (70.10.010.100) | Product information management > Setup > Units of measure > Units | `kg`, `lon`, `cai`, `bao` |
| Quy đổi riêng theo mã hàng (40.10.010.770) | Released product > Manage inventory > Unit conversions | NLHH-01: 1 `bao` = 20 `kg`. SP-800: 1 `thung` = 12 `lon` (dùng khi khách đặt theo thùng) |

## 3. Nhóm dimension và lô

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Storage dimension group | Product information management > Setup > Dimension and variant groups > Storage dimension groups | `WMS`: Site, Warehouse, Location, Inventory status, License plate đều active. Bắt buộc cho kho WMS |
| Tracking dimension group (40.10.010.200) | Product information management > Setup > Dimension and variant groups > Tracking dimension groups | `LO`: **Batch number** active, primary stock, *Blank receipt allowed* = No (không cho nhập kho mà thiếu lô). Dùng cho SP-800, NLHH-01, NL chính, vi chất. `KHONGLO`: không theo dõi lô, dùng cho bao bì |
| Batch number group (40.10.010.710) | Inventory management > Setup > Dimensions > Tracking number groups | `LO-SP`: định dạng `YYMMDD` + chữ cái theo ca (`261117A`), số này in trên đáy lon. `LO-NLHH`: `NLHH-YYMMDD-##`. Gán group vào released product |
| Batch attributes (40.10.010.740) | Product information management > Setup > Categories and attributes > Batch attributes | `DO_AM` (%, 0–3), `DAM` (g/100 g), `VIT_D` (µg/100 g), `VI_SINH` (Đạt/Không đạt). Gom thành batch attribute group `SP800-QC` rồi gán cho SP-800 |

## 4. Nhóm hàng, model group và tài khoản

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Item model group (40.10.010.100, 40.50.300.010) | Inventory management > Setup > Inventory > Item model groups | `STD`: inventory model **Standard cost**, stocked product, không cho tồn âm (physical và financial), **Post physical inventory** bật (để product receipt và packing slip ghi sổ cái) |
| Item group (40.10.020.600) | Inventory management > Setup > Inventory > Item groups | `TP` · `NL-CHINH` · `NL-VICHAT` · `NL-NLHH` · `BAOBI` |
| Gắn tài khoản cho item group (90.10.035.410) | Inventory management > Setup > Posting > Posting, tab **Inventory** và **Production** | Xem bảng dưới |
| Customer / vendor posting profile | Accounts receivable > Setup > Customer posting profiles; Accounts payable > Setup > Vendor posting profiles | Khách: summary account 131. NCC: 331 |
| Tài khoản hàng về chưa có hóa đơn | Inventory posting, loại *Purchase expenditure, un-invoiced* | Tài khoản chi tiết của 331 (luồng chính gọi là "331 chưa có hóa đơn"). Cần bật thêm **Post product receipt in ledger** trong Accounts payable parameters |
| Dimension công đoạn (90.10.040.700) | General ledger > Chart of accounts > Dimensions > Financial dimensions | `CONG_DOAN`: `NLHH`, `SANPHAM`. Đặt làm **default financial dimension** trên released product NLHH-01 và SP-800, để lệnh mẻ tự mang dimension của mã hàng, không cần người dùng nhập |

Tài khoản theo item group. Tên posting type lấy theo D365. Kế toán nên rà lại danh sách đầy đủ trên form Posting, vì mỗi phiên bản D365 có thể khác nhau đôi chút.

| Posting type | TP | NL-CHINH | NL-VICHAT | NL-NLHH | BAOBI |
|---|---|---|---|---|---|
| Inventory receipt / issue | 155 | 1521 | 1522 | 1523 | 1524 |
| Picking list offset (WIP khi tiêu hao) | | 154 | 154 | 154 | 154 |
| Report as finished offset (WIP khi báo hoàn thành) | 154 | | | 154 | |
| Cost of units, invoiced | 632 | | | | |
| Revenue | 511 | | | | |
| Production variance | 632 | | | 632 | |

Luồng chính tách 152 theo item group và giữ 154 một tài khoản theo dimension. Lý do nằm ở mục [Cách tách tài khoản](../milk-powder-order-to-delivery.md#chứng-từ-và-bút-toán-dọc-luồng).

## 5. Thuế

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Sales tax code | Tax > Indirect taxes > Sales tax > Sales tax codes | `VAT10` 10%. Settlement period theo tháng |
| Sales tax group / item sales tax group | Tax > Indirect taxes > Sales tax > Sales tax groups / Item sales tax groups | Khách và NCC trong nước: `VN`. Mọi mã hàng: `VAT10` |
| Ledger posting group | Tax > Setup > Sales tax > Ledger posting groups | Thuế đầu vào: 1331. Thuế đầu ra: 33311. Tài khoản settle: 33311 |

## 6. Mã hàng (released products)

Menu: Product information management > Products > Released products.

| Trường | SP-800 | NLHH-01 | SMP, BEO, LAC | Vi chất | Bao bì |
|---|---|---|---|---|---|
| Production type | **Formula** | **Formula** | None | None | None |
| Item group | TP | NL-NLHH | NL-CHINH | NL-VICHAT | BAOBI |
| Item model group | STD | STD | STD | STD | STD |
| Storage / tracking dimension | WMS / LO | WMS / LO | WMS / LO | WMS / LO | WMS / KHONGLO |
| Batch number group | LO-SP | LO-NLHH | (lô NCC) | (lô NCC) | |
| Inventory unit | lon | kg | kg | kg | cai |
| Shelf life period in days (40.10.010.700) | 730 | 182 | theo NCC | theo NCC | |
| Pick criteria | Expiration date (FEFO) | Expiration date | Expiration date | Expiration date | |
| Default financial dimension | CONG_DOAN = SANPHAM | CONG_DOAN = NLHH | | | |

**Hạn còn lại tối thiểu theo khách.** Nhà phân phối chỉ nhận lô còn ≥ 18 tháng. D365 xử lý việc này bằng *sellable days* (số ngày còn lại tối thiểu để được bán) trên mã hàng, và có thể đặt riêng theo khách. Kiểm tra trên demo xem phiên bản đang dùng đặt thông số này ở đâu.

## 7. Công thức

Menu: Product information management > Bills of materials and formulas > Formulas (40.20.090.300).

**NLHH-01**, formula version cho 100 kg, đã approve và activate:

| Dòng | Mã | SL | ĐVT | Line type | Ghi chú |
|---|---|---:|---|---|---|
| 1 | VIT-D3 | 0,5 | kg | Item | Bật dispensing (cân chia) |
| 2 | VIT-MIX | 9,5 | kg | Item | Bật dispensing |
| 3 | KHOANG | 40 | kg | Item | |
| 4 | DHA | 10 | kg | Item | |
| 5 | MALTO | 40 | kg | Item | Chất mang |

**SP-800**, formula version cho 1.000 lon:

| Dòng | Mã | SL | ĐVT | Line type |
|---|---|---:|---|---|
| 1 | SMP | 400 | kg | Item |
| 2 | BEO | 200 | kg | Item |
| 3 | LAC | 168 | kg | Item |
| 4 | **NLHH-01** | 32 | kg | **Item** (lý do ở [luồng chính](../milk-powder-order-to-delivery.md#cách-khai-báo-nlhh-trong-công-thức-sản-phẩm)) |
| 5–8 | LON, NAP, MUONG, NHAN | 1.000 | cai | Item |
| 9 | THUNG | 83,4 | cai | Item |

Mỗi dòng có **flushing principle = Manual**: tiêu hao được ghi bằng picking list journal với số lô thực tế, không để hệ thống trừ tự động. Hướng dẫn công việc cho hồ sơ mẻ gắn trên formula version (40.20.090.600).

**Route và resource** (70.10.010.500): `MIX-P` (máy trộn premix), `MIX-1` (máy trộn chính), `CAN-1` (dây chuyền đóng lon). Route NLHH-01 có 1 công đoạn: 10 Trộn premix trên MIX-P. Route SP-800 có 2 công đoạn: 10 Trộn trên MIX-1, 20 Đóng lon trên CAN-1. Ví dụ chỉ tính NVL nên không khai báo giá nhân công trên route.

## 8. Giá chuẩn

| Việc | Menu path | Ví dụ |
|---|---|---|
| Costing version (40.50.300.200) | Cost management > Predetermined cost policies setup > Costing versions | `STD-2026`, loại Standard cost, có ngày hiệu lực 01/01/2026 |
| Giá mua chuẩn của mã mua ngoài (40.50.300.150) | Trong costing version, Item prices: nhập giá mua cho từng mã | 13 đơn giá ở bảng [README](README.md#ví-dụ-xuyên-suốt-dữ-liệu-chung) |
| Cost rollup công thức (40.50.300.220) | Costing version > Calculation | Tính từ dưới lên: NLHH-01 = 562.500 đ/kg, SP-800 = 180.000 đ/lon |
| Activate | Costing version > Activate pending prices | Từ lúc này, mọi giao dịch kho đều ghi theo giá chuẩn |

## 9. Kế hoạch

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Master plan (50.15.800.100) | Master planning > Setup > Plans > Master plans; Master planning > Setup > Master planning parameters | Plan `MP`, đặt làm current dynamic plan. Kế hoạch chạy hằng đêm |
| Coverage group | Master planning > Setup > Coverage > Coverage groups | `REQ` (Requirement: mỗi nhu cầu sinh một planned order, hợp với MTO) cho SP-800 và NLHH-01. `PERIOD7` (gom nhu cầu theo 7 ngày) cho NVL |
| Item coverage (50.25.725.300) | Master planning > Item coverage | SP-800: không có tồn an toàn. NLHH-01: tồn an toàn 0, cỡ mẻ tối đa 400 kg. NVL: không có số lượng đặt tối thiểu |
| Lead time | Released product > Purchase / Production; hoặc trên trade agreement | V-NLC 7 ngày, V-VICHAT 7 ngày, V-BAOBI 9 ngày. Lệnh NLHH 0 ngày (trộn xong trong ngày). Lệnh SP-800 1 ngày |
| Margin | Master planning > Setup > Coverage > Coverage groups, nhóm *Safety margins* | SP-800: **issue margin** 1 ngày (soạn hàng trước ngày giao), **receipt margin** 7 ngày (4 ngày QC + 3 ngày dự phòng nếu phải kiểm lại). NLHH-01 và NVL: receipt margin 3 ngày (nhận, cất, dự phòng) |

## 10. Đối tác và giá

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| NCC (75.30.020) | Accounts payable > Vendors > All vendors | `V-NLC`, `V-VICHAT`, `V-BAOBI`. Điều khoản thanh toán 30 ngày |
| Hợp đồng khung (75.30.070.200) | Procurement and sourcing > Purchase agreements > All purchase agreements | `PA-0007` với V-NLC: cam kết 50.000 kg SMP năm 2026, giá 204.000 đ/kg |
| Giá mua theo NCC (75.30.080.200) | Procurement and sourcing > Price/discount agreements | Đơn giá vi chất và bao bì giống bảng ở README |
| Khách hàng | Accounts receivable > Customers > All customers | `NPP-HCM`, điều khoản 30 ngày, đơn vị bán `lon` |
| Hạn mức tín dụng (65.50.010.100) | Trên khách hàng, FastTab Credit and collections | Credit limit 5.000.000.000 đ |
| Chặn đơn theo tín dụng (65.50.050.100) | Credit and collections > Credit management > Setup > Blocking rules | Vượt hạn mức hoặc có nợ quá hạn > 15 ngày thì đơn vào hàng chờ duyệt |
| Giá bán (40.20.050.600) | Sales and marketing > Prices and discounts > Trade agreement journals | SP-800 cho NPP-HCM: 360.000 đ/lon |
| COA theo khách (60.50.040.440) | Inventory management > Setup > Certificate of analysis > Certificate of analysis customer groups | NPP-HCM thuộc nhóm phải in COA khi giao |

## 11. Quy trình kho

Mỗi luồng kho cần một bộ **location directive** (lấy hàng ở đâu, cất hàng vào đâu) và **work template** (công việc gồm những bước nào). Menu chung: Warehouse management > Setup > Location directives; Warehouse management > Setup > Work > Work templates.

| Luồng | Scenario | Work order type | Ví dụ |
|---|---|---|---|
| Nhận PO | 60.10.010.400 | Purchase orders | Pick ở `RECV`, put vào `NVL-*`. Riêng nhóm NL-NLHH không dùng luồng này |
| Cấp NVL cho xưởng | | Raw material picking | Pick theo FEFO từ `NVL-*` và `NLHH-STORE`, put vào `PROD-IN` |
| Cất hàng sau RAF | | Finished goods put away | NLHH-01 cất vào `NLHH-STORE`, SP-800 cất vào `FG-*` |
| Soạn đơn bán | 60.10.010.700 | Sales orders | Pick theo FEFO từ `FG-*` (chỉ status `KD`), put vào `PACK` |
| Wave template | 60.40.025.200 | | `WT-SO`: tự xử lý wave khi release, gom theo load |
| Menu thiết bị cầm tay | 60.40.030.800 | | Nhận PO, Cất hàng, Soạn NVL, Soạn đơn, Đổi status. Bắt quét số lô ở mọi bước |

## 12. Chất lượng

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Test (60.50.010.100) | Inventory management > Setup > Quality management > Tests | Độ ẩm, đạm, vitamin D, Enterobacteriaceae, Salmonella |
| Test group (60.50.020.200) | Inventory management > Setup > Quality management > Test groups | `TG-SP800`: 5 test trên, mỗi test có giới hạn min/max. Gắn mỗi test vào batch attribute tương ứng để kết quả tự ghi lên lô |
| Item sampling (60.50.010.400) | Inventory management > Setup > Quality management > Item sampling | `S10`: 10 lon mỗi lô, cố định |
| Quality association (60.50.020.100) | Inventory management > Setup > Quality management > Quality associations | Reference type **Production**, item SP-800, event **Report as finished**, execution **After**, test group TG-SP800, sampling S10. Kết quả: mỗi lần RAF tự sinh một quality order. NLHH-01 và NVL **không** có association, vì ví dụ không QC đầu vào và không QC NLHH |

## 13. Kế toán chung

| Thiết lập | Menu path | Ví dụ |
|---|---|---|
| Lịch tài chính (90.10.020.100) | General ledger > Calendars > Fiscal calendars | Năm 2026, 12 kỳ theo tháng |
| Lịch sổ cái | General ledger > Ledger setup > Ledger calendars | Kỳ 11/2026 đang Open. Bước 8 sẽ chuyển kỳ này sang On hold rồi đóng |
| Danh mục đóng kỳ (90.60.100.100.830) | General ledger > Period close > Financial period close configuration | Template `CLOSE-THANG` gồm các việc của [bước 8](08-period-close.md), có người phụ trách và hạn từng việc |

## Kiểm tra trước khi chạy bước 1

- Mở SP-800 > **Formula** > Check: công thức hợp lệ và có version đang active.
- Mở costing version `STD-2026`: SP-800 = 180.000 và NLHH-01 = 562.500 ở trạng thái **Active**.
- Tạo thử một đơn bán nháp: giá tự lên 360.000, đơn vị là lon.
- Chạy thử master planning trên một plan nháp: có planned batch order cho cả hai cấp.
