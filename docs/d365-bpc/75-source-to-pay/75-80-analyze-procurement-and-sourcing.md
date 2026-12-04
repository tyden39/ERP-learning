# Analyze procurement and sourcing (75.80.000.000)

End-to-end process: **Source to pay** (75.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Finance; Supply Chain Management; Microsoft Copilot Studio
- APQC: 4.2 Procure materials and services
- Functional area: Business process catalog > Source to pay


## Measure and analyze procurement spend (75.80.010.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Business Central; Supply Chain Management; Microsoft Copilot Studio
- APQC: 4.2.1.5 Analyze organization’s spend profile
- Functional area: Business process catalog > Source to pay

Measure and Analyze Procurement Spend in Dynamics 365 finance and operations apps enables organizations to track, categorize, and report on all procurement expenditures. The system aggregates spend data across vendors, categories, and business units, providing dashboards and analytics to identify cost-saving opportunities, monitor compliance, and support strategic sourcing decisions. Standard features include spend analysis reports, vendor spend breakdowns, and integration with Power BI for advanced analytics.

### Analyze purchases spend and trends in Dynamics 365 Supply Chain Management (75.80.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Period spend; Procurement and sourcing > Analytics > Product spend; Procurement and sourcing > Analytics > Spend trend; Procurement and sourcing > Analytics > Vendor location spend; Procurement and sourcing > Analytics > Vendor spend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchases by vendor in Dynamics 365 Supply Chain Management Topic covers business processes for measuring and analyzing procurement spend and supplier performance rom a per vendor perspective.  This refers to the process of reviewing and evaluating data related to the purchasing of goods and services within an organization, including supplier performance, pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

#### Analyze purchases by vendor (75.80.010.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Vendor spend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi

From the main menu, navigate to Procurement and sourcing > Analytics > Vendor spend; Review purchase spend by vendor using analytics workspace or Power BI report.

Test cases:

- `75.80.010.100.100.100` Open vendor spend report — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor spend; Navigate to vendor spend report and confirm data loads.
- `75.80.010.100.100.200` Filter by vendor — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor spend; Apply vendor filter and validate spend metrics.
- `75.80.010.100.100.300` Export vendor spend report — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor spend; Export report to Excel or PDF.

#### Analyze purchases by product (75.80.010.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Product spend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi

From the main menu, navigate to Procurement and sourcing > Analytics > Product spend; Review purchase spend by product.

Test cases:

- `75.80.010.100.200.100` Open product spend report — From the main menu, navigate to Procurement and sourcing > Analytics > Product spend; Access product spend report and validate KPIs.
- `75.80.010.100.200.200` Filter by product category — From the main menu, navigate to Procurement and sourcing > Analytics > Product spend; Apply category filter and confirm results.

#### Analyze purchases by period (75.80.010.100.275)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Period spend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi

From the main menu, navigate to Procurement and sourcing > Analytics > Period spend; Review purchase spend by time period.

Test cases:

- `75.80.010.100.275.100` Apply date range filter — From the main menu, navigate to Procurement and sourcing > Analytics > Period spend; Filter report by fiscal period and validate totals.

#### Analyze purchases by vendor location (75.80.010.100.325)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Vendor location spend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi

From the main menu, navigate to Procurement and sourcing > Analytics > Vendor location spend; Review spend by vendor geography.

Test cases:

- `75.80.010.100.325.100` Filter by vendor location — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor location spend; Apply location filter and confirm spend metrics.

#### Analyze purchase spend over time (75.80.010.100.375)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Spend trend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi

From the main menu, navigate to Procurement and sourcing > Analytics > Spend trend; Review trend charts for purchase spend.

Test cases:

- `75.80.010.100.375.100` View spend trend chart — From the main menu, navigate to Procurement and sourcing > Analytics > Spend trend; Validate trend visualization for selected period.

#### Analyze purchase spend by vendor (75.80.010.100.425)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Vendor spend
- Alt. sequence: 75.50.090.600
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi

From the main menu, navigate to Procurement and sourcing > Analytics > Vendor spend; Compare vendor spend rankings.

Test cases:

- `75.80.010.100.425.100` Rank vendors by spend — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor spend; Sort vendors by spend and export results.

### Analyze purchases by vendor in Dynamics 365 Business Central (75.80.010.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchases by vendor in Dynamics 365 Supply Chain Management Topic covers business processes for measuring and analyzing procurement spend and supplier performance rom a per vendor perspective.  This refers to the process of reviewing and evaluating data related to the purchasing of goods and services within an organization, including supplier performance, pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

### Analyze purchases by products in Dynamics 365 Supply Chain Management (75.80.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.010.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchases by products in Dynamics 365 Supply Chain Management

Topic covers business processes for measuring and analyzing procurement spend and supplier performance from a per item perspective.

This refers to the process of reviewing and evaluating data related to the purchasing of specific goods and services within an organization, including pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

### Analyze purchases by products in Dynamics 365 Business Central (75.80.010.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchases by products in Dynamics 365 Supply Chain Management Topic covers business processes for measuring and analyzing procurement spend and supplier performance from a per item perspective.  This refers to the process of reviewing and evaluating data related to the purchasing of specific goods and services within an organization, including pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

### Analyze purchases by period in Dynamics 365 Supply Chain Management (75.80.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.010.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchases by period in Dynamics 365 Supply Chain Management

Topic covers business processes for measuring and analyzing procurement spend and supplier performance from a time period perspective.

This refers to the process of reviewing and evaluating data related to the purchasing of specific goods and services within an organization, including pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

### Analyze purchases by vendor location in Dynamics 365 Supply Chain Management (75.80.010.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.010.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchases by vendor location in Dynamics 365 Supply Chain Management

Topic covers business processes for measuring and analyzing procurement spend and supplier performance rom a per vendor perspective.

This refers to the process of reviewing and evaluating data related to the purchasing of goods and services within an organization, including supplier performance, pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

### Analyze purchase spend over time in Dynamics 365 Supply Chain Management (75.80.010.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.010.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchase spend over time in Dynamics 365 Supply Chain Management

Topic covers business processes for measuring and analyzing procurement spend and supplier performance from a time period perspective.

This refers to the process of reviewing and evaluating data related to the purchasing of specific goods and services within an organization, including pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

### Analyze purchase spend over time in Dynamics 365 Business Central (75.80.010.501)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Analyze purchase spend over time in Dynamics 365 Supply Chain Management Topic covers business processes for measuring and analyzing procurement spend and supplier performance from a time period perspective.  This refers to the process of reviewing and evaluating data related to the purchasing of specific goods and services within an organization, including pricing, spend patterns, and contract compliance, to identify areas for cost optimization and process improvement within the procurement function.

### Analyze purchase spend by vendor in Dynamics 365 Supply Chain Management (75.80.010.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.010.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

See #18623 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/18623/]

### Analyze purchase spend by vendor in Dynamics 365 Business Central (75.80.010.601)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7056v0

See #18623 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/18623/]

### Identify spend anomalies with a Copilot Studio agent (75.80.010.700)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio
https://adoption.microsoft.com/scenario-library/finance/

Procurement and finance teams build an agent in Copilot Studio that scans spend data for unusual patterns such as unexpected spikes or duplicate charges. The agent routes its findings to procurement and finance reviewers so they can investigate and act on them.

## Manage supplier performance (75.80.020.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.1.5 Analyze organization’s spend profile
- Functional area: Business process catalog > Source to pay

See also Processes list under #7797 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/7797/]

### Analyze procurement performance and compliance in Dynamics 365 Supply Chain Management (75.80.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Compliance; Procurement and sourcing > Analytics > Open purchase orders; Procurement and sourcing > Analytics > Supply performance; Procurement and sourcing > Analytics > Vendor certifications; Procurement and sourcing > Analytics > Vendor performance; Procurement and sourcing > Analytics > Vendor statistics
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c7069v0

This scenario enables organizations to systematically review and monitor all open purchase orders (POs) within Dynamics 365 Supply Chain Management. Users can track the status of outstanding POs, identify bottlenecks, and ensure timely follow-up on pending deliveries or approvals. The system provides real-time visibility into PO aging, expected receipts, and exceptions, supporting proactive supplier management and operational efficiency. Standard dashboards and analytical reports allow procurement and AP teams to drill into open orders by supplier, location, business unit, or material group, facilitating informed decision-making and compliance with procurement policies.

#### Analyze open purchase orders (75.80.020.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Open purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Analytics > Open purchase orders; Review open PO status, aging, and delivery dates.

Test cases:

- `75.80.020.100.100.100` Open open-PO report — From the main menu, navigate to Procurement and sourcing > Analytics > Open purchase orders; Navigate to open PO report and confirm data loads.
- `75.80.020.100.100.200` Filter by vendor or date — From the main menu, navigate to Procurement and sourcing > Analytics > Open purchase orders; Apply filters and validate PO counts and values.
- `75.80.020.100.100.300` Export open PO report — From the main menu, navigate to Procurement and sourcing > Analytics > Open purchase orders; Export report to Excel or PDF.

#### Analyze vendor statistics (75.80.020.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Vendor statistics
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Analytics > Vendor statistics; Review vendor transaction volume, spend, and performance KPIs.

Test cases:

- `75.80.020.100.200.100` Open vendor statistics report — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor statistics; Access vendor statistics dashboard and validate KPIs.
- `75.80.020.100.200.200` Filter by vendor group — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor statistics; Apply vendor group filter and confirm metrics update.

#### Analyze vendor delivery performance (75.80.020.100.275)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Vendor performance
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Analytics > Vendor performance; Review on-time and in-full delivery metrics.

Test cases:

- `75.80.020.100.275.100` View OTIF KPIs — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor performance; Validate OTIF metrics for selected vendor and period.
- `75.80.020.100.275.200` Drill into delivery performance details — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor performance; Drill down to PO line-level delivery data.

#### Analyze supply performance (75.80.020.100.350)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Supply performance
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Analytics > Supply performance; Review supply reliability and lead-time adherence.

Test cases:

- `75.80.020.100.350.100` Open supply performance dashboard — From the main menu, navigate to Procurement and sourcing > Analytics > Supply performance; Access dashboard and confirm lead-time KPIs.
- `75.80.020.100.350.200` Filter by item or category — From the main menu, navigate to Procurement and sourcing > Analytics > Supply performance; Apply filters and validate performance metrics.

#### Analyze purchase agreement certification compliance (75.80.020.100.425)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Compliance
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Analytics > Compliance; Review compliance with certification requirements tied to agreements.

Test cases:

- `75.80.020.100.425.100` Open compliance report — From the main menu, navigate to Procurement and sourcing > Analytics > Compliance; Access compliance dashboard and confirm certification KPIs.
- `75.80.020.100.425.200` Filter by agreement type — From the main menu, navigate to Procurement and sourcing > Analytics > Compliance; Apply filter by agreement type and validate compliance percentage.

#### Analyze vendor certifications (75.80.020.100.500)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Vendor certifications
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Procurement and sourcing > Analytics > Vendor certifications; Review vendor certification status and expiry dates.

Test cases:

- `75.80.020.100.500.100` Open vendor certification dashboard — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor certifications; Access certification dashboard and confirm data accuracy.
- `75.80.020.100.500.200` Filter by certification type — From the main menu, navigate to Procurement and sourcing > Analytics > Vendor certifications; Apply filter and validate vendor compliance.

### Analyze open purchase orders in Dynamics 365 Business Central (75.80.020.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c7070v0

Analyze open purchase orders in Dynamics 365 Business Central. This scenario describes how to analyze open purchase orders in Dynamics 365 Business Central using Business Central.

### Analyze vendor statistics in Dynamics 365 Supply Chain Management (75.80.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.020.100
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Analyze vendor statistics in Dynamics 365 Supply Chain Management

A "vendor statistics report" is a detailed analysis that provides insights into your purchasing activity with different vendors, including information like the quantity of items purchased, total spend, average price, delivery performance, and other key metrics, allowing you to evaluate and compare the performance of various suppliers to make informed procurement decisions.

Reports at Proc. & Sourcing > Vendor statistics, Distribution Reports, Purchase Performance Analysis, and Supply Risk Assessment.

### Analyze vendor statistics in Dynamics 365 Business Central (75.80.020.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Analyze vendor statistics in Dynamics 365 Supply Chain Management A "vendor statistics report" is a detailed analysis that provides insights into your purchasing activity with different vendors, including information like the quantity of items purchased, total spend, average price, delivery performance, and other key metrics, allowing you to evaluate and compare the performance of various suppliers to make informed procurement decisions.  Reports at Proc. & Sourcing > Vendor statistics, Distribution Reports, Purchase Performance Analysis, and Supply Risk Assessment.

### Analyze vendor delivery performance in Dynamics 365 Supply Chain Management (75.80.020.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.020.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze vendor delivery performance in Dynamics 365 Supply Chain Management

A "vendor statistics report" is a detailed analysis that provides insights into your purchasing activity with different vendors, including information like the quantity of items purchased, total spend, average price, delivery performance, and other key metrics, allowing you to evaluate and compare the performance of various suppliers to make informed procurement decisions.

There is a report called Vendor delivery performance on receipt. This has an analysis in percentage on time. Reports at Proc. & Sourcing > Vendor statistics, Distribution Reports, Purchase Performance Analysis, and Supply Risk Assessment.

### Analyze supply performance in Dynamics 365 Supply Chain Management (75.80.020.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.020.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze supply performance in Dynamics 365 Supply Chain Management

In Dynamics 365, vendor key performance indicators (KPIs) are statistics that measure how well a vendor helps a company achieve its business goals:. Indicators are often such things as:

> On-time delivery rates: How often a vendor delivers on time > Delivery quality: The quality of a vendor's deliveries > Over- or under-delivery: How often a vendor delivers more or fewer items than > ordered > Defect rates: The rate at which a vendor delivers defective items > Defect severity: The severity of a vendor's defects > Procurement cycle: The average time it takes a vendor to fulfill an order

Some reports are available th9rugh the standard Inquiries and Reports menu selections.

### Analyze purchase agreement certification compliance in Dynamics 365 Supply Chain Management (75.80.020.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.020.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze purchase agreement certification compliance

### Analyze vendor certifications in Dynamics 365 Finance (75.80.020.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.020.100
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Analyze vendor certifications

This scenario defines the process in which supplier certifications are analyzed.

## Analyze rebates and incentives (75.80.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.1.5 Analyze organization’s spend profile
- Functional area: Business process catalog > Source to pay

Analyze Rebates and Incentives in Dynamics 365 finance and operations apps enables organizations to track, calculate, and report on supplier rebates, discounts, and incentive programs. The system automates accruals, validates eligibility, and ensures accurate financial recognition. Users can configure rebate agreements, monitor performance against targets, and generate reports for audit and compliance.

### Analyze rebate and incentives in Dynamics 365 Supply Chain Management (75.80.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Rebate claims; Procurement and sourcing > Analytics > Rebate transactions
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

Analyze rebate claims If the purchase orders qualify for a rebate, a rebate claim is generated for every order line as soon as a purchase invoice has been posted. This process is automatic. Later, you can review the expected rebates and see the impact of those rebates on the product's cost and profit margin.

#### Analyze rebate claims (75.80.030.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Rebate claims
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Procurement and sourcing > Analytics > Rebate claims; Review rebate claim details and statuses.

Test cases:

- `75.80.030.100.100.100` Open rebate claims report — From the main menu, navigate to Procurement and sourcing > Analytics > Rebate claims; Navigate to rebate claims dashboard and confirm data loads.
- `75.80.030.100.100.200` Filter rebate claims by vendor — From the main menu, navigate to Procurement and sourcing > Analytics > Rebate claims; Apply vendor filter and validate claim totals.
- `75.80.030.100.100.300` Export rebate claims report — From the main menu, navigate to Procurement and sourcing > Analytics > Rebate claims; Export report to Excel or PDF.

#### Analyze rebate transactions (75.80.030.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Rebate transactions
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Procurement and sourcing > Analytics > Rebate transactions; Review posted rebate transactions and accruals.

Test cases:

- `75.80.030.100.200.100` Open rebate transactions report — From the main menu, navigate to Procurement and sourcing > Analytics > Rebate transactions; Access rebate transaction details and confirm KPIs.
- `75.80.030.100.200.200` Filter rebate transactions by period — From the main menu, navigate to Procurement and sourcing > Analytics > Rebate transactions; Apply date filter and validate totals.

### Analyze rebate transactions in Dynamics 365 Supply Chain Management (75.80.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.030.100
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

Analyze rebate transactions

If the purchase orders qualify for a rebate, a rebate claim is generated for every order line as soon as a purchase invoice has been posted. This process is automatic. Later, you can review the expected rebates and see the impact of those rebates on the product's cost and profit margin.

## Analyze sourcing effectiveness (75.80.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Supply Chain Management
- APQC: 4.2.1.5 Analyze organization’s spend profile
- Functional area: Business process catalog > Source to pay

Analyze Sourcing Effectiveness in Dynamics 365 finance and operations apps provides analytics on sourcing strategies, supplier selection, and procurement outcomes. The system tracks sourcing events, bid responses, contract awards, and savings achieved. Users can compare sourcing cycles, evaluate supplier competitiveness, and identify opportunities for improvement. Integration with procurement and supplier management modules ensures end-to-end visibility.

### Analyze sourcing effectiveness in Dynamics 365 Supply Chain Management (75.80.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Delay analysis; Procurement and sourcing > Analytics > PR statistics; Procurement and sourcing > Analytics > RFQ statistics; Procurement and sourcing > Analytics > Supply schedule
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze request for quotation statistics Standard reports available: Request for quotation item/vendor Request for quotation vendor/item

#### Analyze RFQ statistics (75.80.040.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > RFQ statistics
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Analytics > RFQ statistics; Review RFQ response rates and award metrics.

Test cases:

- `75.80.040.100.100.100` Open RFQ statistics report — From the main menu, navigate to Procurement and sourcing > Analytics > RFQ statistics; Access RFQ dashboard and confirm KPIs.
- `75.80.040.100.100.200` Filter RFQ report by vendor — From the main menu, navigate to Procurement and sourcing > Analytics > RFQ statistics; Apply vendor filter and validate metrics.

#### Analyze purchase requisition statistics (75.80.040.100.175)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > PR statistics
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Analytics > PR statistics; Review PR approval cycle times and volumes.

Test cases:

- `75.80.040.100.175.100` Open PR statistics report — From the main menu, navigate to Procurement and sourcing > Analytics > PR statistics; Access PR dashboard and confirm data accuracy.

#### Analyze supply schedule (75.80.040.100.225)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Supply schedule
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Analytics > Supply schedule; Review planned supply schedules and adherence.

Test cases:

- `75.80.040.100.225.100` Open supply schedule report — From the main menu, navigate to Procurement and sourcing > Analytics > Supply schedule; Access supply schedule dashboard and validate KPIs.

#### Analyze calculated delays (75.80.040.100.275)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Analytics > Delay analysis
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/contract-lifecycle-management/clm-overview

From the main menu, navigate to Procurement and sourcing > Analytics > Delay analysis; Review calculated delays for sourcing and delivery.

Test cases:

- `75.80.040.100.275.100` Open delay analysis report — From the main menu, navigate to Procurement and sourcing > Analytics > Delay analysis; Access delay analysis dashboard and confirm metrics.

### Analyze purchase requisitions statistics in Dynamics 365 Supply Chain Management (75.80.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.040.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze purchase requisitions statistics

Standard reports available: Purchase requisition statistics

### Analyze the supply schedule in Dynamics 365 Supply Chain Management (75.80.040.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.040.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze the supply schedule:

Analyze supply schedule refers to a report or set of reports that provide detailed insights into the movement and status of goods throughout the distribution network, including information on inventory levels at warehouses, sales orders, shipments, deliveries, and any potential issues or delays that may arise during the distribution process.

Standard reports available: > Supply performance

### Analyze the supply schedule in Dynamics 365 Business Central (75.80.040.301)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze the supply schedule: Analyze supply schedule refers to a report or set of reports that provide detailed insights into the movement and status of goods throughout the distribution network, including information on inventory levels at warehouses, sales orders, shipments, deliveries, and any potential issues or delays that may arise during the distribution process.  Standard reports available: > Supply performance

### Analyze calculated delays in Dynamics 365 Supply Chain Management (75.80.040.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.80.040.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Analyze calculated delays

Calculated delays are realistic due dates for transactions that are calculated by master planning.
- Master planning compares planned orders to actual supply
- Master planning considers lead times, material availability, capacity availability, and planning parameters
- If supply won't meet demand in time, master planning generates a calculated delay message

## Analyze account payable (75.80.050.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Finance
- APQC: 4.2.1.5 Analyze organization’s spend profile
- Functional area: Business process catalog > Source to pay

Analyze Accounts Payable in Dynamics 365 finance and operations apps provides comprehensive visibility into AP transactions, aging, payment cycles, and vendor balances. The system supports automated invoice matching, approval workflows, and payment processing (ACH, check, wire). Users can generate aging reports, monitor payment status, and reconcile accounts. Integration with procurement and financial modules ensures accurate and timely AP management.

### Analyze accounts payable effectiveness in Dynamics 365 Finance (75.80.050.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Analytics > Broker claims; Accounts payable > Analytics > Invoice automation; Accounts payable > Analytics > Invoice turnover; Accounts payable > Analytics > Matching details; Accounts payable > Inquiries > Accrued purchases; Accounts payable > Inquiries > Open transactions; Accounts payable > Inquiries > Promissory notes; Accounts payable > Inquiries > Received not invoiced; Accounts payable > Inquiries > Vendor aging; Accounts payable > Inquiries > Vendor payments; Accounts payable > Periodic tasks > Reconcile
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7120v0

Vendor aging analysis in Dynamics 365 finance and operations apps provides visibility into outstanding payables by vendor and aging period (e.g., current, 30, 60, 90+ days). This scenario enables finance teams to monitor overdue balances, assess payment risks, and optimize cash flow. The system generates aging reports based on invoice due dates, supporting proactive vendor management and compliance with payment terms.

#### Analyze vendor aging (75.80.050.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Vendor aging
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Inquiries > Vendor aging; Review outstanding balances by aging bucket.

Test cases:

- `75.80.050.100.100.100` Open vendor aging report — From the main menu, navigate to Accounts payable > Inquiries > Vendor aging; Access aging report and confirm balances.

#### Reconcile vendor subledger to ledger (75.80.050.100.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Periodic tasks > Reconcile
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Periodic tasks > Reconcile; Validate subledger and GL reconciliation.

Test cases:

- `75.80.050.100.150.100` Run reconciliation report — From the main menu, navigate to Accounts payable > Periodic tasks > Reconcile; Generate reconciliation report and review differences.

#### Analyze vendor open transactions (75.80.050.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Open transactions
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Inquiries > Open transactions; Review open invoices and payments.

Test cases:

- `75.80.050.100.200.100` Open vendor open transactions report — From the main menu, navigate to Accounts payable > Inquiries > Open transactions; Access open transactions and validate details.

#### Analyze invoice turnover (75.80.050.100.250)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Analytics > Invoice turnover
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Analytics > Invoice turnover; Review invoice processing cycle times.

Test cases:

- `75.80.050.100.250.100` Open invoice turnover dashboard — From the main menu, navigate to Accounts payable > Analytics > Invoice turnover; Access dashboard and confirm KPIs.

#### Analyze invoice automation (75.80.050.100.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Analytics > Invoice automation
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Analytics > Invoice automation; Review automation success rates and exceptions.

Test cases:

- `75.80.050.100.300.100` Open invoice automation report — From the main menu, navigate to Accounts payable > Analytics > Invoice automation; Access automation dashboard and validate metrics.

#### Analyze received-not-invoiced transactions (75.80.050.100.350)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Received not invoiced
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Inquiries > Received not invoiced; Review RNIs for accrual accuracy.

Test cases:

- `75.80.050.100.350.100` Open RNI report — From the main menu, navigate to Accounts payable > Inquiries > Received not invoiced; Access RNI report and confirm balances.

#### Analyze broker claims (75.80.050.100.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Analytics > Broker claims
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Analytics > Broker claims; Review broker claim transactions.

Test cases:

- `75.80.050.100.400.100` Open broker claims report — From the main menu, navigate to Accounts payable > Analytics > Broker claims; Access broker claims dashboard and validate data.

#### Analyze vendor invoices and matching details (75.80.050.100.450)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Analytics > Matching details
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Analytics > Matching details; Review invoice matching compliance.

Test cases:

- `75.80.050.100.450.100` Open invoice matching report — From the main menu, navigate to Accounts payable > Analytics > Matching details; Access matching details and confirm exceptions.

#### Analyze accrued purchases (75.80.050.100.500)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Accrued purchases
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Inquiries > Accrued purchases; Review accrual postings for purchases.

Test cases:

- `75.80.050.100.500.100` Open accrued purchases report — From the main menu, navigate to Accounts payable > Inquiries > Accrued purchases; Access report and validate accrual balances.

#### Analyze vendor payments (75.80.050.100.550)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Vendor payments
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Inquiries > Vendor payments; Review payment history and trends.

Test cases:

- `75.80.050.100.550.100` Open vendor payments report — From the main menu, navigate to Accounts payable > Inquiries > Vendor payments; Access vendor payments dashboard and confirm totals.

#### Analyze promissory notes (75.80.050.100.600)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Promissory notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/turkiye/emea-turkiye-checks-and-promissory-notes

From the main menu, navigate to Accounts payable > Inquiries > Promissory notes; Review promissory note transactions.

Test cases:

- `75.80.050.100.600.100` Open promissory notes report — From the main menu, navigate to Accounts payable > Inquiries > Promissory notes; Access promissory notes report and validate details.

### Analyze vendor aging in Dynamics 365 Business Central (75.80.050.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7121v0

Analyze vendor aging in Dynamics 365 Business Central. This scenario describes how to analyze vendor aging in Dynamics 365 Business Central using Business Central.

### Reconcile vendor subledger to ledger in Dynamics 365 Finance (75.80.050.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario ensures that the vendor subledger (detailed vendor transactions) matches the general ledger control accounts. Dynamics 365 finance and operations apps provides reconciliation tools and reports to identify discrepancies, supporting audit requirements and financial integrity.

### Reconcile vendor subledger to general ledger in Dynamics 365 Business Central (75.80.050.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7123v0

Reconcile vendor subledger to general ledger in Dynamics 365 Business Central. This scenario describes how to reconcile vendor subledger to general ledger in Dynamics 365 Business Central using Business Central.

### Analyze vendor open transactions in Dynamics 365 Finance (75.80.050.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario provides visibility into all open (unpaid) vendor transactions, including invoices, credit notes, and payments in process. Dynamics 365 finance and operations apps enables users to filter, sort, and analyze open items to manage liabilities and prioritize payments.

### Analyze vendor open transactions in Dynamics 365 Business Central (75.80.050.301)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7125v0

Analyze vendor open transactions in Dynamics 365 Business Central. This scenario describes how to analyze vendor open transactions in Dynamics 365 Business Central using Business Central.

### Analyze vendor invoice turnover in Dynamics 365 Finance (75.80.050.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Invoice turnover analysis tracks the speed at which vendor invoices are processed and paid. Dynamics 365 finance and operations apps supports KPI reporting on invoice cycle times, helping organizations identify bottlenecks and improve payment efficiency.

### Analyze invoice automation in Dynamics 365 Finance (75.80.050.450)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Invoice automation leverages Dynamics 365 finance and operations apps’s capabilities to capture, match, and process invoices with minimal manual intervention. This includes OCR, automated matching to POs/receipts, and workflow routing for approvals.

### Analyze received not invoiced transactions in Dynamics 365 Finance (75.80.050.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario identifies goods/services received but not yet invoiced, supporting accruals and financial completeness. Dynamics 365 finance and operations apps tracks receipts and flags items pending vendor invoices.

### Analyze received not invoiced transactions in Dynamics 365 Business Central (75.80.050.501)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7129v0

Analyze received not invoiced transactions in Dynamics 365 Business Central. This scenario describes how to analyze received not invoiced transactions in Dynamics 365 Business Central using Business Central.

### Analyze broker claims in Dynamics 365 Finance (75.80.050.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Broker claims analysis tracks claims submitted by brokers for services rendered. Dynamics 365 finance and operations apps supports claim management, validation, and payment processing.

### Analyze vendor invoices and matching details in Dynamics 365 Finance (75.80.050.700)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario covers the matching of vendor invoices to purchase orders and receipts, supporting three-way match compliance. Dynamics 365 finance and operations apps automates matching and flags exceptions for review.

### Analyze vendor invoices and matching details in Dynamics 365 Business Central (75.80.050.701)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7132v0

Analyze vendor invoices and matching details in Dynamics 365 Business Central. This scenario describes how to analyze vendor invoices and matching details in Dynamics 365 Business Central using Business Central.

### Analyze accrued purchases in Dynamics 365 Finance (75.80.050.800)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Accrued purchases analysis ensures that goods/services received but not yet invoiced are properly accrued in financial statements. Dynamics 365 finance and operations apps automates accrual calculations and reporting.

### Analyze accrued purchases in Dynamics 365 Business Central (75.80.050.801)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7134v0

Analyze accrued purchases in Dynamics 365 Business Central. This scenario describes how to analyze accrued purchases in Dynamics 365 Business Central using Business Central.

### Analyze vendor payments in Dynamics 365 Finance (75.80.050.900)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Vendor payment analysis tracks payment status, schedules, and methods (ACH, check, wire). Dynamics 365 finance and operations apps provides dashboards and reports to monitor payment cycles and optimize cash management.

### Analyze vendor payments in Dynamics 365 Business Central (75.80.050.901)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7136v0

Analyze vendor payments in Dynamics 365 Business Central. This scenario describes how to analyze vendor payments in Dynamics 365 Business Central using Business Central.

### Analyze promissory notes in Dynamics 365 Finance (75.80.050.950)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.80.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Promissory notes management in Dynamics 365 finance and operations apps tracks notes issued to vendors as payment commitments. The system supports creation, tracking, and settlement of notes, ensuring compliance and financial accuracy.

## Manage procurement risks (75.80.060.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.1.5 Analyze organization’s spend profile
- Functional area: Business process catalog > Source to pay

Manage Procurement Risks in Dynamics 365 finance and operations apps enables organizations to identify, assess, and mitigate risks in the procurement process. The system supports risk scoring, compliance checks, and audit trails. Users can configure risk categories, monitor supplier risk profiles, and automate alerts for high-risk transactions. Integration with supplier management and compliance modules ensures proactive risk management.

### Analyze supply risk assessment details in Dynamics 365 Supply Chain Management (75.80.060.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Supply risk assessment for Microsoft Dynamics 365 Supply Chain Management lets you identify supply risks, so that you can act to help prevent supply chain disruptions. The Supply risk assessment workspace, together with the supplier performance and risk analysis reports, helps supply managers understand the risk of encountering sourcing shortages and delays. It enables businesses to take proactive actions to balance cost and resilience when they optimize their supply chains. See also #7733 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/7733/] and #18552 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/18552/]

#### Analyze supply risk assessment details (75.80.060.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review risk KPIs and planned order risk analysis.

Test cases:

- `75.80.060.100.100.100` Open supply risk assessment workspace — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Access workspace and confirm tiles load.
- `75.80.060.100.100.200` Apply master plan filter — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Select master plan and refresh visuals.
- `75.80.060.100.100.300` Drill into top-risk products — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; View top-risk products and detailed breakdown.
- `75.80.060.100.100.400` Export risk assessment report — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Export report to Excel or PDF.
