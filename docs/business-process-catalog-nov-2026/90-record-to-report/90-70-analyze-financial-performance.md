# Analyze financial performance (90.70.000.000)

End-to-end process: **Record to report** (90.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- APQC: 9.3 Perform general accounting and reporting
- Functional area: Business process catalog > Record to report

Effectively reporting and analyzing financials and cash flow is at the heart of informed decision-making for organizations. In this dynamic landscape, Dynamics 365 offers a comprehensive suite of tools and functionalities to streamline this critical process. From configuring cash flow forecasting to running financial statements, the platform empowers finance professionals to delve deep into financial data, derive meaningful insights, and make data-driven decisions. This journey encompasses a series of strategic steps, including configuring cash flow forecasting, refining prediction models, analyzing cash position, predicting customer payments, scrutinizing financial trends, detecting anomalies, analyzing budget to actuals, designing financial statements, running reports, and distributing financial insights. This holistic approach ensures that organizations not only have a clear understanding of their current financial health but also gain valuable foresight to navigate future financial landscapes effectively.

Reporting and analyzing the financials and cash flow within Dynamics 365 is a strategic process. Beginning with the configuration of cash flow forecasting, organizations can refine and improve prediction models to anticipate future financial scenarios. The platform facilitates real-time analysis of the cash position, enabling proactive liquidity management. Utilizing advanced prediction tools, Dynamics 365 helps forecast customer payments, optimize cash inflows, and support effective credit management. The system's analytical capabilities come into play to identify trends in financial data, while anomaly detection features help promptly address irregularities. With a focus on budget-to-actual analysis, Dynamics 365 enables comparisons that yield insights for strategic adjustments. The platform's versatility extends to the design and generation of comprehensive financial statements, providing accurate and timely reports. Throughout this process, Dynamics 365 empowers finance professionals to view, analyze, and distribute financial statements, ensuring a comprehensive approach to financial reporting and analysis that goes beyond compliance to enable proactive decision-making.

In this dynamic process, Dynamics 365 acts as a catalyst, transforming financial data into actionable insights. From configuring cash flow forecasting to dissecting individual transactions, the platform equips organizations to navigate the complexities of financial reporting and analysis with precision and agility. This journey not only ensures compliance with reporting standards but also empowers finance professionals to proactively shape the financial trajectory of their organizations. The reporting and analyzing configurations and business processes are typically left until later phases of a Dynamics 365 implementation to allow other configurations and data to be stabilized to ensure the reporting and testing is accurate.


## Audit financial transactions (90.70.005.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Record to report

### Create audit policies and rules in Dynamics 365 Finance (90.70.005.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

In Dynamics 365 Finance, organizations can establish audit policies and rules to monitor financial transactions and ensure compliance with internal controls and regulatory requirements. These policies allow administrators to define criteria for transaction review, set thresholds for exceptions, and automate the identification of potential violations. The system supports flexible configuration, enabling organizations to tailor audit rules to their unique business processes, risk profiles, and compliance needs. Audit policies can be applied across modules, ensuring consistent oversight and facilitating proactive risk management.

#### Create and configure a case grouping criterion in Dynamics 365 Finance (90.70.005.100.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Audit workbench
- Products: Finance
- Menu path: Audit workbench > Setup > Case grouping criteria
- Menu item: AuditPolicyCaseGroup
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Use the cached Case grouping criteria surface to create and configure a case grouping criterion in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `90.70.005.100.510.100` Update case grouping criterion — Perform the profile-supported objective "Update case grouping criterion" on the cached Case grouping criteria surface. Do not infer continuation beyond captured controls.
- `90.70.005.100.510.200` View case grouping criterion — Perform the profile-supported objective "View case grouping criterion" on the cached Case grouping criteria surface. Do not infer continuation beyond captured controls.
- `90.70.005.100.510.300` Delete case grouping criterion — Perform the profile-supported objective "Delete case grouping criterion" on the cached Case grouping criteria surface. Do not infer continuation beyond captured controls.

### Enable change logging for critical financial data in Dynamics 365 Finance (90.70.005.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Change logging in Dynamics 365 Finance provides a comprehensive audit trail for modifications to critical financial data. The system records details of changes, including the user, timestamp, original and updated values, and affected records. This functionality supports transparency, accountability, and compliance with regulatory standards such as SOX. Change logs can be configured for specific fields or tables, ensuring that sensitive data—such as GL accounts, vendor records, and financial postings—is continuously monitored.

### Manage audit violations in Dynamics 365 Finance (90.70.005.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Dynamics 365 Finance enables organizations to manage audit violations by automatically flagging transactions that breach established policies or controls. The system provides tools for reviewing, investigating, and resolving violations, including workflow-driven escalation and documentation of corrective actions. Audit violation management supports continuous improvement of internal controls and ensures that issues are addressed promptly and systematically.

### Perform financial audit in Dynamics 365 Finance (90.70.005.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Financial audits in Dynamics 365 Finance leverage system-generated records, change logs, and transaction histories to facilitate thorough examination of financial activities. Auditors can access detailed documentation, supporting evidence, and system controls to validate compliance and accuracy. The platform supports both internal and external audits, providing tools for sampling, exception analysis, and reporting.

### Use the Audit workbench to audit transactions in Dynamics 365 Finance (90.70.005.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

The Audit workbench in Dynamics 365 Finance provides a centralized interface for reviewing, analyzing, and managing audited transactions. Users can filter, sort, and investigate transactions based on audit criteria, facilitating efficient identification of anomalies and exceptions. The workbench supports documentation of findings, assignment of corrective actions, and tracking of resolution status.

#### Create a policy rule type in Dynamics 365 Finance (90.70.005.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Audit workbench
- Products: Finance
- Menu path: Audit workbench > Setup > Policy rule type
- Menu item: &mi=Display:AuditPolicyRuleType
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Open Policy rule type, invoke New, and invoke Save using only cached profile-captured actions. During discovery, ask how New, Delete, and Save should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of New, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.70.005.500.100.100` Create a policy rule type — Invoke only the captured New and Save controls and stop after Save.

### Use the Audit trail to audit transactions in Dynamics 365 Finance (90.70.005.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

The Audit trail feature in Dynamics 365 Finance automatically records all changes and activities related to financial transactions. This comprehensive log enables organizations to trace the lifecycle of transactions, identify responsible users, and ensure compliance with internal and external requirements. The audit trail supports both proactive monitoring and retrospective investigation.

### Manage electronic invoice lifecycle and status tracking with Invoicing 365 in Dynamics 365 Finance (90.70.005.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Inquiries and reports > Invoicing365; Accounts receivable > Inquiries and reports > Invoicing365 > Functions > Document > Get Status; Accounts receivable > Inquiries and reports > Invoicing365 > Functions > DocumentoXML > Export XML; Accounts receivable > Inquiries and reports > Invoicing365 > History > History > View history; Accounts receivable > Inquiries and reports > Invoicing365 > Send
- Menu item: &mi=AWI365GInvoicing; &mi=AWI365GInvoicingAWI365GHistoryMenu; &mi=AWI365GInvoicingBtnExportXML; &mi=AWI365GInvoicingMenu; &mi=AWI365GInvoicingMenuFormButtonControl; &mi=AWI365GInvoicingMenuFormButtonControlSend
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### Review electronic status history from invoices (90.70.005.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Inquiries and reports > Invoicing365 > History > History > View history
- Menu item: &mi=AWI365GInvoicingAWI365GHistoryMenu
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `90.70.005.700.100.100` Review the electronic status history from an invoice — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### Update electronic invoice status (90.70.005.700.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Inquiries and reports > Invoicing365 > Functions > Document > Get Status
- Menu item: &mi=AWI365GInvoicingMenuFormButtonControl
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `90.70.005.700.200.100` Update the status of an invoice — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### View electronic invoice XML file (90.70.005.700.300)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Inquiries and reports > Invoicing365; Accounts receivable > Inquiries and reports > Invoicing365 > Functions > DocumentoXML > Export XML
- Menu item: &mi=AWI365GInvoicingBtnExportXML; &mi=AWI365GInvoicingMenu
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `90.70.005.700.300.100` View an electronic invoice XML file — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.
- `90.70.005.700.300.200` Export an electronic invoice XML file — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### Send electronic invoice to PAC (90.70.005.700.400)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Inquiries and reports > Invoicing365 > Send
- Menu item: &mi=AWI365GInvoicingMenuFormButtonControlSend
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `90.70.005.700.400.100` Send and electronic invoice to a PAC — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

## Analyze costs (90.70.065.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Record to report

Cost analysis in Dynamics 365 finance and operations apps leverages integrated financial and operational data to provide insights into direct and indirect costs. Users can analyze costs by project, department, or account, using built-in reporting tools and Power BI dashboards. The system supports variance analysis, cost allocation, and reconciliation between job cost and general ledger accounts. Automated workflows can be set up for cost review and approval, and the platform enables proactive monitoring through real-time analytics.

### Use Excel for cost accounting analysis and reporting in Dynamics 365 Finance (90.70.065.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Using Excel for cost accounting analysis and reporting in Dynamics 365 Finance enables finance teams to extract, manipulate, and analyze cost data directly from the ERP system. Excel integration allows users to leverage familiar spreadsheet tools for ad hoc analysis, variance reporting, and custom calculations. Data can be refreshed from Dynamics 365 Finance, ensuring accuracy and timeliness. This approach supports flexible reporting, enabling users to build tailored cost models, pivot tables, and charts to support decision-making and financial oversight.

### Use Excel for cost accounting analysis and reporting in Dynamics 365 Business Central (90.70.065.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

### Use Power BI for cost accounting analysis and reporting in Dynamics 365 Finance (90.70.065.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Power BI integration with Dynamics 365 Finance provides advanced analytics and visualization capabilities for cost accounting. Users can build interactive dashboards, track key performance indicators, and perform real-time analysis of cost data. Power BI enables drill-down into cost centers, projects, and accounts, supporting proactive decision-making and trend analysis. The platform supports automated data refreshes, sharing of insights across teams, and integration with other Microsoft tools for comprehensive financial management.

### Use Power BI for cost accounting analysis and reporting in Dynamics 365 Business Central (90.70.065.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Power BI integration with Dynamics 365 Business Central offers similar analytics capabilities as with Dynamics 365 Finance, tailored for mid-market organizations. Users can visualize cost data, monitor performance, and create custom reports. The integration supports automated data refreshes, enabling timely insights into cost drivers and operational efficiency. Power BI dashboards can be shared across departments, supporting collaborative financial management.

### Use the cost control workspace to analyze cost accounting data in Dynamics 365 Finance (90.70.065.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

The cost control workspace in Dynamics 365 Finance provides a centralized view of cost accounting data, enabling users to monitor cost centers, budgets, and actuals. The workspace supports drill-down analysis, variance tracking, and real-time monitoring of financial performance. Users can configure alerts, review historical trends, and collaborate on cost management initiatives, ensuring effective oversight and control.

### Inquire on inventory costs in Dynamics 365 Finance (90.70.065.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Inventory cost inquiry in Dynamics 365 Finance allows users to review detailed cost information for inventory items, including purchase, production, and transfer costs. The system supports real-time queries, historical analysis, and drill-down into transactions. Users can assess cost trends, identify variances, and support inventory valuation and financial reporting.

### Inquire on inventory costs in Dynamics 365 Business Central (90.70.065.401)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

### Use the cost management workspace to analyze inventory costs in Dynamics 365 Finance (90.70.065.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

The cost management workspace in Dynamics 365 Finance provides tools for analyzing inventory costs, tracking cost flows, and monitoring valuation methods. Users can review cost breakdowns, assess the impact of transactions, and support inventory accounting and financial reporting. The workspace supports real-time analysis, variance tracking, and integration with other financial modules.

### Print inventory costing reports in Dynamics 365 Finance (90.70.065.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Printing inventory costing reports in Dynamics 365 Finance enables users to generate standardized reports for inventory valuation, cost analysis, and financial reporting. Reports can be customized to meet regulatory and business requirements, supporting audit, compliance, and management review. The system supports scheduled and ad hoc report generation, with options for exporting to PDF, Excel, or other formats.

### Print inventory costing reports in Dynamics 365 Business Central (90.70.065.601)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

### Review available financial resources in Dynamics 365 Finance (90.70.065.700)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

## Monitor budget to actuals (90.70.070.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Finance; Copilot Cowork; Microsoft 365 Copilot
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Record to report

Compare planned budgets against actual financial performance using the Financial reporter and the Budget control statistics inquiry, with variance analysis by dimension and period. Process type: Analytical.

### Use Financial reporter to monitor budget to actuals with Dynamics 365 Finance (90.70.070.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

The Financial Reporter in Dynamics 365 Finance enables organizations to monitor budget to actuals by providing robust, customizable financial reporting capabilities. Users can generate real-time financial statements, including profit and loss, balance sheet, and cash flow reports, with the ability to compare actual performance against budgeted figures. The tool supports multi-dimensional analysis, allowing finance teams to drill down into variances, filter by legal entity, department, or project, and export reports for further analysis. Financial Reporter is designed to facilitate compliance, auditability, and transparency, ensuring that all financial data is sourced directly from the general ledger and related subledgers within Dynamics 365 finance and operations apps.

#### Monitor budget to actuals using the Financial reporter in Dynamics 365 Finance (90.70.070.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Financial reports page, select the Actual vs Budget report definition and Generate a report version to compare actuals against budget from the general ledger.

Test cases:

- `90.70.070.100.100.100` View the financial report definitions — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.070.100.100.200` Generate the Actual vs Budget report — Test type: Generate. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### Use Financial reporter in Dynamics 365 Business Central (90.70.070.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Financial reporter

### Use the budget to actuals inquiry page in Dynamics 365 Finance (90.70.070.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Inquiries and reports > Budget control statistics
- Menu item: $mi=BudgetControlStatisticsByDimension
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

The Budget to Actuals Inquiry page in Dynamics 365 Finance provides users with an interactive interface to review budgeted amounts versus actual expenditures across various financial dimensions. This page allows for real-time inquiry into budget consumption, supports filtering by fiscal period, legal entity, department, and project, and enables users to identify variances and trends. The inquiry page is designed for operational finance users who require quick access to budget performance data without generating formal reports. It supports drill-down capabilities to transaction-level details, facilitating timely decision-making and corrective actions.

#### Monitor budget to actuals using the Budget control statistics inquiry in Dynamics 365 Finance (90.70.070.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Inquiries and reports > Budget control statistics
- Menu item: $mi=BudgetControlStatisticsByDimension
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Budget control statistics inquiry, filter by budget cycle and date range to review budget funds available, total revised budget, total actual expenditures, and percent used by dimension.

Test cases:

- `90.70.070.200.100.100` View budget control statistics — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.070.200.100.200` Filter the inquiry by budget cycle and date range — Test type: Filter. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.070.200.100.300` View reservations and expenditures by ledger account — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### Draft variance commentary for actuals versus plan with Finance for Cowork (90.70.070.300)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins

Finance teams use Copilot Cowork with the Finance for Cowork plugin to compare actuals with plan, forecast, or prior periods and draft concise commentary on the drivers of material variances. Analysts review and refine the commentary before it goes into management reports or business reviews.

### Analyze financial variances using the Finance agent in Microsoft 365 Copilot (90.70.070.400)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis
- References: https://learn.microsoft.com/copilot/finance/variance/variance-overview

Financial analysts use the Finance agent in Microsoft 365 Copilot to analyze variances in Excel workbooks on demand or as a recurring autonomous action. The agent highlights critical variances, key contributors, and trends, and produces an executive summary that helps explain performance against plan.

## Analyze financial statements (90.70.110.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Finance; Copilot Cowork
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Record to report

Prepare, generate, distribute, and analyze balance sheets, income statements, and cash flow statements using the Financial reporter, Business Performance Analytics, and anomaly detection. Process type: Analytical.

### Distribute financial statement by using Financial Reporter with Dynamics 365 Finance (90.70.110.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

In Microsoft Dynamics 365 Finance, distributing financial statements via Financial Reporter enables organizations to generate, format, and share core financial documents such as balance sheets, income statements, and cash flow statements. Financial Reporter provides flexible templates, customizable layouts, and automated scheduling for report generation. Users can filter by legal entity, period, or dimension, ensuring that stakeholders receive accurate, timely, and compliant financial information. The tool supports both internal and external distribution, including direct export to Excel, PDF, or integration with document management systems, facilitating audit readiness and regulatory compliance.

#### Distribute financial statements using the Financial reporter in Dynamics 365 Finance (90.70.110.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Financial reports page, select a financial statement definition (for example Balance Sheet), Generate a report version, then open the version to distribute it.

Test cases:

- `90.70.110.100.100.100` View the financial statement definitions — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.110.100.100.200` Generate a financial statement — Test type: Generate. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.110.100.100.300` Open the generated version to distribute — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### Distribute financial statement by using Financial Reporter in Dynamics 365 Business Central (90.70.110.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Distribute financial statement by using Financial Reporter

### Use Business Performance Analytics to analyze financial results in Dynamics 365 Finance (90.70.110.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Business performance analytics
- Menu item: $mi=(BPA workspace; token unverified)
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Business Performance Analytics in Dynamics 365 Finance empowers organizations to visualize, analyze, and interpret financial data using interactive dashboards and advanced analytics. Users can track KPIs, perform variance analysis, and drill down into transactional details across entities, periods, and dimensions. The solution integrates with Power BI for enhanced data modeling and real-time insights, supporting proactive decision-making and strategic planning. Analytics modules facilitate budget vs. actual comparisons, trend analysis, and forecasting, enabling finance teams to identify opportunities, risks, and performance drivers.

#### Analyze financial results using Business Performance Analytics in Dynamics 365 Finance (90.70.110.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Business performance analytics
- Menu item: $mi=(BPA workspace; token unverified)
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Open the Business Performance Analytics workspace and analyze financial statements and KPIs with variance and trend analysis.

Test cases:

- `90.70.110.200.100.100` View financial results in Business Performance Analytics — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### Detect anomalies and outliers in financial data in Dynamics 365 Finance (90.70.110.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial insights
- Menu item: $mi=(anomaly detection; token unverified)
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Dynamics 365 Finance offers anomaly and outlier detection capabilities to enhance financial control and integrity. Leveraging built-in analytics and AI, the system scans transactional data for unusual patterns, discrepancies, or exceptions that may indicate errors, fraud, or process breakdowns. Users can configure thresholds, rules, and alerts to automatically flag anomalies in journal entries, account balances, or cash flow movements. Integration with Power BI and advanced analytics tools enables visualization of outliers and root cause analysis, supporting timely remediation and continuous improvement.

#### Detect anomalies and outliers in financial data in Dynamics 365 Finance (90.70.110.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial insights
- Menu item: $mi=(anomaly detection; token unverified)
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Review anomaly and outlier detection output for journal entries, account balances, and cash flow movements.

Test cases:

- `90.70.110.300.100.100` View flagged financial anomalies — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### Prepare financial presentations with Accounting for Cowork (90.70.110.400)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins

Accountants use Copilot Cowork with the Accounting for Cowork plugin to turn financial statements and analysis into presentation-ready reporting, such as PowerPoint decks that summarize results and trends. The team reviews figures and narrative before the presentation is shared with leadership or other stakeholders.

## Audit financial results (90.70.120.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Finance; Copilot Cowork
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Record to report

Review finalized financial results and support internal and external audits using the Accounting source explorer, online trial balance, audit trail, main account statements, tax reports, and voucher inquiry. Process type: Analytical.

### Use the Accounting source explorer in Dynamics 365 Finance (90.70.120.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Accounting source explorer
- Menu item: $mi=AccountingSourceExplorer
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

The Accounting Source Explorer in Dynamics 365 Finance provides users with a comprehensive view of accounting entries and their origins. It enables finance professionals to trace transactions from their source documents through to their final postings in the general ledger. This tool supports audit and compliance activities by allowing users to drill down into transaction details, view supporting documentation, and validate the integrity of financial data. The explorer is designed to facilitate transparency and accountability in financial reporting, making it easier to investigate discrepancies and ensure accurate financial statements.

#### Audit financial results using the Accounting source explorer in Dynamics 365 Finance (90.70.120.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Accounting source explorer
- Menu item: $mi=AccountingSourceExplorer
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

On the Accounting source explorer, select a financial dimension set and apply advanced filtering, refresh the results, then drill to voucher transactions and source documents, and export the results.

Test cases:

- `90.70.120.100.100.100` View posted accounting entries — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.120.100.100.200` Drill to voucher transactions — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.120.100.100.300` View the source document — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.120.100.100.400` Export the explorer results — Test type: Export. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### Use the Audit trail in Dynamics 365 Finance (90.70.120.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Audit trail
- Menu item: $mi=(audit trail; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

The Audit Trail feature in Dynamics 365 Finance records all changes made to financial data, including who made the change, when it was made, and what was altered. This functionality is critical for maintaining compliance with regulatory requirements and internal policies. The audit trail supports both internal and external audits by providing a transparent record of all financial activities, ensuring that any modifications to data can be traced and validated.

#### Audit financial results using the Audit trail in Dynamics 365 Finance (90.70.120.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Audit trail
- Menu item: $mi=(audit trail; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Review the audit trail of changes to financial data to support internal and external audits.

Test cases:

- `90.70.120.200.100.100` View the financial audit trail — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### Print Main account statements in Dynamics 365 Finance (90.70.120.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Main account statements
- Menu item: $mi=(main account statements; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Printing Main Account Statements in Dynamics 365 Finance allows users to generate detailed reports of account balances and transactions over specified periods. These statements are essential for financial analysis, reconciliation, and external reporting. The feature supports customizable formats and can be tailored to meet the needs of various stakeholders, including auditors, controllers, and financial managers.

#### Audit financial results using Main account statements in Dynamics 365 Finance (90.70.120.300.010)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Main account statements
- Menu item: $mi=(main account statements; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-general-ledger; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-ledger-posting-report

Generate the Main account statement report for a period to review account balances and transactions.

Test cases:

- `90.70.120.300.010.100` Generate a Main account statement — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

#### Print LATAM Electronic Reporting ledger reports (90.70.120.300.100)

- Work item type: System process
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > LATAM > General ledger
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-general-ledger">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-general-ledger</a><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-ledger-posting-report">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-ledger-posting-report</a> </div>

This process defines the configuration and execution required to generate and print ledger reports for Latin America, including both Ledger Posting and General Ledger (LATAM) reports. It ensures that financial transactions recorded in the system are properly reported in compliance with local regulatory requirements, providing detailed visibility into journal postings, balances, and accounting movements for audit and statutory purposes.

Test cases:

- `90.70.120.300.100.100` Print a ledger report using Ledger Accounting LATAM model — This process defines the configuration and execution required to generate and print ledger reports for Latin America, including both Ledger Posting and General Ledger (LATAM) reports. It ensures that financial transactions recorded in the system are properly reported in compliance with local regulatory requirements, providing detailed visibility into journal postings, balances, and accounting movements for audit and statutory purposes.

### Print Main account statements in Dynamics 365 Business Central (90.70.120.301)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Print Main account statements

### Print tax reports in Dynamics 365 Finance (90.70.120.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Inquiries and reports > Sales tax reports
- Menu item: $mi=(tax reports; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

The Print Tax Reports functionality in Dynamics 365 Finance enables organizations to generate tax-related documents required for compliance with local, state, and federal regulations. These reports can include sales tax, VAT, and other statutory filings. The system supports automated calculations, report generation, and electronic filing, streamlining the tax reporting process and reducing manual effort.

#### Audit financial results using tax reports in Dynamics 365 Finance (90.70.120.400.010)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Inquiries and reports > Sales tax reports
- Menu item: $mi=(tax reports; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-vat-book

Generate tax reports (sales tax, VAT, statutory filings) for a settlement period for compliance and audit.

Test cases:

- `90.70.120.400.010.100` Generate a tax report — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

#### Print LATAM Electronic Reporting tax reports (90.70.120.400.100)

- Work item type: System process
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Inquiries and reports > LATAM > Tax reporting
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-vat-book">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-vat-book</a> </div>

This process enables the setup and management of VAT books for sales and purchases in LATAM countries. It supports the recording and tracking of transactional tax data—such as dates, customer/vendor details, and tax amounts—ensuring accurate VAT reporting and compliance with local regulatory requirements.

Test cases:

- `90.70.120.400.100.100` Print a tax report using LTM tax report model — This process enables the setup and management of VAT books for sales and purchases in LATAM countries. It supports the recording and tracking of transactional tax data—such as dates, customer/vendor details, and tax amounts—ensuring accurate VAT reporting and compliance with local regulatory requirements.

#### Dutch electronic tax declaration parameters (90.70.120.400.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `90.70.120.400.110.100` Typed Read: Proposed ElectronicTaxDeclarationParameters read — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-dutch-electronic-tax-declaration-parameters version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Dutch electronic tax declaration parameters in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55698v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55698v0 ---  # Dutch electronic tax declaration parameters  ## Description  Dutch electronic tax declaration parameters defines the settings that govern Tax behavior for the selected organization. Implementation teams use dutch electronic tax declaration parameters when establishing the module so defaults, controls, integrations, and processing choices follow the approved operating model.  Before configuration, identify the business owners for the affected policies and confirm prerequisite master data, security roles, related setup, and external services where applicable. Review the available setting groups as one design because choices can interact across transactions, automation, reporting, and exception handling. Document organization-specific decisions and avoid enabling options whose operational ownership or downstream impact is not understood.  Validate dutch electronic tax declaration parameters with representative Tax scenarios that exercise the settings being enabled, including expected exceptions and any scheduled or integrated processing. Confirm that users receive the intended defaults and controls and that related records, documents, or reports remain consistent. Regression-test affected scenarios whenever the settings change.  ## Execution contract  Menu path: `Tax > Setup > Foreign trade > Dutch electronic tax declaration parameters` Menu item: `&mi=Display:TaxEvatParameters_MultipleTax`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Approved company and independently verified existing Int ID. - Exact explicit subset of approved nonsecret configuration changes; do not collect contact details or endpoints merely to author the procedure. - Explicit approved BPL/NT or NoYes choices if requested; do not default from numeric 0. - If FormatMapping is requested, independently supplied verified Long and a reviewed mapping contract; do not cast a display name. - Timeout semantics and endpoint/certificate governance must come from the approved design, not invented metadata defaults.  ## Exact nonsecret typed contract  ```json { "Name": "ElectronicTaxDeclarationParameter", "EntityAotName": "ElectronicTaxDeclarationParameterEntity", "RootTableIsGlobal": false, "RootTableId": 17669, "Keys": { "Primary": [ "dataAreaId", "ID" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "ID": { "Type": "Int", "Label": "ID", "IsReadOnly": true }, "DigipoortStatusURL": { "Type": "String", "Label": "Digipoort Status URL", "MaxLength": 255 }, "ContactInitials": { "Type": "String", "Label": "Contact initials", "MaxLength": 10 }, "TimeOut": { "Type": "Int", "Label": "Time out" }, "VATContactType": { "Type": "Enum", "Label": "VAT contact type", "EnumType": "ContactPersonType", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "Company": { "Type": "String", "Label": "Company", "IsReadOnly": true, "MaxLength": 4 }, "ICPContactType": { "Type": "Enum", "Label": "ICP contact type", "EnumType": "ContactPersonType", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "FiscalGroup": { "Type": "String", "Label": "Fiscal group", "MaxLength": 20 }, "AuthorizationAddress": { "Type": "String", "Label": "Authorization Address", "MaxLength": 255 }, "Name": { "Type": "String", "Label": "Name", "MaxLength": 60 }, "ContactId": { "Type": "String", "Label": "Contact ID", "MaxLength": 30 }, "ContactPrefix": { "Type": "String", "Label": "Contact prefix", "MaxLength": 10 }, "FormatMapping": { "Type": "Long", "Label": "Format mapping" }, "Telephone": { "Type": "String", "Label": "Telephone", "MaxLength": 20 }, "CompanyPartOfFiscalGroup": { "Type": "Enum", "Label": "Company part of fiscal group", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "DigipoortDeliveryURL": { "Type": "String", "Label": "Digipoort Delivery URL", "MaxLength": 255 } }, "Relationships": {}, "Enums": { "ContactPersonType": { "Values": { "BPL": 0, "NT": 1 } }, "NoYes": { "Values": { "No": 0, "Yes": 1 } } }, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "ElectronicTaxDeclarationParameters", "aot": "ElectronicTaxDeclarationParameterEntity", "companySpecificKey": [ "dataAreaId", "ID" ], "status": "Disabled proposed exact-key Read/non-key Update only. Retained NL/DK annotations remain relevant; fresh metadata is not proof of company eligibility or MultipleTax UI equivalence.", "fields": { "ID": "Read-only Int with no IsEditableOnCreate true. Do not propose Create by supplying an arbitrary ID or defaulting to 0/1.", "Company": "Read-only String4, distinct from dataAreaId key.", "DigipoortStatusURL": "String255.", "DigipoortDeliveryURL": "String255.", "AuthorizationAddress": "String255.", "TimeOut": "Int; units and valid numeric range not established in this metadata.", "ContactInitials": "String10.", "ContactPrefix": "String10.", "ContactId": "String30.", "Name": "String60.", "Telephone": "String20.", "FiscalGroup": "String20.", "VATContactType": "ContactPersonType BPL0/NT1.", "ICPContactType": "ContactPersonType BPL0/NT1.", "CompanyPartOfFiscalGroup": "NoYes No0/Yes1.", "FormatMapping": "Long; no resolver or relationship returned." }, "requiredInputs": [ "Approved company and independently verified existing Int ID.", "Exact explicit subset of approved nonsecret configuration changes; do not collect contact details or endpoints merely to author the procedure.", "Explicit approved BPL/NT or NoYes choices if requested; do not default from numeric 0.", "If FormatMapping is requested, independently supplied verified Long and a reviewed mapping contract; do not cast a display name.", "Timeout semantics and endpoint/certificate governance must come from the approved design, not invented metadata defaults." ], "read": "Apply exact-company/ID Read, returning only requested nonsecret parameters. Do not export certificate contents, authentication values or unnecessary contact data.", "update": "Keep ID, Company and dataAreaId unchanged. Propose only requested reviewed nonsecret fields, preserving omitted fields distinctly from false/0/empty. Reject unreviewed clears or a broad replace. Read back the same ID after future authorized narrow update.", "excluded": "No Create/Delete, certificate/secret upload, endpoint connection test, Digipoort communication, declaration generation/submission or retry.", "expectedOutcome": "The intended existing parameter identity and approved nonsecret settings are compared precisely, with other settings and all secrets unchanged." } ```  ## Operation procedures  ### Proposed ElectronicTaxDeclarationParameters read  Operation key: `source:d6689987c55698v0:typed-read`  Expected result: The intended existing parameter identity and approved nonsecret settings are compared precisely, with other settings and all secrets unchanged. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply exact-company/ID Read, returning only requested nonsecret parameters. Do not export certificate contents, authentication values or unnecessary contact data. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed ElectronicTaxDeclarationParameters update  Operation key: `source:d6689987c55698v0:typed-update`  Expected result: The intended existing parameter identity and approved nonsecret settings are compared precisely, with other settings and all secrets unchanged. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep ID, Company and dataAreaId unchanged. Propose only requested reviewed nonsecret fields, preserving omitted fields distinctly from false/0/empty. Reject unreviewed clears or a broad replace. Read back the same ID after future authorized narrow update. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Exact localized UI/source binding and canonical ownership remain unproven. - Public-write semantics, timeout units, FormatMapping resolver and secret-handling policy are not inferred from metadata.  No Create/Delete, certificate/secret upload, endpoint connection test, Digipoort communication, declaration generation/submission or retry.  Use the fresh exact identity/key/company/projection contract and field validation in case 90.70.120.400.110.120 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `90.70.120.400.110.110` Prepare: Proposed ElectronicTaxDeclarationParameters update — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-dutch-electronic-tax-declaration-parameters version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Dutch electronic tax declaration parameters in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55698v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55698v0 ---  # Dutch electronic tax declaration parameters  ## Description  Dutch electronic tax declaration parameters defines the settings that govern Tax behavior for the selected organization. Implementation teams use dutch electronic tax declaration parameters when establishing the module so defaults, controls, integrations, and processing choices follow the approved operating model.  Before configuration, identify the business owners for the affected policies and confirm prerequisite master data, security roles, related setup, and external services where applicable. Review the available setting groups as one design because choices can interact across transactions, automation, reporting, and exception handling. Document organization-specific decisions and avoid enabling options whose operational ownership or downstream impact is not understood.  Validate dutch electronic tax declaration parameters with representative Tax scenarios that exercise the settings being enabled, including expected exceptions and any scheduled or integrated processing. Confirm that users receive the intended defaults and controls and that related records, documents, or reports remain consistent. Regression-test affected scenarios whenever the settings change.  ## Execution contract  Menu path: `Tax > Setup > Foreign trade > Dutch electronic tax declaration parameters` Menu item: `&mi=Display:TaxEvatParameters_MultipleTax`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Approved company and independently verified existing Int ID. - Exact explicit subset of approved nonsecret configuration changes; do not collect contact details or endpoints merely to author the procedure. - Explicit approved BPL/NT or NoYes choices if requested; do not default from numeric 0. - If FormatMapping is requested, independently supplied verified Long and a reviewed mapping contract; do not cast a display name. - Timeout semantics and endpoint/certificate governance must come from the approved design, not invented metadata defaults.  ## Exact nonsecret typed contract  ```json { "Name": "ElectronicTaxDeclarationParameter", "EntityAotName": "ElectronicTaxDeclarationParameterEntity", "RootTableIsGlobal": false, "RootTableId": 17669, "Keys": { "Primary": [ "dataAreaId", "ID" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "ID": { "Type": "Int", "Label": "ID", "IsReadOnly": true }, "DigipoortStatusURL": { "Type": "String", "Label": "Digipoort Status URL", "MaxLength": 255 }, "ContactInitials": { "Type": "String", "Label": "Contact initials", "MaxLength": 10 }, "TimeOut": { "Type": "Int", "Label": "Time out" }, "VATContactType": { "Type": "Enum", "Label": "VAT contact type", "EnumType": "ContactPersonType", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "Company": { "Type": "String", "Label": "Company", "IsReadOnly": true, "MaxLength": 4 }, "ICPContactType": { "Type": "Enum", "Label": "ICP contact type", "EnumType": "ContactPersonType", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "FiscalGroup": { "Type": "String", "Label": "Fiscal group", "MaxLength": 20 }, "AuthorizationAddress": { "Type": "String", "Label": "Authorization Address", "MaxLength": 255 }, "Name": { "Type": "String", "Label": "Name", "MaxLength": 60 }, "ContactId": { "Type": "String", "Label": "Contact ID", "MaxLength": 30 }, "ContactPrefix": { "Type": "String", "Label": "Contact prefix", "MaxLength": 10 }, "FormatMapping": { "Type": "Long", "Label": "Format mapping" }, "Telephone": { "Type": "String", "Label": "Telephone", "MaxLength": 20 }, "CompanyPartOfFiscalGroup": { "Type": "Enum", "Label": "Company part of fiscal group", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "DigipoortDeliveryURL": { "Type": "String", "Label": "Digipoort Delivery URL", "MaxLength": 255 } }, "Relationships": {}, "Enums": { "ContactPersonType": { "Values": { "BPL": 0, "NT": 1 } }, "NoYes": { "Values": { "No": 0, "Yes": 1 } } }, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "ElectronicTaxDeclarationParameters", "aot": "ElectronicTaxDeclarationParameterEntity", "companySpecificKey": [ "dataAreaId", "ID" ], "status": "Disabled proposed exact-key Read/non-key Update only. Retained NL/DK annotations remain relevant; fresh metadata is not proof of company eligibility or MultipleTax UI equivalence.", "fields": { "ID": "Read-only Int with no IsEditableOnCreate true. Do not propose Create by supplying an arbitrary ID or defaulting to 0/1.", "Company": "Read-only String4, distinct from dataAreaId key.", "DigipoortStatusURL": "String255.", "DigipoortDeliveryURL": "String255.", "AuthorizationAddress": "String255.", "TimeOut": "Int; units and valid numeric range not established in this metadata.", "ContactInitials": "String10.", "ContactPrefix": "String10.", "ContactId": "String30.", "Name": "String60.", "Telephone": "String20.", "FiscalGroup": "String20.", "VATContactType": "ContactPersonType BPL0/NT1.", "ICPContactType": "ContactPersonType BPL0/NT1.", "CompanyPartOfFiscalGroup": "NoYes No0/Yes1.", "FormatMapping": "Long; no resolver or relationship returned." }, "requiredInputs": [ "Approved company and independently verified existing Int ID.", "Exact explicit subset of approved nonsecret configuration changes; do not collect contact details or endpoints merely to author the procedure.", "Explicit approved BPL/NT or NoYes choices if requested; do not default from numeric 0.", "If FormatMapping is requested, independently supplied verified Long and a reviewed mapping contract; do not cast a display name.", "Timeout semantics and endpoint/certificate governance must come from the approved design, not invented metadata defaults." ], "read": "Apply exact-company/ID Read, returning only requested nonsecret parameters. Do not export certificate contents, authentication values or unnecessary contact data.", "update": "Keep ID, Company and dataAreaId unchanged. Propose only requested reviewed nonsecret fields, preserving omitted fields distinctly from false/0/empty. Reject unreviewed clears or a broad replace. Read back the same ID after future authorized narrow update.", "excluded": "No Create/Delete, certificate/secret upload, endpoint connection test, Digipoort communication, declaration generation/submission or retry.", "expectedOutcome": "The intended existing parameter identity and approved nonsecret settings are compared precisely, with other settings and all secrets unchanged." } ```  ## Operation procedures  ### Proposed ElectronicTaxDeclarationParameters read  Operation key: `source:d6689987c55698v0:typed-read`  Expected result: The intended existing parameter identity and approved nonsecret settings are compared precisely, with other settings and all secrets unchanged. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply exact-company/ID Read, returning only requested nonsecret parameters. Do not export certificate contents, authentication values or unnecessary contact data. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed ElectronicTaxDeclarationParameters update  Operation key: `source:d6689987c55698v0:typed-update`  Expected result: The intended existing parameter identity and approved nonsecret settings are compared precisely, with other settings and all secrets unchanged. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep ID, Company and dataAreaId unchanged. Propose only requested reviewed nonsecret fields, preserving omitted fields distinctly from false/0/empty. Reject unreviewed clears or a broad replace. Read back the same ID after future authorized narrow update. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Exact localized UI/source binding and canonical ownership remain unproven. - Public-write semantics, timeout units, FormatMapping resolver and secret-handling policy are not inferred from metadata.  No Create/Delete, certificate/secret upload, endpoint connection test, Digipoort communication, declaration generation/submission or retry.
- `90.70.120.400.110.120` Validate typed input metadata for ElectronicTaxDeclarationParameters — Prepare only explicitly requested values; schema validation does not dispatch a query or a business write.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "ElectronicTaxDeclarationParameters", "entityName": "ElectronicTaxDeclarationParameter", "aotName": "ElectronicTaxDeclarationParameterEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 17669, "observedCompany": "CCUS", "requiredFields": [], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "ID" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "ID": { "Type": "Int", "Label": "ID", "IsReadOnly": true } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "ID", "input": "@ID", "constraintSource": "fieldContract.fields.ID.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "ID", "DigipoortStatusURL", "ContactInitials", "TimeOut", "VATContactType", "Company", "ICPContactType", "FiscalGroup", "AuthorizationAddress", "Name", "ContactId", "ContactPrefix", "FormatMapping", "Telephone", "CompanyPartOfFiscalGroup", "DigipoortDeliveryURL" ], "excludedSecretFields": [ "CACertificate", "AuthCertificate" ], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.ID AS [ID], e.DigipoortStatusURL AS [DigipoortStatusURL], e.ContactInitials AS [ContactInitials], e.TimeOut AS [TimeOut], e.VATContactType AS [VATContactType], e.Company AS [Company], e.ICPContactType AS [ICPContactType], e.FiscalGroup AS [FiscalGroup], e.AuthorizationAddress AS [AuthorizationAddress], e.Name AS [Name], e.ContactId AS [ContactId], e.ContactPrefix AS [ContactPrefix], e.FormatMapping AS [FormatMapping], e.Telephone AS [Telephone], e.CompanyPartOfFiscalGroup AS [CompanyPartOfFiscalGroup], e.DigipoortDeliveryURL AS [DigipoortDeliveryURL] FROM ElectronicTaxDeclarationParameters e WHERE e.ID = @ID", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Approved dataAreaId and independently obtained read-only ID Int, never RootTableId, zero or first-row selection.", "Exact nonsecret requested parameter changes; independently resolved FormatMapping Long if requested.", "Secure certificate workflow outside Skill/log/artifact payloads; do not copy AuthCertificate/CACertificate values.", "Reviewed current public-write/source binding, singleton impact and parameter-owner authority. No Create/delete." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "ID" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Dutch electronic tax error messages (90.70.120.400.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `90.70.120.400.120.100` Typed Read: Proposed TaxErrorMessages read — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-dutch-electronic-tax-error-messages version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Dutch electronic tax error messages in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55699v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55699v0 ---  # Dutch electronic tax error messages  ## Description  Dutch electronic tax error messages defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure dutch electronic tax error messages when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate dutch electronic tax error messages by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Setup > Foreign trade > Dutch electronic tax error messages` Menu item: `&mi=Display:TaxEvatError_MultipleTax`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Caller-approved company and exact ErrorId string, preserving leading zeros and spelling. - Explicit requested diagnostic fields and optional exact expected typed values for comparison. - Separate reviewed localized source binding before any API dispatch.  ## Exact nonsecret typed contract  ```json { "Name": "TaxErrorMessage", "EntityAotName": "ElectronicTaxErrorMessageEntity", "RootTableIsGlobal": false, "RootTableId": 10461, "Keys": { "Primary": [ "dataAreaId", "ErrorId" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "ErrorId": { "Type": "String", "Label": "Error ID", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 20 }, "ErrorText": { "Type": "String", "Label": "Error text", "MaxLength": 80 }, "ErrorType": { "Type": "Enum", "Label": "Error type", "EnumType": "TaxErrorType", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "DPErrorCode": { "Type": "String", "Label": "Error code", "MaxLength": 20 }, "ErrorCode": { "Type": "Int", "Label": "Error code" }, "Company": { "Type": "String", "Label": "Company", "IsReadOnly": true, "MaxLength": 4 } }, "Relationships": {}, "Enums": { "TaxErrorType": { "Values": { "GeneralError": 1, "XMLError": 2, "DataError": 3, "None": 0 } } }, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "TaxErrorMessages", "aot": "ElectronicTaxErrorMessageEntity", "companySpecificKey": [ "dataAreaId", "ErrorId" ], "status": "Detailed disabled proposed keyed Read only. Blank accepted description does not establish a legitimate error-catalog mutation requirement; metadata edit flags alone cannot turn possible diagnostic history into configuration CRUD.", "fields": { "ErrorId": "Required String20; API create-only and key.", "ErrorText": "String80.", "ErrorType": "TaxErrorType None0/GeneralError1/XMLError2/DataError3.", "DPErrorCode": "String20, labelled Error code.", "ErrorCode": "Int, also labelled Error code; never parse DPErrorCode into this field or choose by label alone.", "Company": "Read-only String4, not the dataAreaId key." }, "requiredInputs": [ "Caller-approved company and exact ErrorId string, preserving leading zeros and spelling.", "Explicit requested diagnostic fields and optional exact expected typed values for comparison.", "Separate reviewed localized source binding before any API dispatch." ], "read": [ "After exact metadata and future authorization, filter dataAreaId and ErrorId; do not search by the ambiguous Error code label or substitute DPErrorCode/ErrorCode for the key.", "Return ErrorId and requested ErrorText/ErrorType/DPErrorCode/ErrorCode with their distinct names and types.", "Compare to supplied expectations and report missing/ambiguous identity without inserting a replacement, clearing an error or retrying a transmission." ], "excluded": "No Create/Update/Delete, acknowledgement, message processing, retransmission, declaration submission, endpoint test or secret access.", "expectedOutcome": "The exact error identity and diagnostic details are readable/comparable without modifying error history or implying a successful tax transmission." } ```  ## Operation procedures  ### Proposed TaxErrorMessages read  Operation key: `source:d6689987c55699v0:typed-read`  Expected result: The exact error identity and diagnostic details are readable/comparable without modifying error history or implying a successful tax transmission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. After exact metadata and future authorization, filter dataAreaId and ErrorId; do not search by the ambiguous Error code label or substitute DPErrorCode/ErrorCode for the key. - 8. Return ErrorId and requested ErrorText/ErrorType/DPErrorCode/ErrorCode with their distinct names and types. - 9. Compare to supplied expectations and report missing/ambiguous identity without inserting a replacement, clearing an error or retrying a transmission. - 10. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Actual UI and NL/DK route binding remain separate source holds. - Catalog ownership and whether this surface is reference data versus diagnostic history remain unproven; do not invent mutating intent.  No Create/Update/Delete, acknowledgement, message processing, retransmission, declaration submission, endpoint test or secret access.  Use the fresh exact identity/key/company/projection contract and field validation in case 90.70.120.400.120.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `90.70.120.400.120.110` Validate typed input metadata for TaxErrorMessages — Prepare only explicitly requested values; schema validation does not dispatch a query or a business write.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "TaxErrorMessages", "entityName": "TaxErrorMessage", "aotName": "ElectronicTaxErrorMessageEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 10461, "observedCompany": "CCUS", "requiredFields": [ "ErrorId" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "ErrorId" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "ErrorId": { "Type": "String", "Label": "Error ID", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 20 } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "ErrorId", "input": "@ErrorId", "constraintSource": "fieldContract.fields.ErrorId.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "ErrorId", "ErrorText", "ErrorType", "DPErrorCode", "ErrorCode", "Company" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.ErrorId AS [ErrorId], e.ErrorText AS [ErrorText], e.ErrorType AS [ErrorType], e.DPErrorCode AS [DPErrorCode], e.ErrorCode AS [ErrorCode], e.Company AS [Company] FROM TaxErrorMessages e WHERE e.ErrorId = @ErrorId", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": false, "enabled": false, "essentialMissingInputs": [ "No mutation candidate: diagnostic read only; dataAreaId and ErrorId required for any separately authorized exact read.", "Error messages are not to be edited/deleted to repair declarations or clear processing errors." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "ErrorId" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "ErrorId" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Special movements for Intrastat (90.70.120.400.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `90.70.120.400.130.100` Typed Read: Proposed IntrastatSpecialMovements read — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-special-movements version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Special movements for Intrastat in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55701v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55701v0 ---  # Special movements for Intrastat  ## Description  Special movements defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure special movements when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate special movements by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Setup > Foreign trade > Special movements` Menu item: `&mi=Display:IntrastatSpecMove_CZ`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Explicit approved company, Read/Create/Update and exact special-movement string. - For Create or a description change, the exact approved description; empty versus omitted must be explicit. - Reviewed localized source-to-entity binding and public-write contract before enabling transport.  ## Exact nonsecret typed contract  ```json { "Name": "IntrastatSpecialMovement", "EntityAotName": "IntrastatSpecialMovementEntity", "RootTableIsGlobal": false, "RootTableId": 29877, "Keys": { "Primary": [ "dataAreaId", "SpecialMovement" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "SpecialMovement": { "Type": "String", "Label": "Special movement", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 2 }, "Description": { "Type": "String", "Label": "Description", "MaxLength": 60 } }, "Relationships": {}, "Enums": {}, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "IntrastatSpecialMovements", "aot": "IntrastatSpecialMovementEntity", "companySpecificKey": [ "dataAreaId", "SpecialMovement" ], "status": "Detailed disabled proposed Read/Create/non-key Update. Retain the cached CZ localization and unverified exact UI binding; no alternate-country switch.", "fields": { "SpecialMovement": "Required String2; API create-only and key. Preserve leading zeros; no numeric parsing.", "Description": "String60." }, "requiredInputs": [ "Explicit approved company, Read/Create/Update and exact special-movement string.", "For Create or a description change, the exact approved description; empty versus omitted must be explicit.", "Reviewed localized source-to-entity binding and public-write contract before enabling transport." ], "read": "Apply exact-two-key Read; compare the exact code and requested description, without generating an Intrastat record or report.", "create": "Propose approved SpecialMovement and Description in the explicit company only after an exact-key absence/conflict check and reviewed create contract; never derive a code or description from another country.", "update": "Keep company/code unchanged and change only requested Description. Reopen/read back the same exact code after future separately authorized execution; identity changes are not automatic Delete/Create.", "expectedOutcome": "The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission." } ```  ## Operation procedures  ### Proposed IntrastatSpecialMovements read  Operation key: `source:d6689987c55701v0:typed-read`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply exact-two-key Read; compare the exact code and requested description, without generating an Intrastat record or report. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed IntrastatSpecialMovements create  Operation key: `source:d6689987c55701v0:typed-create`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Propose approved SpecialMovement and Description in the explicit company only after an exact-key absence/conflict check and reviewed create contract; never derive a code or description from another country. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed IntrastatSpecialMovements update  Operation key: `source:d6689987c55701v0:typed-update`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep company/code unchanged and change only requested Description. Reopen/read back the same exact code after future separately authorized execution; identity changes are not automatic Delete/Create. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Exact _CZ UI/source binding and canonical owner/L5-L7 remain unproven. - API public-write/localization/permission/transport gates remain, not a runtime test or live fixture prerequisite for authoring.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.  Use the fresh exact identity/key/company/projection contract and field validation in case 90.70.120.400.130.130 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `90.70.120.400.130.110` Prepare: Proposed IntrastatSpecialMovements create — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-special-movements version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Special movements for Intrastat in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55701v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55701v0 ---  # Special movements for Intrastat  ## Description  Special movements defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure special movements when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate special movements by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Setup > Foreign trade > Special movements` Menu item: `&mi=Display:IntrastatSpecMove_CZ`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Explicit approved company, Read/Create/Update and exact special-movement string. - For Create or a description change, the exact approved description; empty versus omitted must be explicit. - Reviewed localized source-to-entity binding and public-write contract before enabling transport.  ## Exact nonsecret typed contract  ```json { "Name": "IntrastatSpecialMovement", "EntityAotName": "IntrastatSpecialMovementEntity", "RootTableIsGlobal": false, "RootTableId": 29877, "Keys": { "Primary": [ "dataAreaId", "SpecialMovement" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "SpecialMovement": { "Type": "String", "Label": "Special movement", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 2 }, "Description": { "Type": "String", "Label": "Description", "MaxLength": 60 } }, "Relationships": {}, "Enums": {}, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "IntrastatSpecialMovements", "aot": "IntrastatSpecialMovementEntity", "companySpecificKey": [ "dataAreaId", "SpecialMovement" ], "status": "Detailed disabled proposed Read/Create/non-key Update. Retain the cached CZ localization and unverified exact UI binding; no alternate-country switch.", "fields": { "SpecialMovement": "Required String2; API create-only and key. Preserve leading zeros; no numeric parsing.", "Description": "String60." }, "requiredInputs": [ "Explicit approved company, Read/Create/Update and exact special-movement string.", "For Create or a description change, the exact approved description; empty versus omitted must be explicit.", "Reviewed localized source-to-entity binding and public-write contract before enabling transport." ], "read": "Apply exact-two-key Read; compare the exact code and requested description, without generating an Intrastat record or report.", "create": "Propose approved SpecialMovement and Description in the explicit company only after an exact-key absence/conflict check and reviewed create contract; never derive a code or description from another country.", "update": "Keep company/code unchanged and change only requested Description. Reopen/read back the same exact code after future separately authorized execution; identity changes are not automatic Delete/Create.", "expectedOutcome": "The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission." } ```  ## Operation procedures  ### Proposed IntrastatSpecialMovements read  Operation key: `source:d6689987c55701v0:typed-read`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply exact-two-key Read; compare the exact code and requested description, without generating an Intrastat record or report. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed IntrastatSpecialMovements create  Operation key: `source:d6689987c55701v0:typed-create`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Propose approved SpecialMovement and Description in the explicit company only after an exact-key absence/conflict check and reviewed create contract; never derive a code or description from another country. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed IntrastatSpecialMovements update  Operation key: `source:d6689987c55701v0:typed-update`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep company/code unchanged and change only requested Description. Reopen/read back the same exact code after future separately authorized execution; identity changes are not automatic Delete/Create. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Exact _CZ UI/source binding and canonical owner/L5-L7 remain unproven. - API public-write/localization/permission/transport gates remain, not a runtime test or live fixture prerequisite for authoring.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.
- `90.70.120.400.130.120` Prepare: Proposed IntrastatSpecialMovements update — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-special-movements version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Special movements for Intrastat in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55701v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55701v0 ---  # Special movements for Intrastat  ## Description  Special movements defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure special movements when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate special movements by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Setup > Foreign trade > Special movements` Menu item: `&mi=Display:IntrastatSpecMove_CZ`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Explicit approved company, Read/Create/Update and exact special-movement string. - For Create or a description change, the exact approved description; empty versus omitted must be explicit. - Reviewed localized source-to-entity binding and public-write contract before enabling transport.  ## Exact nonsecret typed contract  ```json { "Name": "IntrastatSpecialMovement", "EntityAotName": "IntrastatSpecialMovementEntity", "RootTableIsGlobal": false, "RootTableId": 29877, "Keys": { "Primary": [ "dataAreaId", "SpecialMovement" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "SpecialMovement": { "Type": "String", "Label": "Special movement", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 2 }, "Description": { "Type": "String", "Label": "Description", "MaxLength": 60 } }, "Relationships": {}, "Enums": {}, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "IntrastatSpecialMovements", "aot": "IntrastatSpecialMovementEntity", "companySpecificKey": [ "dataAreaId", "SpecialMovement" ], "status": "Detailed disabled proposed Read/Create/non-key Update. Retain the cached CZ localization and unverified exact UI binding; no alternate-country switch.", "fields": { "SpecialMovement": "Required String2; API create-only and key. Preserve leading zeros; no numeric parsing.", "Description": "String60." }, "requiredInputs": [ "Explicit approved company, Read/Create/Update and exact special-movement string.", "For Create or a description change, the exact approved description; empty versus omitted must be explicit.", "Reviewed localized source-to-entity binding and public-write contract before enabling transport." ], "read": "Apply exact-two-key Read; compare the exact code and requested description, without generating an Intrastat record or report.", "create": "Propose approved SpecialMovement and Description in the explicit company only after an exact-key absence/conflict check and reviewed create contract; never derive a code or description from another country.", "update": "Keep company/code unchanged and change only requested Description. Reopen/read back the same exact code after future separately authorized execution; identity changes are not automatic Delete/Create.", "expectedOutcome": "The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission." } ```  ## Operation procedures  ### Proposed IntrastatSpecialMovements read  Operation key: `source:d6689987c55701v0:typed-read`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply exact-two-key Read; compare the exact code and requested description, without generating an Intrastat record or report. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed IntrastatSpecialMovements create  Operation key: `source:d6689987c55701v0:typed-create`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Propose approved SpecialMovement and Description in the explicit company only after an exact-key absence/conflict check and reviewed create contract; never derive a code or description from another country. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed IntrastatSpecialMovements update  Operation key: `source:d6689987c55701v0:typed-update`  Expected result: The exact short movement code and description are maintained as a definition without Intrastat transfer, declaration generation or submission. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep company/code unchanged and change only requested Description. Reopen/read back the same exact code after future separately authorized execution; identity changes are not automatic Delete/Create. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Exact _CZ UI/source binding and canonical owner/L5-L7 remain unproven. - API public-write/localization/permission/transport gates remain, not a runtime test or live fixture prerequisite for authoring.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.
- `90.70.120.400.130.130` Validate typed input metadata for IntrastatSpecialMovements — Prepare only explicitly requested values; schema validation does not dispatch a query or a business write.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "IntrastatSpecialMovements", "entityName": "IntrastatSpecialMovement", "aotName": "IntrastatSpecialMovementEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 29877, "observedCompany": "CCUS", "requiredFields": [ "SpecialMovement" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "SpecialMovement" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "SpecialMovement": { "Type": "String", "Label": "Special movement", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 2 } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "SpecialMovement", "input": "@SpecialMovement", "constraintSource": "fieldContract.fields.SpecialMovement.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "SpecialMovement", "Description" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.SpecialMovement AS [SpecialMovement], e.Description AS [Description] FROM IntrastatSpecialMovements e WHERE e.SpecialMovement = @SpecialMovement", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Approved dataAreaId and SpecialMovement (String max2), requested Description (max60).", "Localization and current public-write/source binding; no Intrastat generation or submission." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "SpecialMovement" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "SpecialMovement" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Maintain TaxYearlyComSetup_IT (90.70.120.400.140)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: TaxYearlyComSetup_IT
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Inspect Italian yearly-tax report field definitions, not an annual declaration instance, VAT submission, generic fiscal-book record or tax-calculation execution.

Read only in explicitly supplied Italian company/reporting context. Require the applicable existing feature/configuration; do not enable features or migrate tax tables. The article's formatted-output lengths and examples are not setup-field MaxLength constraints, policy defaults or an instruction to reproduce a 2020 declaration.

Test cases:

- `90.70.120.400.140.100` Inspect an Italian yearly-tax communication field setup — Read only in explicitly supplied Italian company/reporting context. Require the applicable existing feature/configuration; do not enable features or migrate tax tables. The article's formatted-output lengths and examples are not setup-field MaxLength constraints, policy defaults or an instruction to reproduce a 2020 declaration.  The first-party article documents the exact Yearly tax communication setup page and route. Its ms.search.form metadata is blank: no technical form/control ID or successful current-environment open is claimed.  Required inputs: [ "@company", "@fieldId", "@expectedValues", "@requestedChildComparisons" ]

#### Create and configure vAT register transaction in Dynamics 365 Finance (90.70.120.400.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Periodic tasks > VAT register transactions
- Menu item: RegisterVAT_W
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Use the cached VAT register transactions profile to create and configure vAT register transaction in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.70.120.400.610.100` Update vAT register transaction — Prerequisite: open the cached VAT register transactions page and perform one profile-supported objective: Update vAT register transaction. Do not infer continuation beyond captured controls.
- `90.70.120.400.610.200` View vAT register transaction — Prerequisite: open the cached VAT register transactions page and perform one profile-supported objective: View vAT register transaction. Do not infer continuation beyond captured controls.

#### Manage date of VAT register for vAT register transaction in Dynamics 365 Finance (90.70.120.400.620)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Periodic tasks > VAT register transactions
- Menu item: RegisterVAT_W
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Use the cached VAT register transactions profile to manage date of VAT register for vAT register transaction in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.70.120.400.620.100` Date of VAT register — Prerequisite: open the cached VAT register transactions page and perform one profile-supported objective: Date of VAT register. Do not infer continuation beyond captured controls.

#### Manage voucher for vAT register transaction in Dynamics 365 Finance (90.70.120.400.630)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Periodic tasks > VAT register transactions
- Menu item: RegisterVAT_W
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Use the cached VAT register transactions profile to manage voucher for vAT register transaction in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.70.120.400.630.100` Voucher — Prerequisite: open the cached VAT register transactions page and perform one profile-supported objective: Voucher. Do not infer continuation beyond captured controls.

### Print tax reports in Dynamics 365 Business Central (90.70.120.401)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Print tax reports

### View the online trial balance in Dynamics 365 Finance (90.70.120.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Trial balance
- Menu item: $mi=LedgerTrialBalanceListPage
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

The Online Trial Balance feature in Dynamics 365 Finance provides real-time access to account balances and transaction summaries. Users can filter, sort, and drill down into account details, supporting both daily operations and audit activities. This feature enhances financial visibility and enables timely decision-making by presenting up-to-date financial information.

#### Audit financial results using the online trial balance in Dynamics 365 Finance (90.70.120.500.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Trial balance
- Menu item: $mi=LedgerTrialBalanceListPage
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

On the Trial balance page, set the date range, financial dimension set, and posting layer, show balances, then drill from a main account to its voucher-level transactions.

Test cases:

- `90.70.120.500.100.100` View the trial balance — Test type: Filter. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.120.500.100.200` Update balances — Test type: Generate. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.120.500.100.300` Drill to voucher-level transactions — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.120.500.100.400` Open the Accounting source explorer from the trial balance — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### View the online trial balance in Dynamics 365 Business Central (90.70.120.501)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

View the online trial balance

### Use the Voucher inquiry in Dynamics 365 Finance (90.70.120.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Voucher transactions
- Menu item: $mi=(voucher inquiry; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Voucher Inquiry in Dynamics 365 Finance allows users to search, view, and analyze voucher transactions across the organization. This tool supports audit and compliance by providing detailed insights into transaction postings, including source documents, amounts, and related accounts. Users can filter inquiries by date, account, or transaction type, facilitating efficient investigation and validation of financial data.

#### Audit financial results using the Voucher inquiry in Dynamics 365 Finance (90.70.120.600.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Voucher transactions
- Menu item: $mi=(voucher inquiry; token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Search and view voucher transactions by date, account, or transaction type for audit and compliance.

Test cases:

- `90.70.120.600.100.100` View voucher transactions — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

### View the online trial balance in Dynamics 365 Finance for many legal entities using Avantiico's AMCS Solution (90.70.120.700)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to view the trial balance for many legal entities in the same inquiry using Avantiico's AMCS Solution

### Use the Voucher inquiry in Dynamics 365 Finance for many legal entities using Avantiico's AMCS Solution (90.70.120.701)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to view the Voucher Inquiry for many legal entities at the same time using Avantiico's AMCS Solution

### Use the Accounting source explorer in Dynamics 365 Finance for many legal entities using Avantiico's AMCS Solution (90.70.120.702)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to use the Accounting Source Explorer for many legal entities at the same time using Avantiico's AMCS Solution

### Maintain and view subledger balances in Dynamics 365 Finance in opposing legal entities to ensure they reconcile using Avantiico's AMCS Solution (90.70.120.703)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to define and view subledger balances for defined customer/vendor pairs in different legal entities, by currency using Avantiico's AMCS Solution

### View subledger transactions in Dynamics 365 Finance for many legal entities using Avantiico's AMCS Solution (90.70.120.704)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to view subledger transactions (Bank, Customer, Vendor, Tax, Fixed Asset, Project) across many legal entities at the same time using Avantiico's AMCS Solution

### View ledger to subledger reconciliations in Dynamics 365 Finance for many legal entities using Avantiico's AMCS Solution (90.70.120.705)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to run the ledger to subledger reconciliation reports for many legal entities at the same time using Avantiico's AMCS Solution

### View vendor aging in Dynamics 365 Finance for many legal entities using Avantiico's AMCS Solution (90.70.120.706)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to run the Vendor aging report across many legal entities at the same time using Avantiico's AMCS Solution

### View customer aging in Dynamics 365 Finance for many legal entities using Avantiico's AMCS Solution (90.70.120.707)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

This allows users to run the Customer aging report across many legal entities at the same time using Avantiico's AMCS Solution

### Prepare an audit evidence package with Finance for Cowork (90.70.120.800)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins

Finance teams use Copilot Cowork with the Finance for Cowork plugin to organize audit support by mapping auditor requests to supporting documents and summarizing what each document shows. Cowork flags requests that still lack support so the team can close gaps before the package goes to auditors.

## Monitor financial ratios and metrics (90.70.200.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.4 Perform financial reporting
- Functional area: Business process catalog > Record to report

Track liquidity, profitability, efficiency, and leverage ratios using the Ratios financial report and Business Performance Analytics dashboards. Process type: Analytical.

### Monitor financial ratios and metrics using Dynamics 365 Finance (90.70.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Business performance analytics; General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=(BPA KPI dashboard; $mi=FinancialReports; token unverified)
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

The "Monitor financial ratios and metrics" scenario in Dynamics 365 Finance enables organizations to systematically track, calculate, and analyze key financial indicators such as liquidity ratios, profitability ratios, leverage ratios, and efficiency metrics. Using built-in analytics, dashboards, and reporting tools, users can access real-time financial data, compare actuals against budgets or forecasts, and identify trends or anomalies. The system supports automated data aggregation from various modules (GL, AP, AR, Fixed Assets, etc.), allowing finance teams to generate standard and custom reports, visualize performance, and support decision-making. Integration with Power BI further enhances the ability to drill down into financial metrics, enabling proactive management of cash flow, profitability, and compliance with internal and external reporting requirements.

#### Monitor financial ratios using the Ratios financial report in Dynamics 365 Finance (90.70.200.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Financial reports page, select the Ratios report definition and Generate a report version to review liquidity, profitability, efficiency, and leverage ratios.

Test cases:

- `90.70.200.100.100.100` View the Ratios report definition — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
- `90.70.200.100.100.200` Generate the Ratios report — Test type: Generate. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

#### Monitor financial ratios and KPIs using Business Performance Analytics in Dynamics 365 Finance (90.70.200.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Business performance analytics
- Menu item: $mi=(BPA KPI dashboard; token unverified)
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Open a Business Performance Analytics KPI dashboard to track ratios and metrics with trend analysis and benchmarking.

Test cases:

- `90.70.200.100.200.100` View financial ratio KPIs in a dashboard — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.

## Monitor regulatory compliance (90.70.300.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.4.7 Produce regulatory reports
- Functional area: Business process catalog > Record to report

Track adherence to financial regulations, tax laws, and industry standards using compliance checklists, alerts, and audit trails. Process type: Governance.

### Monitor regulatory compliance in Dynamics 365 Finance (90.70.300.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Workspaces > Regulatory compliance
- Menu item: $mi=ComplianceWorkspace (token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

The "Monitor regulatory compliance" scenario in Dynamics 365 Finance enables organizations to systematically track, manage, and report on compliance with financial regulations and internal policies. This scenario leverages Dynamics 365 finance and operations apps’s robust capabilities to automate compliance checks, maintain audit trails, and generate regulatory reports. Core features include configurable workflows for compliance approvals, automated notifications for regulatory deadlines, and integration with external compliance systems. The solution supports real-time monitoring of compliance status across entities, ensuring that financial operations adhere to local, national, and international standards. Users can set up compliance attributes on vendors, transactions, and financial statements, facilitating streamlined reporting and proactive risk management. The scenario is designed to help organizations minimize compliance risks, respond quickly to regulatory changes, and maintain transparency for internal and external audits.

#### Monitor regulatory compliance in Dynamics 365 Finance (90.70.300.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Workspaces > Regulatory compliance
- Menu item: $mi=ComplianceWorkspace (token unverified)
- Functional area: Functional areas > Finance > Tax and compliance > Financial compliance

Open the regulatory compliance workspace to review compliance status, checklists, alerts, and audit trails.

Test cases:

- `90.70.300.100.100.100` View regulatory compliance status — Test type: View. Analytical read-only flow (no create-record). Starts from the Dynamics 365 home page; each step is one click.
