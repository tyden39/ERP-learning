# Acquire assets (10.20.000.000)

End-to-end process: **Acquire to dispose** (10.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.2 Design and construct assets
- Functional area: Business process catalog > Acquire to dispose
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/acquire-to-dispose-acquire-assets-overview

Asset data is often maintained in worksheets and is typically configured after the general ledger setup is completed in Dynamics 365. A lot of organizations start late with data migration of data that is related to fixed asset or asset management. They often realize that there are gaps when the balance or transaction type of data is brought into the business solution. We recommend that you start the fixed asset migration early in the project to pressure-test the data and the processes that the business team follows.

With asset leasing in Dynamics 365 Finance, organizations can access and use assets without the need for large upfront investments. Instead of purchasing assets outright, organizations can lease them from leasing companies for a predetermined period. With the asset leasing module in Dynamics 365 Finance, the lessee to create legal contracts between the lessor and lessee.

Here are some common methods to acquire assets in Dynamics 365 Finance and Supply Chain Management:

- 1. Procurement and sourcing: With procurement and sourcing in Dynamics 365 Supply Chain Management, organizations can source assets from suppliers. This supports a supplier bidding process for supplier selection, negotiation, and purchase agreement creation. Users can use these features to acquire assets from approved suppliers through:
- 1. Purchase orders
- 2. Purchase requisition

- 2. Fixed assets: With the fixed assets module, organizations can manage their fixed assets throughout their lifecycle, which includes acquiring assets through one of the following means:

- 1. Asset creation
- 2. Asset acquisition journal
- 3. Asset transfer


## Plan fixed assets (10.20.100.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.2.1 Manage capital program for assets
- Functional area: Business process catalog > Acquire to dispose

### Plan fixed assets with Business Performance Planning in Dynamics 365 Finance (10.20.100.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Business Performance Planning in Dynamics 365 Finance enables organizations to strategically plan for fixed asset acquisitions, replacements, and disposals as part of their overall financial and operational planning. The module supports scenario modeling, forecasting, and alignment of asset plans with business objectives. Users can create asset plans, link them to budget cycles, and leverage approval workflows to ensure compliance and oversight. Integration with financial reporting and analytics provides visibility into planned asset investments and their impact on financial performance.

#### Plan fixed assets with Business Performance Planning in Dynamics 365 Finance (10.20.100.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use Business Performance Planning (BPP) to model planned fixed asset investment. BPP templates pull fixed asset data so planners can build capital plans that are later reflected as budgets in Finance.

Test cases:

- `10.20.100.100.100.100` Build a fixed asset plan in a BPP template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.100.100.100.200` View the Business Performance Planning record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Plan fixed assets with Microsoft Project (10.20.100.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Project can be integrated with Dynamics 365 Finance to facilitate the planning of fixed asset acquisitions and deployments within project schedules. Users can define asset requirements, link tasks to asset milestones, and synchronize project timelines with financial planning. This integration supports resource allocation, cost tracking, and project-based asset management, ensuring that asset planning aligns with project delivery and financial objectives.

### Plan fixed assets with Microsoft Planner (10.20.100.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Planner can be used for collaborative asset planning, allowing teams to organize tasks, assign responsibilities, and track progress on asset-related activities. Integration with Dynamics 365 Finance enables synchronization of asset planning tasks with financial and operational data, supporting cross-functional collaboration and visibility.

### Plan capital assets with projects in Dynamics 365 Project Operations (10.20.100.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Dynamics 365 Project Operations allows organizations to plan capital asset acquisitions within the context of projects. Users can define asset requirements, budget for capital expenditures, and track asset-related costs throughout the project lifecycle. Integration with Dynamics 365 Finance ensures financial alignment and reporting, supporting project-based asset management and capital planning.

## Plan asset leases (10.20.150.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.1.1.3 Determine build, buy, or lease decision
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps allows users to plan asset leases by forecasting lease requirements, evaluating lease versus buy scenarios, and aligning lease schedules with operational and financial strategies. The system supports lease budgeting, tracks lease terms, and integrates with fixed asset and financial modules for compliance and reporting.

### Plan asset leases with Business Performance Planning in Dynamics 365 Finance (10.20.150.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Business Performance Planning in Dynamics 365 Finance provides a structured framework for planning asset leases as part of the organization’s financial and operational strategy. The module enables users to model lease scenarios, forecast lease obligations, and align lease planning with budget cycles and compliance requirements. It supports the creation of lease plans, approval workflows, and integration with financial reporting, ensuring that lease commitments are visible and managed in the context of overall business performance.

#### Plan asset leases with Business Performance Planning in Dynamics 365 Finance (10.20.150.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use Business Performance Planning to model planned asset-lease commitments (right-of-use assets and lease liabilities) so the planned lease spend can be reflected in Finance budgets.

Test cases:

- `10.20.150.100.100.100` Build an asset-lease plan in a BPP template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.150.100.100.200` View the Business Performance Planning record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Plan asset leases with Microsoft Project (10.20.150.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Project can be integrated with Dynamics 365 Finance to facilitate the planning and scheduling of asset lease activities within project timelines. Users can define lease requirements, link lease milestones to project tasks, and synchronize project schedules with financial planning. This integration supports coordinated lease planning, resource allocation, and cost tracking, ensuring that lease activities are managed alongside project delivery and financial objectives.

### Plan asset leases with Microsoft Planner (10.20.150.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Planner can be used for collaborative planning of asset leases, allowing teams to organize lease-related tasks, assign responsibilities, and track progress. Integration with Dynamics 365 Finance enables synchronization of lease planning tasks with financial and operational data, supporting cross-functional collaboration and visibility into lease planning activities.

## Budget fixed assets (10.20.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.2.1.1 Define capital investment plan
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports budgeting for fixed asset acquisitions by allowing users to allocate funds, track budget consumption, and monitor variances. The system integrates with capital budgeting, procurement, and project management modules, ensuring alignment between asset plans and financial controls. Budgeting tools enable users to set approval limits, track expenditures, and generate reports for compliance and analysis.

### Budget fixed assets with Business Performance Planning in Dynamics 365 Finance (10.20.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Business Performance Planning in Dynamics 365 Finance enables organizations to create, manage, and analyze fixed asset budgets as part of their broader financial planning. Users can model asset acquisition, depreciation, and disposal scenarios, align asset budgets with strategic objectives, and integrate these plans with overall business performance metrics. The module supports workflow-driven approvals, version control, and real-time reporting for comprehensive oversight.

#### Budget fixed assets with Business Performance Planning in Dynamics 365 Finance (10.20.200.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use Business Performance Planning to build the fixed asset budget, then publish the plan so the budgeted amounts become budget register entries in Finance.

Test cases:

- `10.20.200.100.100.100` Build a fixed asset budget in BPP — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.200.100.100.200` View the Business Performance Planning record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Budget fixed assets with Business Depreciation Planning in Dynamics 365 Business Central (10.20.200.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Budget fixed assets in the Budget register in Dynamics 365 Finance (10.20.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The Budget register in Dynamics 365 Finance allows users to record, adjust, and track fixed asset budgets at a granular level. Budgets can be entered for specific asset categories, periods, or projects, and are subject to workflow-based approvals. The register supports real-time tracking of budget consumption, variance analysis, and integration with financial reporting for transparency and control.

#### Budget fixed assets in the Budget register in Dynamics 365 Finance (10.20.200.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Create budget register entries that record budgeted fixed asset amounts against the appropriate ledger accounts and financial dimensions.

Test cases:

- `10.20.200.200.100.100` Create a budget register entry for a fixed asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.200.200.100.200` View the Budget register entry record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Budget fixed asset in the Fixed asset budget journal in Dynamics 365 Finance (10.20.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed asset budget
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The Fixed asset budget journal in Dynamics 365 Finance provides a dedicated journal for entering and managing fixed asset budget transactions. Users can allocate budget amounts to asset records, track planned versus actual expenditures, and ensure compliance with budgetary controls. The journal integrates with financial reporting and supports audit trails for all budget entries.

#### Budget a fixed asset in the Fixed asset budget journal in Dynamics 365 Finance (10.20.200.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed asset budget
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the Fixed asset budget journal to enter budgeted acquisition and depreciation amounts for a fixed asset so the asset's budgeted values are recorded per book.

Test cases:

- `10.20.200.300.100.100` Post a Acquisition (budget) in the journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.200.300.100.200` View a posted journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Budget fixed assets with Budget planning in Dynamics 365 Finance (10.20.200.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget planning > Budget plans
- Menu item: $mi=BudgetPlanListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Budget planning in Dynamics 365 Finance offers a comprehensive framework for developing, reviewing, and approving fixed asset budgets. The module supports multi-level planning, scenario modeling, and collaboration across departments. Users can submit budget plans, route them for approval, and consolidate them into organizational budgets, with full integration to financial reporting and analytics.

#### Budget fixed assets with Budget planning in Dynamics 365 Finance (10.20.200.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget planning > Budget plans
- Menu item: $mi=BudgetPlanListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use Budget planning to develop the fixed asset budget through budget plans and worksheets, then generate the budget register entries that make the plan the working budget.

Test cases:

- `10.20.200.400.100.100` Create a budget plan for fixed assets — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.200.400.100.200` View the Budget plan record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Budget fixed assets with project budgets in Dynamics 365 Project Operations (10.20.200.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Project budgets in Dynamics 365 Project Operations allow organizations to plan and manage fixed asset expenditures within the context of project delivery. Users can allocate asset budgets to projects, track spending, and integrate project financials with overall organizational budgets. The module supports real-time monitoring, forecasting, and reporting of asset-related project costs.

### Budget fixed assets with Microsoft Project (10.20.200.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Project can be integrated with Dynamics 365 Finance to facilitate the planning and tracking of fixed asset budgets within project schedules. Users can define asset budget requirements, link them to project tasks, and synchronize budget data with financial systems for consolidated reporting and control.

### Budget fixed assets with Microsoft Planner (10.20.200.700)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Planner can be used for collaborative planning of fixed asset budgets, enabling teams to organize budgeting tasks, assign responsibilities, and monitor progress. Integration with Dynamics 365 Finance allows for synchronization of budgeting activities and visibility into task completion.

### Integrate fixed asset budgets from an external system with Dynamics 365 Finance (10.20.200.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Dynamics 365 Finance supports the integration of fixed asset budgets from external systems through data import frameworks and APIs. Organizations can map external budget structures to Dynamics 365 entities, automate data transfers, and ensure that external budget data is reflected in financial planning and reporting. The integration supports validation, error handling, and audit trails for compliance.

#### Integrate fixed asset budgets from an external source into Dynamics 365 Finance (10.20.200.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Import budgeted fixed asset amounts from an external source (for example a data-management import or the Budget register entry import) so external capital plans are reflected as budget register entries.

Test cases:

- `10.20.200.800.100.100` Import external fixed asset budget amounts — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

## Budget asset leases (10.20.250.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.2.1.1 Define capital investment plan
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps enables budgeting for asset leases, including forecasting lease payments, tracking commitments, and integrating with overall capital and operating budgets. The system provides visibility into lease obligations, supports compliance with accounting standards, and allows users to monitor lease-related expenditures against budget.

### Budget asset leases with Business Performance Planning in Dynamics 365 Finance (10.20.250.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Business Performance Planning in Dynamics 365 Finance enables organizations to model, forecast, and analyze asset lease budgets as part of their strategic financial planning. Users can simulate lease cost scenarios, evaluate the impact on cash flow and financial statements, and align lease budgets with business objectives. The module supports workflow-driven approvals, versioning, and integration with overall budgeting and performance management.

#### Budget asset leases with Business Performance Planning in Dynamics 365 Finance (10.20.250.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Business performance planning
- Menu item: $mi=BusinessPerformancePlanning
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use Business Performance Planning to build the asset-lease budget (right-of-use asset and lease-liability amounts) and publish it to Finance budgeting.

Test cases:

- `10.20.250.100.100.100` Build an asset-lease budget in BPP — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.250.100.100.200` View the Business Performance Planning record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Budget asset leases in the Budget register in Dynamics 365 Finance (10.20.250.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The Budget register in Dynamics 365 Finance allows users to record, adjust, and track asset lease budgets at a detailed level. Budgets can be entered for specific lease categories, periods, or projects, and are subject to workflow-based approvals. The register supports real-time tracking of budget consumption, variance analysis, and integration with financial reporting for transparency and control.

#### Budget asset leases in the Budget register in Dynamics 365 Finance (10.20.250.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Create budget register entries that record budgeted asset-lease amounts against the right-of-use asset and lease-liability ledger accounts.

Test cases:

- `10.20.250.200.100.100` Create a budget register entry for an asset lease — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.250.200.100.200` View the Budget register entry record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Budget asset leases with Budget planning in Dynamics 365 Finance (10.20.250.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget planning > Budget plans
- Menu item: $mi=BudgetPlanListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The Fixed asset budget journal in Dynamics 365 Finance provides a dedicated journal for entering and managing asset lease budget transactions. Users can allocate budget amounts to lease records, track planned versus actual expenditures, and ensure compliance with budgetary controls. The journal integrates with financial reporting and supports audit trails for all budget entries.

#### Budget asset leases with Budget planning in Dynamics 365 Finance (10.20.250.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget planning > Budget plans
- Menu item: $mi=BudgetPlanListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use Budget planning to develop the asset-lease budget through budget plans, then generate budget register entries for the leasing accounts.

Test cases:

- `10.20.250.300.100.100` Create a budget plan for asset leases — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.250.300.100.200` View the Budget plan record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Budget asset leases with Microsoft Project (10.20.250.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Project can be integrated with Dynamics 365 Finance to facilitate the planning and tracking of asset lease budgets within project schedules. Users can define lease budget requirements, link them to project tasks, and synchronize budget data with financial systems for consolidated reporting and control.

### Budget asset leases with Microsoft Planner (10.20.250.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Microsoft Planner can be used for collaborative planning of asset lease budgets, enabling teams to organize budgeting tasks, assign responsibilities, and monitor progress. Integration with Dynamics 365 Finance allows for synchronization of budgeting activities and visibility into task completion.

### Integrate asset lease budgets from an external system with Dynamics 365 Finance (10.20.250.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Dynamics 365 Finance supports the integration of asset lease budgets from external systems through data import frameworks and APIs. Organizations can map external budget structures to Dynamics 365 entities, automate data transfers, and ensure that external budget data is reflected in financial planning and reporting. The integration supports validation, error handling, and audit trails for compliance.

#### Integrate asset lease budgets from an external source into Dynamics 365 Finance (10.20.250.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Import budgeted asset-lease amounts from an external source so external lease plans are reflected as budget register entries in Finance.

Test cases:

- `10.20.250.600.100.100` Import external asset-lease budget amounts — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

## Reallocate asset budgets (10.20.275.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 10.2.1.1 Define capital investment plan
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps allows users to reallocate asset budgets in response to changing business needs, project delays, or cost overruns. The system supports budget transfers, tracks approvals, and maintains audit trails for compliance. Users can adjust allocations between projects, departments, or asset categories as required.

### Use Budget planning allocation rules to allocate budgets for assets in Dynamics 365 Finance (10.20.275.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget planning > Budget plans
- Menu item: $mi=BudgetPlanListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Budget planning allocation rules in Dynamics 365 Finance allow organizations to automate the distribution of asset budgets across departments, cost centers, or projects. These rules can be configured to allocate budget amounts based on predefined criteria such as percentage splits, historical usage, or strategic priorities. The allocation process is integrated with budget planning workflows, ensuring that asset budgets are distributed accurately and consistently, with full audit trails and approval processes.

#### Use Budget planning allocation rules to allocate fixed asset budgets in Dynamics 365 Finance (10.20.275.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget planning > Budget plans
- Menu item: $mi=BudgetPlanListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Configure and run budget planning allocation rules so a fixed asset budget is distributed across periods, dimensions, or entities according to the allocation method.

Test cases:

- `10.20.275.100.100.100` Allocate a fixed asset budget with an allocation rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer a fixed asset budget to another legal entity in Dynamics 365 Finance (10.20.275.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed asset budget
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Dynamics 365 Finance supports the transfer of fixed assets between legal entities through a formalized process that ensures compliance with accounting standards and tax regulations. The transfer process includes asset valuation, creation of transfer journals, and updates to asset records in both the sending and receiving entities. The system maintains audit trails, supports intercompany accounting, and can automate depreciation adjustments and capital contributions as required.

#### Transfer a fixed asset budget to another legal entity in Dynamics 365 Finance (10.20.275.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed asset budget
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the Fixed asset budget journal to move budgeted fixed asset amounts from one legal entity to another so the receiving entity carries the reallocated capital budget.

Test cases:

- `10.20.275.200.100.100` Post a Budget transfer in the journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.275.200.100.200` View a posted journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Adjust financial dimensions for a fixed asset in Dynamics 365 Finance (10.20.275.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Adjusting financial dimensions for a fixed asset in Dynamics 365 Finance enables organizations to update the accounting structure associated with an asset, such as cost center, department, or project codes. This process ensures that asset-related transactions are correctly attributed for reporting and analysis. Adjustments can be made through dedicated journals, with workflow-based approvals and full audit trails to support compliance and transparency.

#### Adjust financial dimensions for a fixed asset budget in Dynamics 365 Finance (10.20.275.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries > Budget register entries
- Menu item: $mi=BudgetTransactionListPage
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Adjust the financial dimensions on budgeted fixed asset amounts by editing the budget register entry so the budget aligns with the correct cost center or department dimensions.

Test cases:

- `10.20.275.300.100.100` Adjust financial dimensions on a fixed asset budget entry — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Adjust budget entries in the Fixed asset budget journal in Dynamics 365 Finance (10.20.275.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed asset budget
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

The Fixed asset budget journal in Dynamics 365 Finance allows users to adjust budget entries for fixed assets, including increasing or decreasing budget amounts, reallocating funds, or correcting errors. Adjustments are subject to workflow-based approvals and are fully integrated with financial reporting and budget control mechanisms. The system maintains audit trails for all changes, supporting compliance and financial oversight.

#### Adjust budget entries in the Fixed asset budget journal in Dynamics 365 Finance (10.20.275.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed asset budget
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the Fixed asset budget journal to adjust previously budgeted fixed asset amounts (increase or decrease) so the asset's budgeted values reflect the revised plan.

Test cases:

- `10.20.275.400.100.100` Post a Budget adjustment in the journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.275.400.100.200` View a posted journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Source assets (10.20.300.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports sourcing assets by enabling users to identify suppliers, request quotes, evaluate bids, and select vendors. The system integrates with procurement and supply chain modules to streamline sourcing and ensure compliance with purchasing policies. Users can manage vendor relationships, track sourcing activities, and document procurement decisions.

### Source the asset purchase requisition in Dynamics 365 Supply Chain Management (10.20.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions
- Menu item: $mi=PurchReqTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

In Dynamics 365 Supply Chain Management, sourcing an asset purchase requisition involves creating a formal request for the acquisition of an asset. The process starts with operations or authorized users submitting a purchase requisition, specifying asset details, justification, and required approvals. The requisition is routed through configurable workflow approvals, ensuring compliance with budget and authorization policies. Once approved, the requisition can be converted into a purchase order for procurement execution, with full audit trails and integration to asset and financial modules.

#### Source an asset through a purchase requisition in Dynamics 365 Supply Chain Management (10.20.300.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions
- Menu item: $mi=PurchReqTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Raise a purchase requisition for the asset to be acquired so the requirement is captured and routed for approval before a purchase order is created.

Test cases:

- `10.20.300.100.100.100` Create a purchase requisition for an asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.300.100.100.200` View the Purchase requisition record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Source the asset using purchase orders in Dynamics 365 Business Central (10.20.300.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

### Source the asset using a Request for Quotation (RFQ) in Dynamics 365 Supply Chain Management (10.20.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All requests for quotations
- Menu item: $mi=PurchRFQCaseTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

The RFQ process in Dynamics 365 Supply Chain Management enables organizations to solicit competitive bids from multiple vendors for asset purchases. Users can generate an RFQ from a purchase requisition or directly, define asset specifications, and invite selected vendors. Responses are collected, evaluated, and scored within the system. The winning bid is selected, and a purchase order is generated. The process supports compliance, transparency, and cost optimization, with full traceability and reporting.

#### Source an asset using a Request for Quotation in Dynamics 365 Supply Chain Management (10.20.300.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All requests for quotations
- Menu item: $mi=PurchRFQCaseTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Create a Request for Quotation (RFQ) to solicit vendor bids for the asset, then compare replies and award the RFQ to the selected vendor.

Test cases:

- `10.20.300.200.100.100` Create an RFQ for an asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.300.200.100.200` View the Request for quotation record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Source the asset using a Purchase Invoice in Dynamics 365 Business Central (10.20.300.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

### Source the asset using a purchase agreement contract in Dynamics 365 Supply Chain Management (10.20.300.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > Purchase agreements
- Menu item: $mi=PurchAgreementListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Purchase agreements in Dynamics 365 Supply Chain Management allow organizations to negotiate long-term contracts with vendors for asset procurement. These agreements specify terms, pricing, quantities, and validity periods. When sourcing assets, purchase orders can be generated directly from the agreement, ensuring compliance with negotiated terms and streamlining procurement. The system tracks agreement utilization, monitors compliance, and supports renewals or renegotiations.

#### Source an asset using a purchase agreement in Dynamics 365 Supply Chain Management (10.20.300.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > Purchase agreements
- Menu item: $mi=PurchAgreementListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Create a purchase agreement (contract) with the vendor for the asset so release orders can be drawn against the agreed price and terms.

Test cases:

- `10.20.300.300.100.100` Create a purchase agreement for an asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.300.300.100.200` View the Purchase agreement record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Source the asset using FA-G/L Journal in Dynamics 365 Business Central (10.20.300.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

### Manually source assets with Dynamics 365 Supply Chain Management in Dynamics 365 Supply Chain Management (10.20.300.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Manual sourcing in Dynamics 365 Supply Chain Management refers to the direct creation of purchase orders for asset acquisition without a preceding requisition, RFQ, or purchase agreement. This process is typically used for urgent, low-value, or exceptional purchases. Users enter asset details, select vendors, and route the order for approval as required. Manual sourcing provides flexibility but may bypass standard controls and audit trails.

#### Manually source an asset with a purchase order in Dynamics 365 Supply Chain Management (10.20.300.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Manually create a purchase order for the asset directly (without a requisition or agreement) so the asset is procured and later capitalized as a fixed asset.

Test cases:

- `10.20.300.400.100.100` Create a purchase order for an asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.300.400.100.200` View the Purchase order record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually source assets in Dynamics 365 Business Central (10.20.300.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

## Purchase assets (10.20.400.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 Finance and Operations enables organizations to purchase assets through integrated procurement processes. Users can create purchase requisitions, route them for approval, generate purchase orders, and manage vendor relationships. The system supports tracking of asset-related expenditures, automates invoice matching, and ensures compliance with financial controls. Asset records are created upon receipt, linking procurement and financial modules for seamless asset lifecycle management.

### Purchase assets using a P-Card purchase in Dynamics 365 Supply Chain Management (10.20.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

P-Card (Procurement Card) purchases in Dynamics 365 Supply Chain Management enable users to acquire assets directly using company-issued credit cards. The process involves capturing P-Card transactions, associating them with asset records, and routing them for reconciliation and approval. P-Card purchases are typically used for low-value, urgent, or decentralized acquisitions. The system integrates with expense management and financial modules, ensuring proper allocation, auditability, and compliance with company policies.

#### Purchase an asset using a procurement card (P-Card) in Dynamics 365 Supply Chain Management (10.20.400.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Record an asset purchase paid with a procurement card so the P-Card transaction is reconciled and the asset is capitalized.

Test cases:

- `10.20.400.100.100.100` Record an asset purchase paid by procurement card — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.400.100.100.200` View the P-Card purchase record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Purchase assets using a purchase order in Dynamics 365 Supply Chain Management (10.20.400.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Purchasing assets via purchase orders in Dynamics 365 Supply Chain Management is a structured process where users create and submit purchase orders for asset acquisition. The process includes specifying asset details, selecting vendors, routing for approval, and tracking order fulfillment. Purchase orders are integrated with asset management, financials, and procurement modules, ensuring compliance with budget controls, approval hierarchies, and audit requirements. The system supports receipt of goods, invoice matching, and automatic asset registration upon receipt.

#### Purchase an asset using a purchase order in Dynamics 365 Supply Chain Management (10.20.400.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Create and confirm a purchase order for the asset, receive the product, and post the vendor invoice so the asset is capitalized as a fixed asset.

Test cases:

- `10.20.400.200.100.100` Purchase an asset with a purchase order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.400.200.100.200` View the Purchase order record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure organization-wide fixed asset identifier in Dynamics 365 Finance (10.20.400.200.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Fixed assets > Organization-wide fixed asset identifiers
- Menu item: AssetGroupGlobalMapping
- Functional area: Functional areas > Operations > Procurement > Procurement

Create and configure organization-wide fixed asset identifier in Dynamics 365 Finance is performed by the administrators responsible for Organization-wide fixed asset identifiers when the business needs to review or maintain this surface. Open Procurement and sourcing > Setup > Fixed assets > Organization-wide fixed asset identifiers from the home page. Relevant captured information includes Organization-wide fixed asset identifier, Name, Fixed asset group, Legal entity. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Organization-wide fixed asset identifier, Name, Fixed asset group, Legal entity is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Organization-wide fixed asset identifier, Name, Fixed asset group, Legal entity values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `10.20.400.200.910.100` Create organization-wide fixed asset identifier — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > Fixed assets > Organization-wide fixed asset identifiers. Use an authorized test context and project-supplied values when a record is required. Objective: Create organization-wide fixed asset identifier. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `10.20.400.200.910.200` View organization-wide fixed asset identifier — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > Fixed assets > Organization-wide fixed asset identifiers. Use an authorized test context and project-supplied values when a record is required. Objective: View organization-wide fixed asset identifier. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `10.20.400.200.910.300` Delete organization-wide fixed asset identifier — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > Fixed assets > Organization-wide fixed asset identifiers. Use an authorized test context and project-supplied values when a record is required. Objective: Delete organization-wide fixed asset identifier. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Purchase assets using a purchase order in Dynamics 365 Business Central (10.20.400.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

### Purchase assets using a purchase order in Dynamics 365 Field Service (10.20.400.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Procurement > Procurement

### Purchase assets using project purchase orders in Dynamics 365 Project Operations (10.20.400.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Procurement > Procurement

Project purchase orders in Dynamics 365 Project Operations allow organizations to acquire assets specifically for projects. The process involves creating POs linked to project records, ensuring that asset costs are allocated to the correct project and tracked for budgeting and reporting. Project POs support approval workflows, integration with project accounting, and asset management, providing visibility into project-related asset expenditures and supporting project cost control.

## Produce assets (10.20.500.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports asset production through manufacturing and project management modules. Users can initiate production orders, manage bills of materials (BOM), track labor and material costs, and record asset completion. The system integrates with inventory and fixed asset modules, allowing produced assets to be capitalized and tracked throughout their lifecycle.

### Design an asset using bills of materials in Dynamics 365 Supply Chain Management (10.20.500.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: $mi=BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering

Designing an asset using bills of materials (BOM) in Dynamics 365 Supply Chain Management involves defining the structure and components required to build an asset. Users create a BOM that lists all raw materials, subassemblies, and resources needed for the asset. This BOM serves as the blueprint for production, supporting version control, engineering change management, and integration with production and inventory processes.

#### Design an asset using bills of materials in Dynamics 365 Supply Chain Management (10.20.500.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: $mi=BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Bills of materials page, create the BOM that defines the components used to build the asset. The BOM is approved and used by the BOM/production journal that produces the asset from inventory.

Test cases:

- `10.20.500.100.100.100` Create a bill of materials for the asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.500.100.100.200` Approve the bill of materials — Test type: Approve. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.500.100.100.300` View a bill of materials — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a BOM Journal to product an asset from inventory in Dynamics 365 Supply Chain Management (10.20.500.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

A BOM Journal in Dynamics 365 Supply Chain Management is used to record the consumption of inventory items and the production of finished goods based on a BOM. This process allows users to manually issue components from inventory and receive the finished asset into stock, updating inventory balances and supporting traceability for asset creation.

#### Produce an asset from inventory using a BOM journal in Dynamics 365 Supply Chain Management (10.20.500.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the fixed assets journal to capitalize an asset that is produced from inventory components consumed through the BOM, recording the acquisition value on the asset book.

Test cases:

- `10.20.500.200.100.100` Post a Acquisition (from BOM/inventory) in the journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.500.200.100.200` View a posted journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use an Inventory to fixed asset journal to convert on hand inventory to an asset in Dynamics 365 Supply Chain Management (10.20.500.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

The Inventory to Fixed Asset Journal in Dynamics 365 Supply Chain Management enables users to transfer the value of on-hand inventory items to fixed assets. This process is used when inventory items are assembled or repurposed for long-term use, ensuring that the cost is capitalized and the asset is registered in the fixed asset module.

#### Convert inventory to a fixed asset using the Inventory to fixed asset journal in Dynamics 365 Supply Chain Management (10.20.500.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the fixed assets journal to convert an inventory item into a fixed asset, moving the value from inventory to the asset book as an acquisition.

Test cases:

- `10.20.500.300.100.100` Post a Acquisition (inventory conversion) in the journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.500.300.100.200` View a posted journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create product production orders to produce assets in Dynamics 365 Supply Chain Management (10.20.500.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing

Product production orders in Dynamics 365 Supply Chain Management are used to manage the end-to-end process of manufacturing assets. Users create production orders specifying the asset to be produced, the BOM, and routing. The system tracks material consumption, labor, overhead, and production progress, culminating in the receipt of the finished asset and automatic updates to inventory and financial records.

#### Produce an asset with a production order in Dynamics 365 Supply Chain Management (10.20.500.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing

Create a production order to manufacture the asset, then process it through estimation, release, start, and report-as-finished so the finished asset can be capitalized.

Test cases:

- `10.20.500.400.100.100` Create a production order to build an asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.500.400.100.200` View the Production order record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Lease assets (10.20.600.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps enables organizations to lease assets by managing lease agreements, tracking lease terms, and automating payment schedules. The system supports both finance and operating leases, integrates with fixed asset and financial modules, and ensures compliance with accounting standards. Users can record lease acquisitions, monitor lease obligations, and manage end-of-lease activities.

### Define lease contracts for long-term leases with Dynamics 365 Finance (10.20.600.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Defining long-term lease contracts in Dynamics 365 Finance involves creating detailed lease records for assets with extended lease periods. The process includes entering contract terms, payment schedules, start and end dates, renewal options, and accounting parameters. The system supports compliance with IFRS 16/ASC 842, automates recognition of right-of-use assets and lease liabilities, and integrates with asset management and financial reporting.

#### Define a lease contract for a long-term lease in Dynamics 365 Finance (10.20.600.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book that records a long-term (finance/ASC 842 or IFRS 16) lease contract, capturing the term, fair value, useful life, and implicit rate that drive the right-of-use asset and lease liability.

Test cases:

- `10.20.600.100.100.100` Create a lease book for a long-term lease — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.600.100.100.200` View a a long-term lease lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define lease contracts for low value leases with Dynamics 365 Finance (10.20.600.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Low value lease contracts in Dynamics 365 Finance are set up for assets below a defined capitalization threshold. The process allows users to record lease terms, payment schedules, and asset details, while applying simplified accounting treatment as permitted by standards. The system supports exclusion from right-of-use asset recognition and streamlines reporting for low value leases.

#### Define a lease contract for a low value lease in Dynamics 365 Finance (10.20.600.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book for a low-value lease and apply the low-value exemption so the lease is expensed rather than capitalized.

Test cases:

- `10.20.600.200.100.100` Create a lease book for a low value lease — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.600.200.100.200` View a a low value lease lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define lease contracts for operational leases with Dynamics 365 Finance (10.20.600.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Operational lease contracts in Dynamics 365 Finance are created for assets leased under operating lease arrangements. Users enter contract terms, payment schedules, and asset details, with the system supporting proper accounting treatment, expense recognition, and integration with asset management. The process includes tracking lease renewals, terminations, and compliance with accounting standards.

#### Define a lease contract for an operational lease in Dynamics 365 Finance (10.20.600.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book that classifies the lease as operating under US GAAP so the lease posts operating lease expense.

Test cases:

- `10.20.600.300.100.100` Create a lease book for an operating lease — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.600.300.100.200` View a an operating lease lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define lease contracts for short-term leases with Dynamics 365 Finance (10.20.600.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Short-term lease contracts in Dynamics 365 Finance are set up for assets leased for periods less than 12 months. The process includes entering contract terms, payment schedules, and asset details, with simplified accounting treatment and exclusion from right-of-use asset recognition. The system supports tracking, renewal, and reporting for short-term leases.

#### Define a lease contract for a short-term lease in Dynamics 365 Finance (10.20.600.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book for a short-term lease and apply the short-term exemption so the lease is expensed rather than capitalized.

Test cases:

- `10.20.600.400.100.100` Create a lease book for a short-term lease — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.600.400.100.200` View a a short-term lease lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define lease contracts for financial leases with Dynamics 365 Finance (10.20.600.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Financial lease contracts in Dynamics 365 Finance are created for assets leased under finance lease arrangements, where the risks and rewards of ownership are transferred. The process includes entering contract terms, payment schedules, asset details, and accounting parameters. The system automates recognition of right-of-use assets, lease liabilities, and supports depreciation, interest calculation, and compliance with accounting standards.

#### Define a lease contract for a financial lease in Dynamics 365 Finance (10.20.600.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book that classifies the lease as a finance lease so it capitalizes a right-of-use asset and lease liability with interest and amortization.

Test cases:

- `10.20.600.500.100.100` Create a lease book for a finance lease — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.600.500.100.200` View a a finance lease lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Install and commission assets (10.20.700.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.2.4 Manage asset construction
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports installation and commissioning of assets by enabling users to track installation activities, manage commissioning checklists, and record asset readiness. The system integrates with project management and maintenance modules, ensuring assets are properly installed, tested, and ready for use. Commissioning status is updated in the asset record, supporting compliance and operational readiness.

### Install assets in the asset management module of Dynamics 365 Supply Chain Management (10.20.700.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Install assets
- Menu item: $mi=EntAssetObjectItem
- Functional area: Functional areas > Operations > Production > Maintenance

#### Install assets in the asset management module of Dynamics 365 Supply Chain Management (10.20.700.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Install assets
- Menu item: $mi=EntAssetObjectItem
- Functional area: Functional areas > Operations > Production > Maintenance

In Asset management, install (commission) a maintenance asset by selecting the product item so the asset is created with its type, model, and manufacturer and is ready for maintenance work.

Test cases:

- `10.20.700.100.100.100` Install (commission) a maintenance asset in Asset management — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.700.100.100.200` View an installed maintenance asset — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain scenario parameter in Dynamics 365 Supply Chain Management (10.20.700.100.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Sensor Data Intelligence > Scenario parameters
- Menu item: EntAssetIoTScenarioParameters
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove scenario parameter setup using the captured Scenario parameters page. Configure and maintain Scenario parameters.

Test cases:

- `10.20.700.100.510.100` Update scenario parameter — Perform the profile-supported operation **Update scenario parameter** on the cached Scenario parameters page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.700.100.510.200` View scenario parameter — Perform the profile-supported operation **View scenario parameter** on the cached Scenario parameters page. Stay within captured controls and stop at uninspected dialog boundaries.

### Capitalize assets in the asset management module of Dynamics 365 Business Central (10.20.700.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

### Install assets in Dynamics 365 Field Service (10.20.700.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

This process leverages the Asset Management module in Dynamics 365 Supply Chain Management to install assets using mobile devices. Technicians or warehouse staff use mobile apps or handheld devices to scan, record, and update asset installation activities in real time. The system supports guided workflows for asset registration, location assignment, commissioning, and status updates. Integration with work orders, inventory, and maintenance schedules ensures accurate tracking and seamless transition from acquisition to operational readiness.

### Install assets using the module device with Dynamics 365 Field Service (10.20.700.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

### Install assets manually with Dynamics 365 Supply Chain Management in Dynamics 365 Supply Chain Management (10.20.700.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Install assets
- Menu item: $mi=EntAssetObjectItem
- Functional area: Functional areas > Operations > Production > Maintenance

#### Install assets manually with Dynamics 365 Supply Chain Management (single asset) (10.20.700.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Install assets
- Menu item: $mi=EntAssetObjectItem
- Functional area: Functional areas > Operations > Production > Maintenance

Manually install a single maintenance asset from a product item, entering its asset type, model, and manufacturer so the asset can carry maintenance jobs.

Test cases:

- `10.20.700.400.100.100` Install (commission) a maintenance asset manually — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.700.400.100.200` View an installed maintenance asset — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Install assets manually with Dynamics 365 Supply Chain Management (10.20.700.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Install assets
- Menu item: $mi=EntAssetObjectItem
- Functional area: Functional areas > Operations > Production > Maintenance

Manual asset installation in Dynamics 365 Supply Chain Management involves users entering asset details, installation location, and commissioning status directly into the system. The process includes creating or updating asset records, assigning locations, and marking assets as operational. Users may link installation activities to work orders, inventory transactions, and maintenance plans. The system supports manual workflows for tracking installation progress, ensuring assets are properly registered and ready for use.

#### Install assets manually with Dynamics 365 Supply Chain Management (from inventory item) (10.20.700.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Install assets
- Menu item: $mi=EntAssetObjectItem
- Functional area: Functional areas > Operations > Production > Maintenance

Manually install a maintenance asset from an on-hand inventory item, capturing the asset type, model, and manufacturer so the physical asset becomes a maintenance asset.

Test cases:

- `10.20.700.500.100.100` Install (commission) a maintenance asset from an inventory item — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.700.500.100.200` View an installed maintenance asset — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Record fixed asset acquisitions (10.20.800.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.3 Perform fixed-asset accounting
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps allows users to record fixed asset acquisitions by capturing asset details, linking to purchase or production orders, and assigning asset numbers. The system supports capitalization, depreciation setup, and integration with financial reporting. Asset records are enriched with attributes such as acquisition date, cost, and location, supporting lifecycle management and compliance.

### Record asset acquisitions through a General journal in Dynamics 365 Finance (10.20.800.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Asset financials

This process allows users to record asset acquisitions by posting entries directly in the General journal. Users manually enter asset details, acquisition amounts, and relevant financial dimensions. The system supports linking journal lines to asset records, ensuring proper capitalization and integration with the general ledger.

#### Record an asset acquisition through a General journal in Dynamics 365 Finance (10.20.800.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the General journals page, create a general journal and post an acquisition line for the fixed asset so the asset is capitalized with its acquisition value and offset account.

Test cases:

- `10.20.800.100.100.100` Post a fixed asset acquisition in a general journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.800.100.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record asset acquisitions through a General journal in Dynamics 365 Business Central (10.20.800.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

### Record asset acquisitions through a Fixed assets journal in Dynamics 365 Finance (10.20.800.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Fixed assets journals provide a dedicated interface for recording asset acquisitions, transfers, and adjustments. Users select asset records, enter acquisition details, and post transactions directly to the fixed asset module. The system ensures compliance with capitalization policies and integrates with financial reporting.

#### Record an asset acquisition through a Fixed assets journal in Dynamics 365 Finance (10.20.800.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the Fixed assets journal to post an acquisition for the fixed asset, capitalizing its acquisition value directly on the asset book.

Test cases:

- `10.20.800.200.100.100` Post a Acquisition in the journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.800.200.100.200` View a posted journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record asset acquisitions through an Accounts payable Invoice journal in Dynamics 365 Finance (10.20.800.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal
- Menu item: $mi=LedgerJournalTableVend
- Functional area: Functional areas > Finance > Accounting > Asset financials

This process enables users to record asset acquisitions by linking accounts payable invoices to asset records. When an invoice for an asset purchase is posted, the system updates the asset record with acquisition cost and relevant details, ensuring accurate financial and asset tracking.

#### Record an asset acquisition through Accounts payable in Dynamics 365 Finance (10.20.800.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal
- Menu item: $mi=LedgerJournalTableVend
- Functional area: Functional areas > Finance > Accounting > Asset financials

Post a vendor invoice in Accounts payable that acquires the fixed asset, so the asset is capitalized and the vendor liability is recorded at the same time.

Test cases:

- `10.20.800.300.100.100` Post a vendor invoice that acquires a fixed asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.800.300.100.200` View the AP invoice journal record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record asset acquisitions through an Accounts payable Invoice journal in Dynamics 365 Business Central (10.20.800.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

### Use acquisitions proposals in Fixed asset journals to acquire assets received through purchasing in Dynamics 365 Finance (10.20.800.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Acquisition proposals automate the creation of fixed asset journal entries for assets received through purchasing. The system generates proposals based on received purchase orders, allowing users to review, adjust, and post acquisitions efficiently. This ensures seamless integration between procurement and asset management.

#### Use acquisition proposals in the Fixed assets journal in Dynamics 365 Finance (10.20.800.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed assets journal, run the acquisition proposal to automatically generate acquisition lines for fixed assets that have a status of Not yet acquired, then validate and post.

Test cases:

- `10.20.800.400.100.100` Post a Acquisition (proposal) in the journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.800.400.100.200` View a posted journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use acquisitions proposals in Fixed asset journals to acquire assets received through purchasing in Dynamics 365 Business Central (10.20.800.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

### Automatically acquire asset during receipt or invoice of a purchase order in Dynamics 365 Finance (10.20.800.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets; Fixed assets > Setup > Fixed assets parameters
- Menu item: $mi=AssetParameters; $mi=AssetTable
- Functional area: Functional areas > Operations > Procurement > Procurement

Dynamics 365 finance and operations apps can automatically create and capitalize asset records when a purchase order is received or invoiced. The system links PO lines to asset records, updates acquisition cost, and marks the asset as acquired, reducing manual intervention and ensuring timely financial recognition.

#### Configure automatic fixed asset acquisition on purchase receipt in Dynamics 365 Finance (10.20.800.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed assets parameters
- Menu item: $mi=AssetParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

On the Fixed assets parameters page, enable the option that automatically creates and acquires a fixed asset when a purchase order product receipt (or invoice) is posted, so procurement directly capitalizes the asset.

Test cases:

- `10.20.800.500.100.100` Enable automatic acquisition from purchasing — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.800.500.100.200` View the automatic acquisition settings — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a fixed assets parameter in Dynamics 365 Finance (10.20.800.500.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed assets parameters
- Menu item: AssetParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Fixed assets parameters profile to create and configure a fixed assets parameter in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.20.800.500.110.100` Update fixed assets parameter — Perform the profile-supported operation: Update fixed assets parameter. Do not infer continuation beyond captured controls.
- `10.20.800.500.110.200` View fixed assets parameter — Perform the profile-supported operation: View fixed assets parameter. Do not infer continuation beyond captured controls.

#### Maintain number sequences settings for a fixed assets parameter in Dynamics 365 Finance (10.20.800.500.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed assets parameters
- Menu item: AssetParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Fixed assets parameters profile to maintain number sequences settings for a fixed assets parameter in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.20.800.500.120.100` Update number sequences settings for fixed assets parameter — Perform the profile-supported operation: Update number sequences settings for fixed assets parameter. Do not infer continuation beyond captured controls.
- `10.20.800.500.120.200` View number sequences settings for fixed assets parameter — Perform the profile-supported operation: View number sequences settings for fixed assets parameter. Do not infer continuation beyond captured controls.

#### Maintain shared setting settings for a fixed assets parameter in Dynamics 365 Finance (10.20.800.500.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed assets parameters
- Menu item: AssetParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Fixed assets parameters profile to maintain shared setting settings for a fixed assets parameter in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.20.800.500.130.100` Update shared setting settings for fixed assets parameter — Perform the profile-supported operation: Update shared setting settings for fixed assets parameter. Do not infer continuation beyond captured controls.
- `10.20.800.500.130.200` View shared setting settings for fixed assets parameter — Perform the profile-supported operation: View shared setting settings for fixed assets parameter. Do not infer continuation beyond captured controls.

#### Maintain maintenance settings for a fixed assets parameter in Dynamics 365 Finance (10.20.800.500.140)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed assets parameters
- Menu item: AssetParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Fixed assets parameters profile to maintain maintenance settings for a fixed assets parameter in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.20.800.500.140.100` Update maintenance settings for fixed assets parameter — Perform the profile-supported operation: Update maintenance settings for fixed assets parameter. Do not infer continuation beyond captured controls.
- `10.20.800.500.140.200` View maintenance settings for fixed assets parameter — Perform the profile-supported operation: View maintenance settings for fixed assets parameter. Do not infer continuation beyond captured controls.

#### Verify the automatically acquired fixed asset in Dynamics 365 Finance (10.20.800.500.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Operations > Procurement > Procurement

On the Fixed assets page, confirm that the asset created from the purchase receipt shows an Acquired status with the acquisition value from the purchase.

Test cases:

- `10.20.800.500.200.100` View the acquired fixed asset — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Automatically acquire asset during receipt or invoice of a purchase order in Dynamics 365 Business Central (10.20.800.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

### Manually create an asset for maintenance operations in Dynamics 365 Supply Chain Management (10.20.800.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Active assets
- Menu item: $mi=EntAssetObjectTable
- Functional area: Functional areas > Operations > Production > Maintenance

Users can manually create asset records in Supply Chain Management for maintenance operations, such as tracking equipment, tools, or components requiring service. The system supports manual entry of asset details, location, and maintenance schedules, integrating with work orders and asset management.

#### Manually create an asset for maintenance operations in Dynamics 365 Supply Chain Management (10.20.800.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Active assets
- Menu item: $mi=EntAssetObjectTable
- Functional area: Functional areas > Operations > Production > Maintenance

Manually create a maintenance asset record in Asset management (not tied to a purchase) so the physical asset can be tracked and receive maintenance work orders.

Test cases:

- `10.20.800.600.100.100` Manually create a maintenance asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.800.600.100.200` View the maintenance asset record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain asset criticality in Dynamics 365 Supply Chain Management (10.20.800.600.510)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset criticalities
- Menu item: EntAssetObjectCriticality
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove asset criticality setup using the captured Asset criticalities page. Asset criticalities assign a criticality value to assets or asset contexts so maintenance work reflects the operational consequence of an asset being unavailable. The assigned criticality is transferred to work orders and contributes to work order criticality during scheduling; it is not intended to be changed independently on the work order.

Before assigning criticalities, define the organization's criticality types and scoring factors. Establish which functional locations, asset types, manufacturers, models, or individual assets require differentiated assignments and agree on governance with maintenance and operations owners. Use the most specific assignment needed to represent business impact without creating contradictory or redundant rules.

The resulting value is consumed when work orders are created and prioritized for scheduling, helping distinguish maintenance that has greater production or productivity impact. Validate by assigning different criticality contexts to representative assets, creating work orders, and confirming the inherited criticality and scheduling score behave as intended. Review assignments when assets move, production dependencies change, equipment is replaced, or risk assessments are updated because stale criticality can distort maintenance priorities.

Test cases:

- `10.20.800.600.510.100` Create asset criticality — Perform the profile-supported operation **Create asset criticality** on the cached Asset criticalities page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.510.200` Update asset criticality — Perform the profile-supported operation **Update asset criticality** on the cached Asset criticalities page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.510.300` View asset criticality — Perform the profile-supported operation **View asset criticality** on the cached Asset criticalities page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.510.400` Delete asset criticality — Perform the profile-supported operation **Delete asset criticality** on the cached Asset criticalities page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain maintenance downtime reason code in Dynamics 365 Supply Chain Management (10.20.800.600.520)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Maintenance downtime reason codes
- Menu item: EntAssetProductionStopType
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove maintenance downtime reason code setup using the captured Maintenance downtime reason codes page. Maintenance downtime reason codes classify why an asset or production machine was unavailable during maintenance. They provide a consistent vocabulary for distinguishing planned stops, breakdowns, and other causes when downtime is registered against the asset selected on a work order.

Before configuration, agree the reason categories needed for maintenance and production analysis, their naming convention, and the ownership process for adding or retiring values. Keep reasons mutually understandable and avoid duplicate codes that describe the same operational cause. Coordinate the list with work order practices and with the teams responsible for production availability and maintenance performance reporting.

The codes are selected when maintenance downtime registrations are created and therefore affect how asset stoppages can be reviewed and compared. Validate each code by recording representative planned and unplanned downtime for an asset on a work order and confirming that users can select the intended reason and interpret it consistently in downtime records. Review the list when maintenance strategies, production-loss classifications, equipment populations, or reporting requirements change; uncontrolled changes can fragment historical analysis and obscure recurring causes of lost availability.

Test cases:

- `10.20.800.600.520.100` Create maintenance downtime reason code — Perform the profile-supported operation **Create maintenance downtime reason code** on the cached Maintenance downtime reason codes page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.520.200` Update maintenance downtime reason code — Perform the profile-supported operation **Update maintenance downtime reason code** on the cached Maintenance downtime reason codes page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.520.300` View maintenance downtime reason code — Perform the profile-supported operation **View maintenance downtime reason code** on the cached Maintenance downtime reason codes page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.520.400` Delete maintenance downtime reason code — Perform the profile-supported operation **Delete maintenance downtime reason code** on the cached Maintenance downtime reason codes page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain worker in Dynamics 365 Supply Chain Management (10.20.800.600.530)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Workers
- Menu item: EntAssetWorker
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove worker setup using the captured Workers page. Maintenance workers identify the people who can participate in Asset management maintenance processes. The setup connects workers to maintenance planning context, including functional-location coverage, and provides the worker records used by scheduling, preferred-worker rules, responsible-worker rules, and maintenance worker groups.

Before configuration, establish the underlying worker records and determine which people are eligible to perform or oversee maintenance. Align workers with their functional locations, calendars, skills, competencies, and organizational responsibilities where those capabilities are used by the scheduling design. Assign governance for onboarding, role changes, availability changes, and removal so the maintenance resource list remains current.

Maintenance worker records are consumed when work orders are planned and scheduled and when preferred or responsible resources are derived. Validate by adding a representative maintenance worker, associating the worker with the intended location or group, and confirming that the worker is available for the expected scheduling and responsibility scenarios. Review records when employment, shift calendars, qualifications, team membership, or location coverage changes. Stale worker setup can produce poor scheduling choices or direct responsibility to people who no longer perform the role.

Test cases:

- `10.20.800.600.530.100` Create worker — Perform the profile-supported operation **Create worker** on the cached Workers page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.530.200` Update worker — Perform the profile-supported operation **Update worker** on the cached Workers page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.530.300` View worker — Perform the profile-supported operation **View worker** on the cached Workers page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.20.800.600.530.400` Delete worker — Perform the profile-supported operation **Delete worker** on the cached Workers page. Stay within captured controls and stop at uninspected dialog boundaries.

### Manually create an asset for maintenance operations in Dynamics 365 Business Central (10.20.800.601)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Maintenance

### Manually create assets for servicing operations in Dynamics 365 Field Service (10.20.800.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

## Record asset lease right-of-use (10.20.900.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3 Perform fixed-asset accounting
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports recording asset lease right-of-use by capturing lease details, calculating right-of-use asset values, and integrating with financial reporting for compliance with accounting standards (e.g., IFRS 16, ASC 842). The system automates recognition of lease liabilities, amortization schedules, and updates asset records accordingly.

### Record asset lease right-of-use and liability in Dynamics 365 Finance (10.20.900.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

This process enables organizations to recognize and manage asset lease right-of-use (ROU) assets and corresponding lease liabilities in compliance with accounting standards such as IFRS 16 and ASC 842. In Dynamics 365 Finance, users create lease contracts, input lease terms (including payment schedules, interest rates, and asset details), and the system automatically calculates the present value of lease payments. Upon activation, Dynamics 365 posts the initial recognition of the ROU asset and lease liability to the general ledger, schedules periodic lease payments, and manages subsequent accounting events such as remeasurements, modifications, and terminations. The system supports detailed reporting, amortization schedules, and integration with fixed asset and financial modules to ensure accurate financial statements and compliance.

#### Record the right-of-use asset and lease liability initial recognition in Dynamics 365 Finance (10.20.900.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book and confirm the initial recognition so Asset leasing posts the right-of-use asset and the lease liability at the present value of the lease payments.

Test cases:

- `10.20.900.100.100.100` Create the lease book for initial recognition — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.900.100.100.200` Confirm and post initial recognition — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.20.900.100.100.300` View the lease book and schedule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
