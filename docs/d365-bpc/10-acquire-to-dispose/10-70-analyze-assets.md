# Analyze assets (10.70.000.000)

End-to-end process: **Acquire to dispose** (10.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- APQC: 9.3 Perform general accounting and reporting
- Functional area: Business process catalog > Acquire to dispose

This area focuses on leveraging asset data for performance analysis, ROI calculations, replacement planning, and strategic decision-making. Dynamics 365 finance and operations apps provides reporting and analytics tools to support asset optimization.


## Monitor asset inventory (10.70.010.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3.8 Track fixed-assets including physical inventory
- Functional area: Business process catalog > Acquire to dispose

This process involves reviewing and reporting on the current inventory of assets and their associated valuations. Dynamics 365 Finance & Operations provides tools to track asset acquisition costs, accumulated depreciation, book values, and asset locations. Users can generate reports to assess the completeness and accuracy of asset records, monitor changes in asset values, and support financial reporting and compliance.

### Analyze the fixed asset register in Dynamics 365 Finance (10.70.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

The fixed asset module contains a variety of ledger and subledger reports which provides up-to-date information regarding asset valuation. A common report to utilize is the Fixed Asset Roll Forward report highlighting relevant transactional data related to a fixed asset book. Prior to generating the report, the applicable format configuration/electronic reporting configuration must be imported from the Dataverse repository.

### Analyze fixed asset values in Dynamics 365 Finance (10.70.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Asset depreciation can be projected and analyzed at time of acquisition. Specifically, the combination of the acquisition transaction and service life establish the base depreciation 'Profile' which shows projected depreciation entries associated with an asset's book.

### Analyze asset condition in Dynamics 365 Finance (10.70.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Production > Maintenance

Analyzing asset condition in Dynamics 365 finance and operations apps involves recording and reviewing qualitative and quantitative assessments of asset health, such as condition ratings, maintenance history, and inspection results. While Dynamics 365 finance and operations apps natively supports financial and lifecycle data, it can be extended to capture condition-related attributes or integrate with operational systems that manage detailed condition assessments. This information supports decisions on asset replacement, maintenance planning, and impairment testing.

## Analyze asset leases (10.70.020.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Acquire to dispose

This process entails reviewing lease agreements, tracking lease liabilities and right-of-use assets, and analyzing lease-related expenses and commitments. Dynamics 365 finance and operations apps supports lease accounting in compliance with relevant standards, providing reports on lease balances, schedules, and financial impacts.

### Analyze asset lease liabilities in Dynamics 365 Finance (10.70.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

The Lease balances forecast lists information directly from the liability amortization schedule and asset depreciation schedule. The report shows forecasted amounts of the projected lease liability, and right-of-use assets over a period of time, including all projected expenses for those leases.

### Analyze the asset lease register in Dynamics 365 Finance (10.70.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Multiple report can be used to track the financial operations for leased assets. The Asset movement report serves as a roll forward report for the right-of-use asset balances for each lease. This report lets you view the asset transactions of a lease during a specified period. The Differences report shows the differences between information loaded into the Lease import framework and the information that's currently in the system. This lets you compare what was adjusted, updated, or added through the Lease import framework. The values in the report will vary based on the selected lease. The report will only show those fields that differ from what is currently in the system and what is in the staging tables. The old value is what is either currently in the system or what was previously in the system, depending on whether the import process has run. The new value shows the value that's in the staging table that will replace the old value. The Lease modification report shows all leases that have been modified within a specified date range. The report also shows the user who adjusted the lease, and the total amount of liability adjusted. The Lease movement report serves as a roll forward report for the lease liability balances for each lease. This report allows the user to view the liability transactions of a lease during a specified period. The Lease transactions inquiry shows all the journal entries that have been generated by Asset leasing. Each journal entry is linked with the book ID it was originated from. This lets you easily associate the journal entry with corresponding lease. The Lease transactions inquiry functions in a manner that's similar to the Voucher transactions page in General ledger.

## Analyze fixed assets (10.70.025.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Acquire to dispose

This process involves reviewing the fixed asset register, including acquisition, depreciation, impairment, and disposal activities. Dynamics 365 finance and operations apps provides comprehensive reporting and analysis tools to monitor asset lifecycles, track book values, and support audit and compliance requirements.

### Analyze fixed asset books in Dynamics 365 Finance (10.70.025.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows organizations to set up and manage multiple fixed asset books for each asset, supporting different accounting, tax, and reporting requirements. Each book can have its own depreciation method, calendar, and financial parameters. Users can analyze asset values, depreciation, and transactions across books, ensuring compliance with regulatory and management reporting needs. The system supports book-level adjustments, transfers, and disposals, providing a comprehensive view of asset performance and value.

### Monitor asset for mid-quarter convention in Dynamics 365 Finance (10.70.025.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance supports mid-quarter convention for depreciation, allowing organizations to apply specific rules when assets are placed in service or disposed of during a quarter. The system automatically calculates depreciation based on the mid-quarter convention, ensuring compliance with tax regulations. Users can monitor asset additions and disposals to determine if the mid-quarter convention applies, and generate reports to support tax filings and audits.

### Analyze asset depreciation in Dynamics 365 Finance (10.70.025.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance provides robust tools for calculating, posting, and analyzing asset depreciation. Users can select from multiple depreciation methods (straight-line, declining balance, etc.), set up depreciation schedules, and automate monthly or annual postings. The system supports depreciation projections, adjustments, and reporting at asset, group, or company level. Depreciation data is integrated with financial statements and supports audit and compliance requirements.

### Generate fixed asset statements in Dynamics 365 Finance (10.70.025.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance enables users to generate fixed asset statements, including asset listings, value summaries, depreciation reports, and disposal summaries. These statements support financial reporting, audit, and management analysis. The system allows customization of statement formats, filtering by asset group, location, or company, and export to various formats for external reporting.

#### Run the fixed asset statement validation report in Dynamics 365 Finance (10.70.025.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset statement > Fixed asset statement validation report
- Menu item: &mi=Output:AssetsInAssetStatement
- Functional area: Functional areas > Finance > Accounting > Asset financials

Run the captured report parameter dialog for a supplied fixed asset statement row and stop before uncaptured report results. During discovery, ask how Fixed asset statement row should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Fixed asset statement row, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.70.025.400.100.100` Run the fixed asset statement validation report — Execute only the exact captured steps and stop at the stated evidence boundary.

## Monitor asset performance (10.70.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 10.3.2.7 Monitor maintenance performance against targets/contracts
- Functional area: Business process catalog > Acquire to dispose

Monitoring asset performance involves tracking key metrics such as uptime, downtime, maintenance frequency, and operational efficiency. Dynamics 365 finance and operations apps can be configured to capture performance data, generate alerts, and provide dashboards for asset managers to assess asset health and optimize utilization.

### Analyze asset uptime, repairs, and incidents in Dynamics 365 Supply Chain Management (10.70.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 10.50.060.100
- Functional area: Functional areas > Operations > Production > Maintenance

Dynamics 365 Supply Chain Management enables organizations to track, allocate, and analyze maintenance costs associated with assets. The system captures direct and indirect costs from work orders, spare parts, labor, and external services, linking them to individual assets or asset groups. Users can review cost breakdowns, compare actual versus budgeted maintenance spend, and generate reports to support cost control, budgeting, and asset lifecycle management decisions.

### Analyze maintenance activity performance in Dynamics 365 Supply Chain Management (10.70.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 10.50.060.200
- Functional area: Functional areas > Operations > Production > Maintenance

Dynamics 365 Supply Chain Management provides tools to analyze maintenance activity performance, including tracking work order completion rates, mean time to repair (MTTR), mean time between failures (MTBF), and resource utilization. The system supports reporting on planned versus unplanned maintenance, technician productivity, and maintenance backlog. These analytics help organizations optimize maintenance strategies, improve asset reliability, and control costs.

### Monitor IoT signals from assets in Dynamics 365 Supply Chain Management (10.70.030.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 10.70.030.100
- Functional area: Functional areas > Operations > Production > Maintenance

## Analyze maintenance costs (10.70.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Acquire to dispose

This process focuses on capturing, categorizing, and analyzing maintenance expenses associated with assets. Dynamics 365 finance and operations apps supports tracking maintenance costs by asset, cost center, or project, enabling detailed cost analysis and supporting decisions on asset replacement or retention.

### Analyze maintenance costs in Dynamics 365 Supply Chain Management (10.70.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Maintenance

Dynamics 365 Supply Chain Management enables organizations to systematically track, allocate, and analyze maintenance costs for assets throughout their lifecycle. The system captures direct and indirect costs from maintenance work orders, spare parts, labor, and external services, associating these costs with specific assets or asset groups. Users can review detailed cost breakdowns, compare actual versus budgeted maintenance spend, and generate reports to support cost control, budgeting, and asset lifecycle management decisions.

### Analyze maintenance costs in Business Performance Analytics with Dynamics 365 Finance (10.70.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Production > Maintenance

Business Performance Analytics with Dynamics 365 Finance provides advanced analytical capabilities for maintenance cost analysis. Leveraging embedded Power BI and financial data models, users can visualize maintenance spend trends, perform variance analysis, and benchmark costs across asset classes, locations, or time periods. The platform supports interactive dashboards, drill-downs, and integration with other financial and operational data, enabling strategic decision-making and continuous improvement in asset management.

## Analyze asset utilization (10.70.050.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Acquire to dispose

Analyzing asset utilization involves measuring how effectively assets are used, including tracking usage hours, mileage, and assignment to projects or cost centers. Dynamics 365 finance and operations apps can support utilization analysis through integration with operational systems and by providing reports that inform asset allocation and replacement strategies.

### Monitor asset usage and consumption in Dynamics 365 Supply Chain Management (10.70.050.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Maintenance

Dynamics 365 Supply Chain Management provides robust capabilities for monitoring asset usage and consumption. The system tracks asset deployment, operational hours, mileage, and consumption of consumables (such as fuel or spare parts) through integrated work orders, IoT data, and manual entries. This enables organizations to analyze utilization rates, identify under- or over-utilized assets, and optimize asset allocation and maintenance schedules. The platform supports dashboards and reports for real-time and historical usage analysis, supporting data-driven decisions to maximize asset value and efficiency.

## Reconcile asset subledger (10.70.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3.7 Reconcile fixed-asset ledger
- Functional area: Business process catalog > Acquire to dispose

Reconciling the asset subledger involves ensuring that the fixed asset subledger in Dynamics 365 finance and operations apps matches the general ledger and other operational systems. The process includes identifying discrepancies, investigating root causes, and posting adjustments as needed to maintain financial integrity.

### Reconcile fixed asset subledger in Dynamics 365 Finance (10.70.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance provides comprehensive functionality for reconciling the fixed asset subledger with the general ledger. The system automatically posts asset acquisitions, disposals, transfers, and depreciation entries to the subledger, which can be matched against the GL for accuracy. Users can run reconciliation reports, investigate discrepancies, and ensure that asset balances, accumulated depreciation, and book values are correctly reflected in financial statements.

### Reconcile asset lease subledger in Dynamics 365 Finance (10.70.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance supports lease accounting in compliance with IFRS 16 and ASC 842, maintaining a dedicated lease subledger. The system tracks lease assets, liabilities, payments, and amortization schedules, posting entries to both the lease subledger and GL. Reconciliation processes ensure that lease balances, payments, and amortization are accurately reflected in financial statements.

### Reconcile asset maintenance subledger in Dynamics 365 Finance (10.70.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Production > Maintenance

Dynamics 365 Finance enables organizations to track capitalized maintenance costs and reconcile these against the GL. Maintenance transactions that meet capitalization criteria are posted to the asset maintenance subledger, with supporting documentation and cost allocation. Reconciliation ensures that capitalized repairs and improvements are accurately reflected in asset book values and depreciation schedules.

### Reconcile projects for assets in Dynamics 365 Finance (10.70.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows organizations to associate projects with asset acquisitions, construction, or improvements. Project accounting tracks costs, budgets, and progress, posting relevant transactions to the asset subledger and GL. Reconciliation ensures that project costs are correctly capitalized, transferred to assets, and reflected in financial statements.
