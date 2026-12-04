# Develop business strategy (50.15.000.000)

End-to-end process: **Forecast to plan** (50.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Copilot Cowork
- APQC: 3.5 Develop and manage sales plans
- Functional area: Business process catalog > Forecast to plan


## Conduct current state analysis (50.15.100.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

In Dynamics 365 finance and operations apps, conducting a current state analysis is the foundational step in the Forecast to Plan process. The system enables organizations to capture and visualize their existing operational landscape, including inventory levels, supply chain flows, procurement practices, and financial health. Through integrated dashboards and reporting, users can assess baseline performance, identify bottlenecks, and understand resource utilization. This analysis informs strategic planning by providing a clear, data-driven picture of where the organization stands, setting the stage for targeted improvements and future growth.

### Conduct current state analysis in Dynamics 365 Finance (50.15.100.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

## Set strategic goals and incentives (50.15.200.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Within Dynamics 365 finance and operations apps, identifying strategic initiatives involves leveraging analytics and scenario modeling to pinpoint projects and programs that advance organizational priorities. The system facilitates initiative tracking, resource allocation, and progress monitoring, ensuring that each initiative is aligned with overall business strategy and delivers measurable value.

### Establish organizational goals and key performance indicators (KPI) in Dynamics 365 Supply Chain Management (50.15.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Calculate contribution margins for profitability assessment in Dynamics 365 Supply Chain Management (50.15.200.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Forecast revenue based on market trends and historical data in Dynamics 365 Supply Chain Management (50.15.200.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Use a bottom up approach for forecasting revenue in Dynamics 365 Supply Chain Management (50.15.200.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

## Identify strategic initiatives (50.15.300.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Within Dynamics 365 finance and operations apps, identifying strategic initiatives involves leveraging analytics and scenario modeling to pinpoint projects and programs that advance organizational priorities. The system facilitates initiative tracking, resource allocation, and progress monitoring, ensuring that each initiative is aligned with overall business strategy and delivers measurable value.

### Strategically plan investments in capital assets in Dynamics 365 Supply Chain Management (50.15.300.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

## Develop long-range plan (50.15.400.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps supports long-range planning by integrating financial, operational, and supply chain data into multi-year forecasts and scenario analyses. Users can model growth trajectories, investment needs, and market shifts, ensuring that the organization is prepared for future challenges and opportunities.

### Develop long-range plan in Dynamics 365 Supply Chain Management (50.15.400.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

#### Create and configure period allocation category in Dynamics 365 Finance (50.15.400.100.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory and warehouse management> Setup> Forecast> Period allocation categories
- Menu item: ForecastLedgerAllocateKey
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Use the captured Period allocation categories surface to create and configure period allocation category in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.15.400.100.610.100` Create period allocation category — Prerequisite: open the cached Period allocation categories page and perform one profile-supported objective: Create period allocation category. Do not infer continuation beyond captured controls.
- `50.15.400.100.610.200` View period allocation category — Prerequisite: open the cached Period allocation categories page and perform one profile-supported objective: View period allocation category. Do not infer continuation beyond captured controls.
- `50.15.400.100.610.300` Copy — Prerequisite: open the cached Period allocation categories page and perform one profile-supported objective: Copy. Do not infer continuation beyond captured controls.
- `50.15.400.100.610.400` Delete period allocation category — Prerequisite: open the cached Period allocation categories page and perform one profile-supported objective: Delete period allocation category. Do not infer continuation beyond captured controls.

#### Create and configure vendor group in Dynamics 365 Finance (50.15.400.100.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Forecasting > Manual forecast entry > Vendor groups
- Menu item: ForecastVendGroup
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Use the captured Vendor groups surface to create and configure vendor group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.15.400.100.620.100` View vendor group — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: View vendor group. Do not infer continuation beyond captured controls.
- `50.15.400.100.620.200` Entry — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: Entry. Do not infer continuation beyond captured controls.
- `50.15.400.100.620.300` Open in Microsoft Office — Prerequisite: open the cached Vendor groups page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Create and configure reduction key in Dynamics 365 Finance (50.15.400.100.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Reduction keys
- Menu item: ReqReduceKey
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Use the captured Reduction keys surface to create and configure reduction key in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.15.400.100.630.100` Create reduction key — Prerequisite: open the cached Reduction keys page and perform one profile-supported objective: Create reduction key. Do not infer continuation beyond captured controls.
- `50.15.400.100.630.200` View reduction key — Prerequisite: open the cached Reduction keys page and perform one profile-supported objective: View reduction key. Do not infer continuation beyond captured controls.
- `50.15.400.100.630.300` Wizard — Prerequisite: open the cached Reduction keys page and perform one profile-supported objective: Wizard. Do not infer continuation beyond captured controls.
- `50.15.400.100.630.400` Add — Prerequisite: open the cached Reduction keys page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `50.15.400.100.630.500` Remove — Prerequisite: open the cached Reduction keys page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.

#### Create and configure outlier removal in Dynamics 365 Finance (50.15.400.100.640)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Demand forecasting > Outlier removal
- Menu item: ReqDemPlanOutlierQuerySetup
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Use the captured Outlier removal surface to create and configure outlier removal in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.15.400.100.640.100` Create outlier removal — Prerequisite: open the cached Outlier removal page and perform one profile-supported objective: Create outlier removal. Do not infer continuation beyond captured controls.
- `50.15.400.100.640.200` View outlier removal — Prerequisite: open the cached Outlier removal page and perform one profile-supported objective: View outlier removal. Do not infer continuation beyond captured controls.
- `50.15.400.100.640.300` Delete outlier removal — Prerequisite: open the cached Outlier removal page and perform one profile-supported objective: Delete outlier removal. Do not infer continuation beyond captured controls.

### Develop long-range plan with Demand Planning in Dynamics 365 Supply Chain Management (50.15.400.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

## Analyze and mitigate risks (50.15.500.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Supply Chain Management; Copilot Cowork
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Risk analysis in Dynamics 365 finance and operations apps leverages real-time data and predictive analytics to identify vulnerabilities across the supply chain, financial operations, and market environment. The system enables users to assess risk exposure, model mitigation strategies, and monitor risk indicators, supporting proactive decision-making.

### Analyze and mitigate risks in Dynamics 365 Supply Chain Management (50.15.500.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

### Monitor market intelligence and recommend planning actions with Copilot Cowork (50.15.500.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Strategy and planning teams use Copilot Cowork to monitor market, competitor, regulatory filing, and news signals on a recurring schedule and assess how they affect current plans. Cowork drafts a brief with recommended planning actions, which the user reviews before it is shared with stakeholders.

## Develop scenario and contingency plans (50.15.600.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps provides tools for scenario planning and contingency management, allowing organizations to simulate disruptions, evaluate alternative strategies, and prepare response plans. These capabilities ensure resilience and agility in the face of uncertainty.

### Develop scenario and contingency plans in Dynamics 365 Finance (50.15.600.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

## Manage environmental, social, and governance (ESG) plan (50.15.700.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Microsoft Cloud for Sustainability; Business Central
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps enables organizations to manage ESG initiatives by tracking compliance, sustainability metrics, and social impact. The system supports reporting, goal-setting, and performance monitoring, ensuring alignment with regulatory and stakeholder expectations.

### Manage environmental, social, and governance plan with Microsoft Cloud for Sustainability (50.15.700.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft Cloud for Sustainability
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

### Estimate greenhouse gas emissions using Copilot in Dynamics 365 Business Central (50.15.700.200)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis
- References: https://learn.microsoft.com/dynamics365/business-central/ai-in-bc
https://learn.microsoft.com/dynamics365/business-central/finance-sustainability-journal

Sustainability accountants enter sustainability accounts, descriptions, and activity parameters such as fuel, electricity, or distance on the Sustainability Journal page in Dynamics 365 Business Central, and Copilot suggests the estimated greenhouse gas emissions. Users review the suggested amounts before they post the journal to the sustainability ledger.

## Define which products and product types to offer (50.15.800.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Product strategy in Dynamics 365 finance and operations apps involves analyzing market trends, customer needs, and competitive positioning to guide product development and lifecycle management. The system supports portfolio analysis, innovation tracking, and go-to-market planning.

### Define master plans (50.15.800.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Master planning parameters
- Menu item: ReqParameters
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/finance/localizations/india/apac-ind-stock-transfer; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plans; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters

#### Set up master planning parameters and named master plans in Dynamics 365 Supply Chain Management (50.15.800.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Master planning parameters
- Menu item: ReqParameters
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/finance/localizations/india/apac-ind-stock-transfer; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plans; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters

On the Master planning parameters page, configure the settings that back "Define master plans".

Test cases:

- `50.15.800.100.100.200` View a Master planning parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.100.100.300` Update a Master planning parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define planning frequency (50.15.800.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Master planning run > Master scheduling
- Menu item: ReqPlanSched
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plans; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/plan-filters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/reduction-keys; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/constrained-plan

#### Schedule master planning runs to set planning frequency in Dynamics 365 Supply Chain Management (50.15.800.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Master planning run > Master scheduling
- Menu item: ReqPlanSched
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plans; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/plan-filters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/reduction-keys; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/constrained-plan

On the Master plans page, configure the settings that back "Define planning frequency".

Test cases:

- `50.15.800.200.100.100` Create a Master plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.200.100.200` View a Master plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.200.100.300` Update a Master plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.200.100.400` Delete a Master plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Establish inventory units of measure and conversions (50.15.800.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Units > Units of measure
- Menu item: UnitOfMeasure
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/manage-unit-measure; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

#### Set up inventory units of measure and conversions in Dynamics 365 Supply Chain Management (50.15.800.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Units > Units of measure
- Menu item: UnitOfMeasure
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/manage-unit-measure; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

On the Units page, configure the settings that back "Establish inventory units of measure and conversions".

Test cases:

- `50.15.800.300.100.100` Create a Units record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.300.100.200` View a Units record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.300.100.300` Update a Units record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.300.100.400` Delete a Units record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define inventory stocking levels, minimums, maximums (50.15.800.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

#### Set up coverage groups to define stocking min, max, and reorder behavior in Dynamics 365 Supply Chain Management (50.15.800.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

On the Coverage groups page, configure the settings that back "Define inventory stocking levels, minimums, maximums".

Test cases:

- `50.15.800.400.100.100` Create a Coverage groups record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.400.100.200` View a Coverage groups record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.400.100.300` Update a Coverage groups record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.400.100.400` Delete a Coverage groups record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Review minimum or maximum keys in Dynamics 365 Supply Chain Management (50.15.800.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Minimum/maximum keys
- Menu item: &mi=Display:ReqSafetyKey
- Functional area: Functional areas > Operations > Item management > Product information management

Review time-phased minimum or maximum keys and their captured period factors without changing data. During discovery, ask how planners vary stocking targets by season, which items share a pattern, and who approves factor changes. Listen for recurring spreadsheets, predictable shortages, seasonal excess, overlapping periods, or inconsistent units that indicate a governed key design is needed. During discovery, ask how Name, Minimum or maximum key, and Change should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Name, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `50.15.800.400.200.100` View minimum or maximum keys — Open the profile-confirmed surface and review only the captured fields without changing data.

### Establish stocking and storage rules and restrictions (50.15.800.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Product information management

### Configure default vendors (50.15.800.510)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Product information management

### Define buyer groups (50.15.800.520)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Product information management

### Define approved vendors (50.15.800.530)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Product information management

### Define replenishment strategy for materials in an engineer to order business model (50.15.800.540)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

#### Set up coverage groups for an engineer-to-order replenishment strategy in Dynamics 365 Supply Chain Management (50.15.800.540.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

On the Coverage groups page, configure the settings that back "Define replenishment strategy for materials in an engineer to order business model".

Test cases:

- `50.15.800.540.100.100` Create a Coverage groups record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.540.100.200` View a Coverage groups record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.540.100.300` Update a Coverage groups record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.540.100.400` Delete a Coverage groups record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define replenishment strategy for materials in an make to order business model (50.15.800.550)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

#### Set up coverage groups for a make-to-order replenishment strategy in Dynamics 365 Supply Chain Management (50.15.800.550.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

On the Coverage groups page, configure the settings that back "Define replenishment strategy for materials in an make to order business model".

Test cases:

- `50.15.800.550.100.100` Create a Coverage groups record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.550.100.200` View a Coverage groups record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.550.100.300` Update a Coverage groups record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.550.100.400` Delete a Coverage groups record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define replenishment strategy for materials in an make to stock business model (50.15.800.560)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

#### Set up coverage groups for a make-to-stock replenishment strategy in Dynamics 365 Supply Chain Management (50.15.800.560.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

On the Coverage groups page, configure the settings that back "Define replenishment strategy for materials in an make to stock business model".

Test cases:

- `50.15.800.560.100.100` Create a Coverage groups record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.560.100.200` View a Coverage groups record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.560.100.300` Update a Coverage groups record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.560.100.400` Delete a Coverage groups record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define replenishment strategy for materials in an purchase to order business model (50.15.800.570)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

#### Set up coverage groups for a purchase-to-order replenishment strategy in Dynamics 365 Supply Chain Management (50.15.800.570.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

On the Coverage groups page, configure the settings that back "Define replenishment strategy for materials in an purchase to order business model".

Test cases:

- `50.15.800.570.100.100` Create a Coverage groups record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.570.100.200` View a Coverage groups record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.570.100.300` Update a Coverage groups record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.570.100.400` Delete a Coverage groups record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define replenishment strategy for materials in an purchase to stock business model (50.15.800.580)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

#### Set up coverage groups for a purchase-to-stock replenishment strategy in Dynamics 365 Supply Chain Management (50.15.800.580.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Coverage > Coverage groups
- Menu item: ReqGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manufactured-items-treated-as-purchased-items; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/coverage-time-fence; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-inventory-positioning; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/purchase-requisitions; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/define-coverage-rules-items

On the Coverage groups page, configure the settings that back "Define replenishment strategy for materials in an purchase to stock business model".

Test cases:

- `50.15.800.580.100.100` Create a Coverage groups record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.580.100.200` View a Coverage groups record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.580.100.300` Update a Coverage groups record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.580.100.400` Delete a Coverage groups record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define vendor lead times (50.15.800.590)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Decoupled lead times
- Menu item: ReqItemDecoupledLeadTime
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-visual-and-collaborative-execution

#### Set up decoupled lead times used as vendor lead times in planning in Dynamics 365 Supply Chain Management (50.15.800.590.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Decoupled lead times
- Menu item: ReqItemDecoupledLeadTime
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-visual-and-collaborative-execution

On the Decoupled lead time page, configure the settings that back "Define vendor lead times".

Test cases:

- `50.15.800.590.100.200` View a Decoupled lead time record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.590.100.300` Update a Decoupled lead time record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.15.800.590.100.400` Delete a Decoupled lead time record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Establish default, min, and max  purchasing quantities (50.15.800.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Product information management

### Define pricing policies in Dynamics 365 Supply Chain Management (50.15.800.650)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Define pricing policies in Dynamics 365 Supply Chain Management groups setup activities for this policy area.

#### Create and configure item discount group in Dynamics 365 Supply Chain Management (50.15.800.650.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management>  Setup>  Price/discount>  Item discount groups
- Menu item: PriceDiscGroup_Invent
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Item discount groups setup surface to configure setup data for Define pricing policies in Dynamics 365 Supply Chain Management.

Test cases:

- `50.15.800.650.310.100` Create item discount group — Validate create item discount group using the profiled setup surface.
- `50.15.800.650.310.200` View item discount group — Validate view item discount group using the profiled setup surface.
- `50.15.800.650.310.300` View trade agreements (sales) — Validate view trade agreements (sales) using the profiled setup surface.
- `50.15.800.650.310.400` View line discount — Validate view line discount using the profiled setup surface.
- `50.15.800.650.310.500` View trade agreements (purchase) — Validate view trade agreements (purchase) using the profiled setup surface.

#### Create and configure trade agreement journal in Dynamics 365 Supply Chain Management (50.15.800.650.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > During-sales pricing > Sales trade agreement price > Trade agreement journals
- Menu item: GUPPriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Trade agreement journals setup surface to configure setup data for Define pricing policies in Dynamics 365 Supply Chain Management.

Test cases:

- `50.15.800.650.320.100` Create trade agreement journal — Validate create trade agreement journal using the profiled setup surface.
- `50.15.800.650.320.200` View trade agreement journal — Validate view trade agreement journal using the profiled setup surface.
- `50.15.800.650.320.300` Lines — Validate lines using the profiled setup surface.
- `50.15.800.650.320.400` Delete trade agreement journal — Validate delete trade agreement journal using the profiled setup surface.

#### Create and configure price component code in Dynamics 365 Supply Chain Management (50.15.800.650.330)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Pricing management
- Products: Supply Chain Management
- Menu path: Pricing management > Setup > Price component codes > Price component codes
- Menu item: GUPPriceComponentCode
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Use the captured Price component codes setup surface to configure setup data for Define pricing policies in Dynamics 365 Supply Chain Management.

Test cases:

- `50.15.800.650.330.100` Create price component code — Validate create price component code using the profiled setup surface.
- `50.15.800.650.330.200` View price component code — Validate view price component code using the profiled setup surface.
- `50.15.800.650.330.300` Record info — Validate record info using the profiled setup surface.
- `50.15.800.650.330.400` Read mode — Validate read mode using the profiled setup surface.
- `50.15.800.650.330.500` Revert — Validate revert using the profiled setup surface.

### Define supplementary item policies in Dynamics 365 Supply Chain Management (50.15.800.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Define supplementary item policies in Dynamics 365 Supply Chain Management groups setup activities for this policy area.

#### Create and configure supplementary item - vendor group in Dynamics 365 Supply Chain Management (50.15.800.700.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Supplementary items > Supplementary item - vendor groups
- Menu item: SuppItemGroup_Vend
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the captured Supplementary item - vendor groups setup surface to configure setup data for Define supplementary item policies in Dynamics 365 Supply Chain Management.

Test cases:

- `50.15.800.700.310.100` Create supplementary item - vendor group — Validate create supplementary item - vendor group using the profiled setup surface.
- `50.15.800.700.310.200` View supplementary item - vendor group — Validate view supplementary item - vendor group using the profiled setup surface.
- `50.15.800.700.310.300` Supplementary purchase items — Validate supplementary purchase items using the profiled setup surface.
- `50.15.800.700.310.400` Delete supplementary item - vendor group — Validate delete supplementary item - vendor group using the profiled setup surface.

### Define freight and charges policies in Dynamics 365 Finance (50.15.800.750)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Define freight and charges policies in Dynamics 365 Finance groups setup activities for this policy area.

#### Create and configure auto charge in Dynamics 365 Finance (50.15.800.750.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Charges setup > Automatic charges
- Menu item: MarkupAutoSetup_Vend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Auto charges setup surface to configure setup data for Define freight and charges policies in Dynamics 365 Finance.

Test cases:

- `50.15.800.750.310.100` Create auto charge — Validate create auto charge using the profiled setup surface.
- `50.15.800.750.310.200` Record info — Validate record info using the profiled setup surface.
- `50.15.800.750.310.300` Read mode — Validate read mode using the profiled setup surface.
- `50.15.800.750.310.400` Revert — Validate revert using the profiled setup surface.
- `50.15.800.750.310.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure charges code in Dynamics 365 Finance (50.15.800.750.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Charges setup > Charges code
- Menu item: MarkupTable_Vend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Charges codes setup surface to configure setup data for Define freight and charges policies in Dynamics 365 Finance.

Test cases:

- `50.15.800.750.320.100` Create charges code — Validate create charges code using the profiled setup surface.
- `50.15.800.750.320.200` Record info — Validate record info using the profiled setup surface.
- `50.15.800.750.320.300` Read mode — Validate read mode using the profiled setup surface.
- `50.15.800.750.320.400` Revert — Validate revert using the profiled setup surface.
- `50.15.800.750.320.500` 0 — Validate 0 using the profiled setup surface.

## Develop sales strategy (50.15.900.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps supports sales strategy development through integrated CRM, sales analytics, and pipeline management. Users can segment markets, forecast sales, and optimize pricing and promotions to drive revenue growth.

### Develop sales strategy in Dynamics 365 Supply Chain Management (50.15.900.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

## Develop marketing strategy inputs for demand forecasting (50.15.950.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Marketing strategy in Dynamics 365 finance and operations apps leverages customer insights, campaign analytics, and market segmentation to plan and execute targeted marketing initiatives. The system supports campaign management, ROI tracking, and lead generation.

### Export historical sales data for marketing-informed external demand forecasting (50.15.950.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
