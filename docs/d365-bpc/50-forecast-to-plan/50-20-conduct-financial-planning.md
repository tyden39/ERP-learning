# Conduct financial planning (50.20.000.000)

End-to-end process: **Forecast to plan** (50.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Copilot Cowork
- APQC: 9.1 Perform planning and management accounting
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps’s “Conduct Financial Planning” process area enables organizations to budget, forecast, and monitor financial performance. The system provides tools for expense tracking, revenue forecasting, and cash flow analysis, supporting informed decision-making and compliance. Financial planning is integrated with supply chain and operational data, allowing for holistic management of resources and investments.


## Develop budgets (50.20.100.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Finance; Copilot Cowork
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

In Microsoft Dynamics 365 Finance & Operations (Dynamics 365 finance and operations apps), developing budgets is a foundational process that enables organizations to define, manage, and monitor their financial plans across fiscal periods. The budgeting module allows users to create budget models, allocate funds to various accounts, and set up budget cycles that align with organizational goals. Budgets can be developed collaboratively, leveraging workflow approvals, versioning, and historical comparisons. Dynamics 365 finance and operations apps supports both manual entry and data import, enabling seamless integration with external tools like Excel. The system provides robust reporting and analysis capabilities, allowing stakeholders to track budget vs. actuals, perform variance analysis, and adjust plans dynamically. Budget controls can be configured to enforce spending limits and trigger alerts when thresholds are exceeded, ensuring fiscal discipline and transparency throughout the organization.

### Develop budgets in Dynamics 365 Finance (50.20.100.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budget-narrative

#### Create budget plans to develop budgets in Dynamics 365 Finance (50.20.100.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget plans
- Menu item: BudgetPlanList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budget-narrative

On the Budget plan page, configure the settings that back "Develop budgets in Dynamics 365 Finance".

Test cases:

- `50.20.100.100.100.100` Create a Budget plan record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.20.100.100.100.200` View a Budget plan record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Develop budgets with Business Performance Planning in Dynamics 365 Finance (50.20.100.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Business Performance Planning
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Consolidate budget submissions with Finance for Cowork (50.20.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Finance teams use Copilot Cowork with the Finance for Cowork plugin to track which budget owners have submitted, follow up on missing inputs, and consolidate submissions into one view. Cowork flags variance issues and prepares decision materials, which finance reviews before they are shared.

## Forecast revenue (50.20.200.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

Forecasting revenue in Dynamics 365 finance and operations apps involves projecting future income based on historical data, market trends, and business drivers. The system supports multiple forecasting methodologies, including statistical models, manual adjustments, and scenario planning. Users can create revenue forecasts at various levels—by product, customer, region, or business unit—and link them to budget cycles for comprehensive financial planning. Dynamics 365 finance and operations apps enables real-time visibility into forecast accuracy, variance analysis, and the impact of changing assumptions, supporting agile decision-making and proactive risk management.

### Forecast revenue in Dynamics 365 Finance (50.20.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

### Forecast revenue with Business Performance Planning in Dynamics 365 Finance (50.20.200.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Business Performance Planning
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

## Plan capital allocation and investments (50.20.300.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Finance; Copilot Cowork
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

Capital allocation and investment planning in Dynamics 365 finance and operations apps enables organizations to strategically distribute financial resources across projects, assets, and initiatives. The system supports capital budgeting, tracking planned vs. actual investments, and evaluating ROI. Users can set up approval workflows, monitor capital expenditures, and integrate investment plans with overall financial forecasts and budgets. Dynamics 365 finance and operations apps provides tools for scenario analysis, enabling organizations to assess the impact of different investment strategies on financial health and growth objectives.

### Create fixed asset budgets in Dynamics 365 Finance (50.20.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Create project budgets for capital projects in Project management and accounting (50.20.300.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Build valuation and transaction models with Copilot Cowork (50.20.300.300)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Finance and corporate development analysts use Copilot Cowork to build discounted cash flow, leveraged buyout, or merger models in Excel with live formulas and sensitivity tables. Teams use the models to compare investment options, and analysts review assumptions and outputs before relying on them in decisions.

## Plan operational allocation and investments (50.20.400.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

Operational allocation and investment planning in Dynamics 365 finance and operations apps involves distributing resources to support day-to-day business activities, such as procurement, production, and logistics. The system allows users to allocate budgets to operational units, track expenditures, and analyze the effectiveness of resource deployment. Integration with inventory management and procurement modules ensures alignment between financial plans and operational execution, supporting cost control and process optimization.

### Allocate resources and funds for daily operations and project (50.20.400.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

### Create a project specific budget using Project operations (50.20.400.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Create a project specific budget using Project Management and Accounting (50.20.400.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

### Create budgets using the Budgeting module in Dynamics 365 Finance (50.20.400.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-original-budget; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-preliminary-budget-public-sector

#### Create budget register entries using the Budgeting module in Dynamics 365 Finance (50.20.400.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: BudgetTransactions
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-original-budget; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/create-preliminary-budget-public-sector

On the Budget register entry page, configure the settings that back "Create budgets using the Budgeting module in Dynamics 365 Finance".

Test cases:

- `50.20.400.400.100.100` Create a Budget register entry record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.20.400.400.100.200` View a Budget register entry record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure budget code in Dynamics 365 Finance (50.20.400.400.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget codes
- Menu item: BudgetTransactionCode
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget codes surface to create and configure budget code in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.20.400.400.810.100` View budget code — Prerequisite: open the cached Budget codes page and perform one profile-supported objective: View budget code. Do not infer continuation beyond captured controls.

#### Create and configure budget model in Dynamics 365 Finance (50.20.400.400.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget models
- Menu item: BudgetModel
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget models surface to create and configure budget model in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.20.400.400.820.100` Create budget model — Prerequisite: open the cached Budget models page and perform one profile-supported objective: Create budget model. Do not infer continuation beyond captured controls.
- `50.20.400.400.820.200` View budget model — Prerequisite: open the cached Budget models page and perform one profile-supported objective: View budget model. Do not infer continuation beyond captured controls.
- `50.20.400.400.820.300` Delete budget model — Prerequisite: open the cached Budget models page and perform one profile-supported objective: Delete budget model. Do not infer continuation beyond captured controls.

#### Create and configure budget cycle time span in Dynamics 365 Finance (50.20.400.400.830)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budget cycles
- Menu item: SetupBudgetPlanningBudgetCycleTimeSpan
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget cycle time spans surface to create and configure budget cycle time span in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.20.400.400.830.100` Create budget cycle time span — Prerequisite: open the cached Budget cycle time spans page and perform one profile-supported objective: Create budget cycle time span. Do not infer continuation beyond captured controls.
- `50.20.400.400.830.200` View budget cycle time span — Prerequisite: open the cached Budget cycle time spans page and perform one profile-supported objective: View budget cycle time span. Do not infer continuation beyond captured controls.
- `50.20.400.400.830.300` Add — Prerequisite: open the cached Budget cycle time spans page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `50.20.400.400.830.400` Remove — Prerequisite: open the cached Budget cycle time spans page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `50.20.400.400.830.500` Delete budget cycle time span — Prerequisite: open the cached Budget cycle time spans page and perform one profile-supported objective: Delete budget cycle time span. Do not infer continuation beyond captured controls.

## Manage financial risks (50.20.500.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

Risk management in Dynamics 365 finance and operations apps encompasses identifying, assessing, and mitigating financial risks that could impact organizational objectives. The system supports risk tracking, scenario analysis, and the implementation of controls to minimize exposure. Users can link risk management activities to financial planning, ensuring that budgets and forecasts account for potential uncertainties. Dynamics 365 finance and operations apps provides audit trails, compliance monitoring, and reporting tools to support proactive risk management and regulatory adherence.

### Manage financial risks in Dynamics 365 Supply Chain Management (50.20.500.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

## Plan workforce development (50.20.700.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Human Resources; Copilot Cowork
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

Workforce development planning in Dynamics 365 finance and operations apps involves forecasting staffing needs, budgeting for personnel costs, and aligning workforce strategies with business goals. The system supports headcount planning, salary budgeting, and integration with HR modules for talent management. Users can analyze workforce trends, identify skill gaps, and plan training investments to support organizational growth.

### Plan workforce development in Dynamics 365 Human Resources (50.20.700.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Operations > Production > Manufacturing quality

### Analyze organization structure and spans of control with HR & Onboarding for Cowork (50.20.700.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

HR and business leaders use Copilot Cowork with the HR & Onboarding for Cowork plugin to analyze headcount, spans of control, and management layers from organizational data in Microsoft 365. Cowork summarizes structure patterns and potential issues in a report that leaders review when planning workforce changes.

## Set operational targets (50.20.800.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

Setting operational targets in Dynamics 365 finance and operations apps involves defining key performance indicators (KPIs), establishing benchmarks, and aligning operational goals with financial plans. The system enables users to set targets for revenue, cost, inventory levels, and other metrics, providing real-time tracking and variance analysis. Operational targets can be linked to budget cycles and monitored through dashboards and reports, supporting continuous improvement and accountability.

### Set operational targets in Dynamics 365 Supply Chain Management (50.20.800.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

## Allocate headcount to business units (50.20.900.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Forecast to plan

Headcount allocation in Dynamics 365 finance and operations apps enables organizations to distribute personnel resources across business units, track staffing levels, and budget for labor costs. The system supports integration with HR modules, enabling seamless management of employee assignments, payroll, and benefits. Users can analyze headcount trends, optimize workforce distribution, and ensure alignment with strategic objectives.

### Allocate headcount to business units in Dynamics 365 Finance (50.20.900.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Production > Manufacturing quality
