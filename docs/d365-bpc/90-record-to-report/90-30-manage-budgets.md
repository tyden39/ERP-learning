# Manage budgets (90.30.000.000)

End-to-end process: **Record to report** (90.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1 Perform planning and management accounting
- Functional area: Business process catalog > Record to report
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/record-to-report-manage-budgets

Budget management is a cornerstone of financial planning and control, and holds profound significance for businesses across industries. It empowers organizations to allocate resources efficiently, make informed financial decisions, and chart a course towards sustainable growth. In an era marked by economic volatility and shifting market dynamics, a robust budget management strategy underpins not only fiscal responsibility but also the ability to adapt and thrive in changing circumstances. By leveraging Dynamics 365 to streamline this critical business process, enterprises can harness the power of data-driven insights, automation, and real-time visibility, ultimately optimizing their financial performance and enhancing their competitive edge.

The budgeting features of Dynamics 365 Finance can be added at any point in your project or post go-live; however, we recommend that you consider including the basic budgeting features in your project at a minimum to harness the full flexibility and data visibility into budgets versus actuals. If Dynamics 365 Finance is not your system of record for financials, we recommend that you integrate your actual or the totals of your financial transactions into your system of record for financials where you do manage your budget. As part of a holistic ERP implementation, budget management should be integrated into your organization's operations, enabling real-time insights, collaboration, and data-driven decision-making.


## Plan budgets (90.30.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Plan budgets by creating and refining budget plans from prior actuals, prior budgets, zero-based inputs, headcount, capital projects, AI proposals, and preliminary drafts. Process type: Transactional.

### Create a budget based on prior actuals in Dynamics 365 Finance (90.30.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario enables organizations to generate new budget plans by leveraging historical actuals recorded in previous fiscal periods. The system allows users to select relevant periods, extract actual transaction data, and apply configurable allocation rules or adjustments. This approach supports data-driven planning, ensuring budgets reflect real operational trends and variances. Users can further refine the budget using forecasting tools, approval workflows, and reporting capabilities native to Dynamics 365 finance and operations apps.

#### Create a budget plan from prior year actuals in Dynamics 365 Finance (90.30.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, create a budget plan and generate its lines from prior year actual amounts, then refine on the worksheet.

Test cases:

- `90.30.020.100.100.100` Create a budget plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.100.100.200` View a budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.100.100.300` Delete a budget plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create a budget based on prior actuals in Dynamics 365 Business Central (90.30.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Create a budget based on prior actuals

### Create a budget based on prior budget amounts in Dynamics 365 Finance (90.30.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario allows users to initiate new budget plans by referencing previous budget cycles. Dynamics 365 finance and operations apps supports copying, adjusting, and rolling forward budget figures, enabling organizations to maintain continuity and apply incremental changes. Users can apply percentage increases, reductions, or other adjustments, and route the draft budget through approval and review processes.

#### Create a budget plan from prior budget amounts in Dynamics 365 Finance (90.30.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, create a budget plan and roll forward amounts from a previous budget cycle, then apply adjustments.

Test cases:

- `90.30.020.200.100.100` Create a budget plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.200.100.200` View a budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.200.100.300` Delete a budget plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create a budget based on prior budget amounts in Dynamics 365 Business Central (90.30.020.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Create a budget based on prior budget amounts

### Create a zero based budget in Dynamics 365 Finance (90.30.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Zero-based budgeting in Dynamics 365 finance and operations apps involves building budgets from the ground up, requiring justification for every expense. The system supports detailed line-item entry, allocation, and review, ensuring each budgeted amount aligns with strategic objectives. Approval workflows and audit trails help enforce discipline and transparency.

#### Create a zero-based budget plan in Dynamics 365 Finance (90.30.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, create a budget plan and enter each line from zero with justification, without carrying prior amounts.

Test cases:

- `90.30.020.300.100.100` Create a budget plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.300.100.200` View a budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.300.100.300` Delete a budget plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create a zero based budget in Dynamics 365 Business Central (90.30.020.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Plan for proposed headcount and related expenses in Dynamics 365 Finance (90.30.020.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario supports workforce planning by allowing users to model proposed headcount changes and associated costs (salaries, benefits, taxes) within the budgeting process. Dynamics 365 finance and operations apps can integrate with HR modules or external systems to pull relevant data, apply cost drivers, and forecast the financial impact of staffing changes.

#### Create a budget plan for proposed headcount and related expenses in Dynamics 365 Finance (90.30.020.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, create a budget plan for proposed headcount, then add position/compensation-driven lines and related costs.

Test cases:

- `90.30.020.400.100.100` Create a budget plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.400.100.200` View a budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.400.100.300` Delete a budget plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Plan for proposed projects and asset (CAPEX) in Dynamics 365 Finance (90.30.020.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Dynamics 365 finance and operations apps enables organizations to plan for capital expenditures (CAPEX) by modeling proposed projects and asset acquisitions. Users can create project budgets, link them to asset records, and forecast depreciation, funding requirements, and ROI. The system supports approval workflows and integrates with project management modules.

#### Create a budget plan for proposed projects and assets (CAPEX) in Dynamics 365 Finance (90.30.020.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, create a budget plan for capital projects and asset acquisitions, then add CAPEX lines and funding.

Test cases:

- `90.30.020.500.100.100` Create a budget plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.500.100.200` View a budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.500.100.300` Delete a budget plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Propose a budget based on artificial intelligence (AI) model from historical data in Dynamics 365 Finance (90.30.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario leverages AI and machine learning capabilities within Dynamics 365 finance and operations apps to analyze historical financial data and generate predictive budget proposals. The system can identify trends, seasonality, and anomalies, providing data-driven recommendations for future budgets. Users can review, adjust, and approve AI-generated budgets.

#### Generate an AI-proposed budget from historical data in Dynamics 365 Finance (90.30.020.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, create a budget plan and use the AI/forecast proposal to populate suggested amounts from historical data, then review.

Test cases:

- `90.30.020.600.100.100` Create a budget plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.600.100.200` View a budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.600.100.300` Delete a budget plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create a preliminary budget in Dynamics 365 Finance (90.30.020.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Preliminary budgeting in Dynamics 365 finance and operations apps allows organizations to draft initial budget versions for review and refinement. Users can enter estimates, collaborate across departments, and iterate on budget figures before finalization. The system supports version control, workflow routing, and audit trails.

#### Create a preliminary budget plan in Dynamics 365 Finance (90.30.020.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, create a preliminary (draft) budget plan for collaborative review before finalization and approval.

Test cases:

- `90.30.020.700.100.100` Create a budget plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.700.100.200` View a budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.020.700.100.300` Delete a budget plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure budget allocation term in Dynamics 365 Finance (90.30.020.700.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budget allocation terms
- Menu item: SetupBudgetPlanningBudgetAllocationTerm
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the cached Budget allocation terms form profile to create and configure budget allocation term in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.30.020.700.710.100` Create budget allocation term — Prerequisite: open the cached Budget allocation terms page and perform one profile-supported objective: Create budget allocation term. Do not infer continuation beyond captured controls.
- `90.30.020.700.710.200` View budget allocation term — Prerequisite: open the cached Budget allocation terms page and perform one profile-supported objective: View budget allocation term. Do not infer continuation beyond captured controls.
- `90.30.020.700.710.300` Copy budget allocation term — Prerequisite: open the cached Budget allocation terms page and perform one profile-supported objective: Copy budget allocation term. Do not infer continuation beyond captured controls.
- `90.30.020.700.710.400` Add — Prerequisite: open the cached Budget allocation terms page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `90.30.020.700.710.500` Remove — Prerequisite: open the cached Budget allocation terms page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.

### Create a preliminary budget in Dynamics 365 Business Central (90.30.020.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Create a preliminary budget

## Define preliminary budgets (90.30.025.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Defining preliminary budgets in Dynamics 365 finance and operations apps involves creating initial budget versions that serve as drafts for review and refinement. Users can input baseline figures, leverage historical data, and apply business rules to generate preliminary budgets. These drafts can be routed for feedback, adjusted based on stakeholder input, and compared against multiple scenarios before moving to formal approval.

### Create and manage preliminary budgets in Dynamics 365 Finance (90.30.025.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The "Create and manage preliminary budgets" scenario in Dynamics 365 Finance enables organizations to establish initial budget versions for fiscal periods, departments, projects, or cost centers. Users can define budget structures, allocate amounts, and set up approval workflows to ensure proper governance. The system supports multiple budget versions, allowing for iterative planning and adjustments before finalization. Budget data can be imported from external sources or created manually, and preliminary budgets can be reviewed, modified, and routed for approval. Integration with financial dimensions and reporting tools ensures that preliminary budgets are visible in analytics and can be compared against actuals and forecasts. The scenario is designed to support collaborative budget development, facilitate variance analysis, and provide audit trails for all changes, supporting compliance and transparency throughout the budgeting cycle.

## Reserve budgets (90.30.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Reserve budgets by earmarking funds for anticipated commitments through budget register entries. Process type: Transactional.

### Create budget reservations in Dynamics 365 Finance (90.30.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The "Create budget reservations" scenario in Dynamics 365 Finance enables organizations to earmark portions of their approved budgets for specific future expenditures. This process ensures that funds are set aside for anticipated commitments, such as purchase orders, contracts, or projects, and helps maintain fiscal discipline by preventing overspending. Budget reservations are typically created by finance or budget managers and can be linked to various financial documents and workflows within Dynamics 365 finance and operations apps. The system supports both manual and automated reservation creation, integrates with budget control rules, and provides real-time visibility into reserved versus available funds. This functionality is essential for organizations seeking to enforce budgetary controls, improve forecasting accuracy, and support compliance with internal and external financial policies.

#### Create a budget reservation as a budget register entry in Dynamics 365 Finance (90.30.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create a budget register entry that reserves (earmarks) budget amounts for future commitments.

Test cases:

- `90.30.030.100.100.100` Create a budget reservation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.030.100.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Allocate budgets (90.30.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Allocate approved budget amounts across financial dimensions and over fiscal periods using budget register entries and allocation terms. Process type: Transactional.

### Allocate budget amounts across dimensions in Dynamics 365 Finance (90.30.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

In Dynamics 365 Finance, the scenario "Allocate budget amounts across dimensions" enables organizations to distribute budgeted funds to various financial dimensions such as departments, cost centers, projects, or business units. This process leverages the robust financial dimension framework in Dynamics 365 finance and operations apps, allowing users to define allocation rules, automate distributions, and ensure that budgets are aligned with organizational structure and reporting needs. Allocations can be performed manually or through automated batch processes, supporting both simple and complex allocation methodologies. The system provides traceability, auditability, and integration with budget control, ensuring that allocated amounts are visible throughout the budgeting lifecycle and can be monitored against actuals for variance analysis.

#### Allocate budget amounts across dimensions in Dynamics 365 Finance (90.30.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry and distribute a line amount across financial dimensions using an allocation term.

Test cases:

- `90.30.040.100.100.100` Allocate budget across dimensions — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.040.100.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Allocate budget amounts across dimensions in Dynamics 365 Business Central (90.30.040.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Allocate budget amounts across dimensions

### Allocate budget amounts over periods in Dynamics 365 Finance (90.30.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The "Allocate budget amounts over periods" scenario in Dynamics 365 Finance allows organizations to distribute budgeted funds across fiscal periods, such as months, quarters, or years. This functionality supports both even and custom allocation patterns, enabling users to match budget distributions to expected spending cycles or project timelines. Allocations can be automated using predefined templates or performed manually, with full support for adjustments and re-allocations as business needs evolve. The system ensures that period-based allocations are reflected in budget control and reporting, providing visibility into planned versus actual expenditures and supporting proactive financial management.

#### Allocate budget amounts over periods in Dynamics 365 Finance (90.30.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry and spread a line amount across fiscal periods using a period allocation key.

Test cases:

- `90.30.040.200.100.100` Allocate budget over periods — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.040.200.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Allocate budget amounts over periods in Dynamics 365 Business Central (90.30.040.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Allocate budget amounts over periods

## Maintain budgets (90.30.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Maintain budgets through manual entry, Excel add-in loads, and transfers from previous budgets, actuals, fixed assets, projects, and forecasts using budget register entries. Process type: Transactional.

### Enter budget amounts manually in Dynamics 365 Finance in Dynamics 365 Finance (90.30.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario involves users directly entering budget amounts into Dynamics 365 Finance through the system’s user interface. Typically, finance or budget managers access the budgeting module, select the relevant financial dimensions (such as account, department, cost center), and input budget figures for each period. Manual entry allows for granular control and immediate validation of data, supporting ad hoc adjustments and corrections. The system provides audit trails, approval workflows, and real-time validation to ensure data integrity and compliance with organizational policies.

#### Enter budget amounts manually as a budget register entry in Dynamics 365 Finance (90.30.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry and key budget amounts by account and financial dimension for each period.

Test cases:

- `90.30.050.100.100.100` Enter a budget amount manually — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.050.100.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Enter budget amounts manually into Dynamics 365 Business Central (90.30.050.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Load budget amounts into Dynamics 365 Finance using the Excel add-in in Dynamics 365 Finance (90.30.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario enables users to upload budget amounts in bulk using the Excel add-in for Dynamics 365 Finance. Users prepare budget data in Excel templates, connect to Dynamics 365 via the add-in, and publish the data directly into the system. This approach streamlines mass data entry, reduces manual errors, and supports validation rules. The Excel add-in provides a familiar interface for finance teams, facilitating collaboration and review before upload.

#### Load budget amounts using the Excel add-in in Dynamics 365 Finance (90.30.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, use the Office Excel add-in to prepare and publish budget amounts in bulk into budget register entries.

Test cases:

- `90.30.050.200.100.100` Load budget amounts with the Excel add-in — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Load budget amounts into Dynamics 365 Finance using the Excel add-in in Dynamics 365 Business Central (90.30.050.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Load budget amounts into Dynamics 365 Finance for many legal entities in the same import from an Excel or CSV file using Avantiico's AMCS Solution (90.30.050.202)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

From a single file upload budget register entries for many legal entities in the same action using Avantiico's AMCS Solution

### Transfer budget amounts from previous budgets in Dynamics 365 Finance in Dynamics 365 Finance (90.30.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario allows users to create new budgets by copying or referencing amounts from previous budget versions within Dynamics 365 Finance. The system supports rolling forward prior year budgets, applying percentage increases, or selectively transferring amounts. This facilitates continuity in planning and reduces manual effort in budget creation.

#### Transfer budget amounts from previous budgets in Dynamics 365 Finance (90.30.050.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry that copies budget amounts from previous budgets as the source, then review and post.

Test cases:

- `90.30.050.300.100.100` Transfer budget amounts from previous budgets — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer budget amounts from previous budgets in Dynamics 365 Finance in Dynamics 365 Business Central (90.30.050.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Transfer budgets amounts from actuals amounts in Dynamics 365 Finance in Dynamics 365 Finance (90.30.050.350)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario allows users to create new budgets by copying or referencing amounts from previous budget versions within Dynamics 365 Finance. The system supports rolling forward prior year budgets, applying percentage increases, or selectively transferring amounts. This facilitates continuity in planning and reduces manual effort in budget creation.

#### Transfer budget amounts from actual amounts in Dynamics 365 Finance (90.30.050.350.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry that copies budget amounts from actual amounts as the source, then review and post.

Test cases:

- `90.30.050.350.100.100` Transfer budget amounts from actual amounts — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer budgets amounts from actuals amounts in Dynamics 365 Finance in Dynamics 365 Business Central (90.30.050.351)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Transfer budget amounts from fixed assets in Dynamics 365 Finance (90.30.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario involves using data from the fixed assets module to inform budget planning. For example, depreciation schedules, asset acquisitions, and disposals can be used to forecast capital expenditures and related budget amounts. Dynamics 365 Finance supports integration between fixed assets and budgeting, enabling more accurate capital planning.

#### Transfer budget amounts from fixed assets in Dynamics 365 Finance (90.30.050.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry that copies budget amounts from fixed assets as the source, then review and post.

Test cases:

- `90.30.050.400.100.100` Transfer budget amounts from fixed assets — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer budget amounts from projects in Dynamics 365 Finance (90.30.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario allows organizations to use project financial data (such as planned costs, actuals, and forecasts) to inform budget creation in Dynamics 365 Finance. Project managers and finance teams can transfer relevant amounts from project accounting modules to the budgeting module, supporting integrated planning across operational and financial domains.

#### Transfer budget amounts from projects in Dynamics 365 Finance (90.30.050.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry that copies budget amounts from projects as the source, then review and post.

Test cases:

- `90.30.050.500.100.100` Transfer budget amounts from projects — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer budget amounts from projects in Dynamics 365 Business Central (90.30.050.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Transfer budget amounts from demand forecasts in Dynamics 365 Finance (90.30.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario supports the use of demand forecasts (such as sales or operational forecasts) to inform budget planning. Dynamics 365 Finance can integrate with demand forecasting modules or external systems, allowing finance teams to align budgets with anticipated business activity.

#### Transfer budget amounts from demand forecasts in Dynamics 365 Finance (90.30.050.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry that copies budget amounts from demand forecasts as the source, then review and post.

Test cases:

- `90.30.050.600.100.100` Transfer budget amounts from demand forecasts — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer budget amounts from supply forecasts in Dynamics 365 Finance (90.30.050.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario involves using supply forecasts (such as procurement or inventory forecasts) to inform budget planning. Dynamics 365 Finance can integrate with supply chain modules, enabling finance teams to budget for anticipated supply needs and costs.

#### Transfer budget amounts from supply forecasts in Dynamics 365 Finance (90.30.050.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry that copies budget amounts from supply forecasts as the source, then review and post.

Test cases:

- `90.30.050.700.100.100` Transfer budget amounts from supply forecasts — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

## Approve budgets (90.30.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Approve budgets by routing budget plans through workflow for review and authorization, then managing approved budgets. Process type: Transactional.

### Review and approve planned budgets in Dynamics 365 Finance (90.30.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

In Dynamics 365 Finance, the "Review and Approve Planned Budgets" scenario enables organizations to systematically evaluate proposed budgets before they are finalized. Budget owners or preparers submit planned budgets for review, which are then routed through configurable approval workflows. Approvers can analyze budget details, compare against historical data, and assess alignment with organizational objectives. The system supports multi-level approvals, audit trails, and notifications, ensuring compliance and transparency. Once approved, budgets are locked for execution, forming the basis for financial control and performance management throughout the fiscal period.

#### Review and approve a planned budget in Dynamics 365 Finance (90.30.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, submit a budget plan to workflow and approve it so it is authorized for execution.

Test cases:

- `90.30.060.100.100.100` Submit a budget plan to workflow — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.060.100.100.200` Approve a submitted budget plan — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Review and approve planned budgets in Dynamics 365 Business Central (90.30.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Review and approve planned budgets

### Manage an approved budget in Dynamics 365 Finance (90.30.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The "Manage an Approved Budget" scenario in Dynamics 365 Finance provides organizations with robust tools to monitor, control, and adjust budgets throughout the fiscal cycle. Once budgets are approved, users can track actual expenditures against budgeted amounts, enforce spending limits, and initiate budget revisions as needed. The system supports real-time budget control, alerts for overruns, and comprehensive reporting. Budget managers can analyze trends, perform variance analysis, and ensure financial discipline by leveraging integrated dashboards and analytics. The scenario also facilitates collaboration across departments, enabling proactive management of financial resources and alignment with strategic goals.

#### Manage an approved budget in Dynamics 365 Finance (90.30.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: $mi=BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget plans page, review an approved budget plan and track its status, priority, and rank for execution.

Test cases:

- `90.30.060.200.100.100` View an approved budget plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.060.200.100.200` Update an approved budget plan's priority or rank — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Manage an approved budget in Dynamics 365 Business Central (90.30.060.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

## Transfer budgets (90.30.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Transfer budgets by converting approved plans to ledger budgets and moving amounts between accounts, dimensions, and periods using budget register entries with Budget type = Transfer. Process type: Transactional.

### Convert an approved budget plan to an actual budget in Dynamics 365 Finance (90.30.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario enables organizations to transform an approved budget plan into an operational budget within Dynamics 365 Finance. The process typically involves validating the budget plan against organizational policies, securing necessary approvals, and then converting the plan into actual budget entries that drive financial transactions and controls. The system supports multiple budget versions, workflows for approval, and audit trails to ensure compliance and transparency. Once converted, the actual budget can be monitored, reported on, and adjusted as needed throughout the fiscal period.

#### Convert an approved budget plan to a ledger budget in Dynamics 365 Finance (90.30.070.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Generate a budget register entry from an approved budget plan so the planned amounts become an operational ledger budget.

Test cases:

- `90.30.070.100.100.100` Convert an approved plan to a ledger budget — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.070.100.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Convert an approved budget plan to an actual budget in Dynamics 365 Business Central (90.30.070.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Convert an approved budget plan to an actual budget

### Move budget amounts between accounts and dimensions in Dynamics 365 Finance (90.30.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario allows finance teams to reallocate budget amounts between different accounts and financial dimensions (such as departments, cost centers, or projects) within Dynamics 365 Finance. The process is governed by configurable rules and workflows to ensure that transfers are authorized and documented. The system provides real-time visibility into budget balances, supports audit trails for all transfers, and enables reporting on budget movements to facilitate financial analysis and compliance.

#### Move budget amounts between accounts and dimensions in Dynamics 365 Finance (90.30.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create a Transfer entry that moves budget amounts between accounts and financial dimensions.

Test cases:

- `90.30.070.200.100.100` Transfer budget between accounts and dimensions — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.070.200.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Move budget amounts between accounts and dimensions in Dynamics 365 Business Central (90.30.070.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Move budget amounts between accounts and dimensions

### Move budget amounts over periods in Dynamics 365 Finance (90.30.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This scenario supports the redistribution of budget amounts across different fiscal periods within Dynamics 365 Finance. Organizations can shift budget allocations to reflect changing business needs, seasonal trends, or project timelines. The system enforces controls to prevent unauthorized period transfers, maintains a complete audit trail, and provides reporting tools to analyze budget movements over time. Period-based budget management helps organizations maintain financial agility and ensure resources are available when needed.

#### Move budget amounts over periods in Dynamics 365 Finance (90.30.070.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create a Transfer entry that shifts budget amounts from one fiscal period to another.

Test cases:

- `90.30.070.300.100.100` Transfer budget over periods — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.070.300.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Move budget amounts over periods in Dynamics 365 Business Central (90.30.070.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Move budget amounts over periods

## Appropriate budgets (90.30.080.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Appropriate budgets by formally assigning funds for specific purposes through budget register entries with approval and audit trails. Process type: Transactional.

### Process appropriations in Dynamics 365 Finance (90.30.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The "Process appropriations" scenario in Dynamics 365 Finance enables organizations to allocate, manage, and monitor budget appropriations across business units and projects. This scenario supports the creation of budget entries, approval workflows, and posting of appropriations to the general ledger. It ensures compliance with internal controls by segregating duties between budget creators and approvers, and provides audit trails for all budget transactions. The system allows for real-time tracking of appropriations against actuals, supports multi-level approvals, and integrates with reporting tools for variance analysis. Appropriations can be adjusted as needed, with all changes subject to workflow approval and documented for transparency. The scenario is designed to facilitate proactive financial management, enabling organizations to respond quickly to changing business needs while maintaining fiscal discipline.

#### Process budget appropriations as budget register entries in Dynamics 365 Finance (90.30.080.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Budget register entries page, create an entry that appropriates (assigns) funds for a specific purpose, then complete it.

Test cases:

- `90.30.080.100.100.100` Process a budget appropriation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.30.080.100.100.200` View a budget register entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
