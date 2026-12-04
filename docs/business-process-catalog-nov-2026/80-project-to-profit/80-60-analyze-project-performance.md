# Analyze project performance (80.60.000.000)

End-to-end process: **Project to profit** (80.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 9.1 Perform planning and management accounting
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-monitor-analyze-project-performance-overview

The monitor and analyze project performance business process area focuses on systematically monitoring, assessing, and evaluating various project elements, including the following list:

- How much of the project scope is already delivered?
- What remains?
- What are the project costs and revenue?
- Are there any risks?
- Which issues prevent the project from progressing as planned and meeting its objectives?

By monitoring project performance and conducting in-depth analysis, project managers and stakeholders can gain valuable insights, make informed decisions, and take any corrective action that is required.

The process of monitoring and analyzing project performance should be established at the onset of the project. As soon as the project objectives, scope, and resources are defined, it's imperative to set up a monitoring and analysis mechanism. In this way, you ensure that a system for gauging progress, measuring performance, and implementing course corrections is in place from the earliest stages. Early incorporation of this business process area also ensures that data collection is consistent throughout the project, so that insights for analysis are more accurate.


## Monitor project status (80.60.020.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 9.1.4 Evaluate and manage financial performance
- Functional area: Business process catalog > Project to profit

### Monitor project costs in Dynamics 365 Project Operations (80.60.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Monitoring project costs in Dynamics 365 Project Operations enables organizations to track, analyze, and control all cost elements associated with a project throughout its lifecycle. The system provides real-time visibility into actual, committed, and forecasted costs, including labor, materials, subcontractor expenses, and overheads. Users can compare actual costs against budgets and baselines, drill down into cost categories, and identify variances or overruns early. Automated alerts and dashboards help project managers and finance teams maintain cost discipline and ensure projects remain financially viable.

#### Manage projects (Monitor project costs in Dynamics 365 Project Operations) (80.60.020.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Monitor project costs in Dynamics 365 Project Operations".

Test cases:

- `80.60.020.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Monitor project cost in Dynamics 365 Business Central (80.60.020.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Consuming consigned (non-owned inventory) on sales - marking items as non-inventory

### Monitor project revenue in Dynamics 365 Project Operations (80.60.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Consuming consigned (non-owned inventory) on sales - marking items as non-inventory

#### Manage projects (Monitor project revenue in Dynamics 365 Project Operations) (80.60.020.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Monitor project revenue in Dynamics 365 Project Operations".

Test cases:

- `80.60.020.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Monitor project revenue in Dynamics 365 Business Central (80.60.020.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Consuming consigned (non-owned inventory) on transfer and movement journals - marking items as non-inventory

### Use status report copilot to monitor project status in Dynamics 365 Project Operations (80.60.020.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Consuming consigned (non-owned inventory) on transfer and movement journals - marking items as non-inventory

### Monitor project scope delivered and remaining in Dynamics 365 Project Operations (80.60.020.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Monitoring project scope delivered and remaining in Dynamics 365 Project Operations enables organizations to track the completion of project deliverables, tasks, and milestones against the original scope. The system provides real-time visibility into what has been delivered, what remains, and any changes to scope (additions, deletions, or modifications). Project managers can assess progress, manage scope creep, and ensure alignment with contractual commitments. Automated alerts and dashboards help teams stay focused on critical deliverables and manage customer expectations.

#### Manage projects (Monitor project scope delivered and remaining in Dynamics 365 Project Operations) (80.60.020.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Monitor project scope delivered and remaining in Dynamics 365 Project Operations".

Test cases:

- `80.60.020.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.020.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Monitor project scope delivered and remaining in Dynamics 365 Business Central (80.60.020.401)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Consuming consigned (non-owned inventory) on consignment orders- marking items as non-inventory

### Conduct a project review with Microsoft 365 Copilot (80.60.020.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://adoption.microsoft.com/scenario-library/operations/

Project managers use Microsoft 365 Copilot to pull project status, risks, and decisions from meetings, chats, email, and documents into a project review document. Copilot also drafts an action list with owners so that the team can follow up on open items.

## Analyze project metrics (80.60.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.4 Evaluate and manage financial performance
- Functional area: Business process catalog > Project to profit

Consuming consigned (non-owned inventory) on consignment orders- marking items as non-inventory

### Compare metrics to baselines in Dynamics 365 Project Operations (80.60.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Comparing metrics to baselines in Dynamics 365 Project Operations enables organizations to evaluate project performance by measuring actual results against established baselines. Baselines may include original budgets, schedules, resource plans, or other key performance indicators (KPIs) set at the start of the project. The system provides visualizations and variance analysis tools that help project managers and stakeholders quickly identify deviations, assess the impact of changes, and support proactive decision-making. This process underpins effective project control and continuous improvement.

#### Manage projects (Compare metrics to baselines in Dynamics 365 Project Operations) (80.60.030.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Compare metrics to baselines in Dynamics 365 Project Operations".

Test cases:

- `80.60.030.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Compare project cost and revenue budgets to actuals in Dynamics 365 Project Operations (80.60.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Comparing project cost and revenue budgets to actuals in Dynamics 365 Project Operations provides organizations with real-time visibility into financial performance. The system tracks budgeted and actual costs and revenues at multiple levels (project, phase, task), enabling users to identify overruns, shortfalls, and trends. Automated dashboards and variance analysis tools support proactive financial management, allowing project managers and finance teams to take corrective action before issues escalate.

#### Manage project forecasts and budgets (Compare project cost and revenue budgets to actuals in Dynamics 365 Project Operations) (80.60.030.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

On the All project forecasts page, perform the work that backs "Compare project cost and revenue budgets to actuals in Dynamics 365 Project Operations".

Test cases:

- `80.60.030.200.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.200.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.200.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Compare project cost and revenue budgets to actuals in Dynamics 365 Business Central (80.60.030.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Managing consigned  (non-owned) Fixed Assets

### Detect anomalies and outliers in financial data in Dynamics 365 Project Operations (80.60.030.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Managing consigned  (non-owned) Fixed Assets

#### Manage projects (Detect anomalies and outliers in financial data in Dynamics 365 Project Operations) (80.60.030.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Detect anomalies and outliers in financial data in Dynamics 365 Project Operations".

Test cases:

- `80.60.030.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Detect anomalies and outliers in financial data in Dynamics 365 Business Central (80.60.030.301)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Consuming consigned (non-owned inventory) on production levels - marking items as non-inventory

### View and analyze project account statements in Dynamics 365 Project Operations (80.60.030.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Consuming consigned (non-owned inventory) on production levels - marking items as non-inventory

#### Manage projects (View and analyze project account statements in Dynamics 365 Project Operations) (80.60.030.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "View and analyze project account statements in Dynamics 365 Project Operations".

Test cases:

- `80.60.030.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.030.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Monitor project risks (80.60.100.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.4 Evaluate and manage financial performance
- Functional area: Business process catalog > Project to profit

Monitoring project risks in Dynamics 365 Finance enables organizations to identify, assess, and track risks throughout the project lifecycle. The system supports risk registers, automated risk scoring, mitigation planning, and escalation workflows. Project teams can document risk events, assign ownership, and monitor the effectiveness of mitigation actions. The process ensures that risks are proactively managed and that stakeholders are informed of potential impacts to project objectives.

### Monitor project risks and issues in Dynamics 365 Project Operations (80.60.100.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Monitoring project risks and issues in Dynamics 365 Project Operations enables organizations to systematically identify, assess, and track risks and issues throughout the project lifecycle. The system provides a centralized risk register, supports risk scoring and categorization, and allows for the assignment of mitigation actions and owners. Automated alerts and dashboards help project managers and stakeholders monitor risk exposure, track the status of mitigation efforts, and ensure timely escalation of critical issues. This process underpins proactive risk management and supports compliance with governance standards.

#### Manage projects (Monitor project risks and issues in Dynamics 365 Project Operations) (80.60.100.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Monitor project risks and issues in Dynamics 365 Project Operations".

Test cases:

- `80.60.100.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.100.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.100.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.100.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project risks in Dynamics 365 Azure DevOps (80.60.100.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Managing project risks in Dynamics 365 Azure DevOps allows organizations to integrate risk management directly into their agile project delivery workflows. Risks can be logged as work items, linked to user stories, tasks, or features, and tracked through customizable boards and dashboards. Azure DevOps supports risk prioritization, assignment, and progress tracking, ensuring that risks are visible to all team members and are addressed as part of the iterative delivery process.

#### Manage projects (Manage project risks in Dynamics 365 Azure DevOps) (80.60.100.200.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the Projects page, perform the work that backs "Manage project risks in Dynamics 365 Azure DevOps".

Test cases:

- `80.60.100.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.100.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.100.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.100.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project risks in Microsoft Project (80.60.100.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Managing project risks in Microsoft Project enables organizations to document, assess, and monitor risks as part of the project schedule. Risks can be linked to tasks, milestones, or deliverables, and their potential impact on schedule and resources can be analyzed. Microsoft Project supports risk mitigation planning, assignment of owners, and integration with project timelines, helping project managers proactively address threats to project success.

### Manage project risks is Microsoft Project Online (80.60.100.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Managing project risks in Microsoft Project Online provides organizations with cloud-based risk registers, collaborative risk tracking, and integration with project schedules and resources. Risks can be logged, categorized, and assigned to team members, with status updates and mitigation actions tracked in real time. Project Online supports portfolio-level risk analysis and reporting, enabling organizations to manage risk exposure across multiple projects.

### Manage project risks in Microsoft SharePoint (80.60.100.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: SharePoint
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Managing project risks in Microsoft SharePoint enables organizations to leverage customizable lists, workflows, and document libraries for risk tracking and collaboration. Risks can be logged, categorized, and assigned, with supporting documentation and mitigation plans stored alongside. SharePoint supports workflow automation for risk review, escalation, and approval, and can be integrated with other Microsoft 365 tools for reporting and analytics.

### Use copilot risk assessments to monitor risks in Dynamics 365 Project Operations (80.60.100.600)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Using copilot risk assessments in Dynamics 365 Project Operations leverages AI-driven insights to automate risk identification, scoring, and monitoring. Copilot analyzes project data, historical trends, and external factors to surface emerging risks, recommend mitigation actions, and provide predictive analytics. Project managers can interact with copilot to drill down into risk drivers, receive proactive alerts, and prioritize mitigation efforts. This scenario enhances risk management with intelligent automation and data-driven recommendations.

## Manage project quality (80.60.200.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.4 Evaluate and manage financial performance
- Functional area: Business process catalog > Project to profit

Managing project quality in Dynamics 365 Finance provides organizations with tools to define, monitor, and enforce quality standards throughout the project lifecycle. The system supports quality plans, inspection checklists, non-conformance tracking, and corrective action workflows. Project teams can document quality events, assign responsibility, and monitor resolution. This process ensures that deliverables meet contractual and regulatory requirements, and that lessons learned are captured for future improvement.

### Manage project quality in Dynamics 365 Project Operations (80.60.200.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

#### Manage projects (Manage project quality in Dynamics 365 Project Operations) (80.60.200.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manage project quality in Dynamics 365 Project Operations".

Test cases:

- `80.60.200.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project quality in Azure DevOps (80.60.200.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

#### Manage projects (Manage project quality in Azure DevOps) (80.60.200.200.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the Projects page, perform the work that backs "Manage project quality in Azure DevOps".

Test cases:

- `80.60.200.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project quality in Microsoft Project (80.60.200.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project delivery

### Manage project quality in Microsoft Planner (80.60.200.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

#### Manage projects (Manage project quality in Microsoft Planner) (80.60.200.400.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the Projects page, perform the work that backs "Manage project quality in Microsoft Planner".

Test cases:

- `80.60.200.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project quality in Microsoft SharePoint (80.60.200.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: SharePoint
- Functional area: Functional areas > Operations > Project delivery > Project delivery

### Analyze project quality performance in Dynamics 365 Project Operations (80.60.200.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project delivery

#### Manage project forecasts and budgets (Analyze project actuals vs budget in Dynamics 365 Project Operations) (80.60.200.600.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the All project forecasts page, perform the work that backs "Analyze project actuals vs budget in Dynamics 365 Project Operations".

Test cases:

- `80.60.200.600.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.600.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.200.600.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Measure project progress (80.60.300.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.4 Evaluate and manage financial performance
- Functional area: Business process catalog > Project to profit

Measuring project progress in Dynamics 365 Finance enables organizations to track the completion of project tasks, milestones, and deliverables against the project plan. The system supports progress entry, milestone tracking, and automated calculation of percent complete. Project managers can compare actual progress to planned schedules, identify variances, and forecast completion dates. This process underpins accurate project reporting, revenue recognition, and resource planning.

### Analyze project actuals vs budget in Dynamics 365 Project Operations (80.60.300.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Measuring project progress in Microsoft Planner provides organizations with a lightweight, collaborative tool for tracking task completion and team progress. Progress is visualized through boards, charts, and checklists, supporting agile and collaborative project delivery. Planner can be integrated with Dynamics 365 Project Operations for consolidated reporting and portfolio management.

#### Manage project forecasts and budgets (Analyze project actuals vs budget in Dynamics 365 Project Operations) (80.60.300.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the All project forecasts page, perform the work that backs "Analyze project actuals vs budget in Dynamics 365 Project Operations".

Test cases:

- `80.60.300.100.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.100.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.100.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Calculate project earned value in Dynamics 365 Project Operations (80.60.300.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Analyzing project actuals vs budget in Dynamics 365 Project Operations enables organizations to compare real-time project expenditures and revenues against established budgets. The system provides dashboards and variance analysis tools that allow project managers and finance teams to identify deviations, understand root causes, and take corrective action. Actuals are captured automatically from transactions, time entries, and procurement, while budgets are set at the project, phase, or task level. This process supports proactive financial management and ensures projects remain on track.

#### Manage projects (Calculate project earned value in Dynamics 365 Project Operations) (80.60.300.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Calculate project earned value in Dynamics 365 Project Operations".

Test cases:

- `80.60.300.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Monitor contractual limits (Not to exceed limits) in Dynamics 365 Project Operations Integrated with ERP (80.60.300.250)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

Calculating project earned value in Dynamics 365 Project Operations provides organizations with a standardized method for measuring project performance and progress. Earned value management (EVM) integrates scope, schedule, and cost data to provide objective metrics such as Earned Value (EV), Planned Value (PV), Actual Cost (AC), Cost Performance Index (CPI), and Schedule Performance Index (SPI). The system automates EVM calculations and visualizations, enabling project managers to forecast project outcomes and take corrective action as needed.

#### Manage project contracts (Monitor contractual limits (Not to exceed limits) in Dynamics 365 Project Operations Integrated with ERP) (80.60.300.250.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Monitor contractual limits (Not to exceed limits) in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.60.300.250.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.250.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.250.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.250.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Measure project progress in Azure DevOps (80.60.300.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Monitoring contractual limits (Not to Exceed, NTE) in Dynamics 365 Project Operations (lite/resource non-stocked) enables organizations to enforce contractual spending caps on projects. The system tracks cumulative project costs and billings against NTE thresholds, automatically alerting project managers and finance teams when limits are approached or exceeded. This process ensures compliance with customer contracts and prevents unauthorized overspending.

#### Manage projects (Measure project progress in Azure DevOps) (80.60.300.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

On the Projects page, perform the work that backs "Measure project progress in Azure DevOps".

Test cases:

- `80.60.300.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Measure project progress in Microsoft Project (80.60.300.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Measuring project progress in Azure DevOps allows organizations to track work item completion, sprint velocity, and backlog burndown for agile projects. Progress is visualized through dashboards, boards, and reports, providing real-time insight into team performance and project delivery. Azure DevOps supports integration with Dynamics 365 Project Operations for consolidated reporting and portfolio management.

### Close project or phase in Dynamics 365 Business Central (80.60.300.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Identify when inventory for shipping or storage needs to be restocked

### Measure project progress in Microsoft Planner (80.60.300.651)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

#### Manage projects (Measure project progress in Microsoft Planner) (80.60.300.651.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the Projects page, perform the work that backs "Measure project progress in Microsoft Planner".

Test cases:

- `80.60.300.651.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.651.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.651.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.60.300.651.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
