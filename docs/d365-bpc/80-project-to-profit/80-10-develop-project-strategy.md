# Develop project strategy (80.10.000.000)

End-to-end process: **Project to profit** (80.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.1 Establish service delivery governance and strategies
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-govern-projects-overview

The govern projects business process area encompasses the procedures, policies, and structures that are used to manage recurring activities that deliver a particular product or service. Effective management of these processes is crucial for maintaining efficiency, improving productivity, and driving growth. In this context, Dynamics 365 plays a pivotal role. As a comprehensive business solution, it provides robust tools for project governance, so that businesses can streamline their processes, enhance collaboration, and make data-driven decisions.

The process of defining, scoping, and implementing this business process area in an overall implementation with business apps is a strategic endeavor. Ideally, it should occur during the initial stages of system planning. In this way, you gain a holistic view of the organization's processes and increase the likelihood that the solution is tailored to meet the organization's unique needs.

Important: Project governance is an iterative process. As the organization evolves, so should its use of Dynamics 365. Conduct regular reviews and updates to ensure that the implementation continues to provide value and meet the changing needs of the business.


## Develop program charter (80.10.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Other
- APQC: 5.1.1 Establish service delivery governance
- Functional area: Business process catalog > Project to profit

### Develop program charter using Microsoft 365 (80.10.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project setup

The "Develop Program Charter" process in Dynamics 365 Finance & Operations (Dynamics 365 F\&O) establishes the foundational document that authorizes a program or major project. This process involves defining the program’s objectives, scope, stakeholders, high-level deliverables, and governance structure. In Dynamics 365 F\&O, this typically translates to the creation of a program record, capturing key metadata (such as business justification, strategic alignment, and expected benefits), and linking related projects, contracts, and financial dimensions. The system supports document management for charter approvals, versioning, and audit trails, ensuring that all stakeholders have access to the latest charter and that changes are tracked throughout the program lifecycle.

## Develop project management strategy (80.10.200.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- APQC: 5.1.1 Establish service delivery governance
- Functional area: Business process catalog > Project to profit

The "Develop Project Management Strategy" process in Dynamics 365 finance and operations apps defines the methodologies, tools, and standards to be used for managing projects throughout their lifecycle. This includes selecting project management frameworks (e.g., waterfall, agile), establishing project controls, risk management approaches, resource planning, and reporting standards. Dynamics 365 F\&O supports this by allowing organizations to configure project templates, define work breakdown structures (WBS), set up project stages and gates, and enforce standardized processes through workflow and automation. The system also enables the capture of lessons learned and continuous improvement feedback.

### Develop project management strategy using Dynamics 365 Project Operations Core (80.10.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

The Lite Deployment scenario in Dynamics 365 Project Operations focuses on organizations that primarily require project planning, time tracking, and expense management without complex resource or inventory management. This deployment integrates seamlessly with Dynamics 365 Finance for financial dimensions, project accounting, and billing. It supports creating project templates, defining work breakdown structures (WBS), and managing budgets at a high level. Lite deployment is ideal for professional services or internal projects where material requirements are minimal, emphasizing streamlined project initiation and financial control.

#### Maintain project management and accounting parameter in Dynamics 365 Finance (80.10.200.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Project management and accounting
- Products: Finance
- Menu path: Project management and accounting > Setup > Project management and accounting parameters
- Menu item: ProjParameters
- Functional area: Functional areas > Operations > Project delivery > Project setup

Maintain project management and accounting parameter in Dynamics 365 Finance is performed by project administration teams when the business needs to review or maintain this surface. Open Project management and accounting > Setup > Project management and accounting parameters from the home page. Relevant captured information includes Autoupdate field, Allow closed activities, Max batch tasks for adjustment posting, Retention options. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how project exceptions are approved, what differences affect project controls, and who owns parameter changes. Listen for indicators such as different project policies, disputed defaults, and changes that affect existing projects.

Test cases:

- `80.10.200.100.910.100` Update project management and accounting parameter — Start at the Dynamics 365 home page with access to Project management and accounting > Setup > Project management and accounting parameters. Use an authorized test context and project-supplied values when a record is required. Objective: Update project management and accounting parameter. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `80.10.200.100.910.200` View project management and accounting parameter — Start at the Dynamics 365 home page with access to Project management and accounting > Setup > Project management and accounting parameters. Use an authorized test context and project-supplied values when a record is required. Objective: View project management and accounting parameter. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `80.10.200.100.910.300` Modify subproject format — Start at the Dynamics 365 home page with access to Project management and accounting > Setup > Project management and accounting parameters. Use an authorized test context and project-supplied values when a record is required. Objective: Modify subproject format. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Develop project management strategy using Dynamics 365 Project Operations Integrated with ERP (80.10.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

The Resource Non-Stocked Deployment scenario supports organizations managing projects that require resource scheduling and cost tracking but do not involve inventory or production. This deployment enables advanced resource management, including skills-based allocation, utilization tracking, and forecasting. Integrated with Dynamics 365 Finance, it provides robust project accounting, billing, and profitability analysis. It is suited for industries like consulting or engineering where labor and services dominate project costs.

#### Plan and manage the project (Develop project management strategy using Dynamics 365 Project Operations Integrated with ERP) (80.10.200.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Develop project management strategy using Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.10.200.200.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Project management and accounting > Setup > Global project management and accounting parameters (80.10.200.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Project Operations
- Menu path: Project management and accounting > Setup > Global project management and accounting parameters
- Menu item: &mi=Display:ProjGlobalParameters
- Functional area: Functional areas > Operations > Project delivery > Project setup

Read-only inspection of Project management and accounting > Setup > Global project management and accounting parameters through &mi=Display:ProjGlobalParameters. Integrated Project Operations enablement legal-entity definition only; no enablement transition. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `80.10.200.200.110.100` Read Project management and accounting > Setup > Global project management and accounting parameters — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:ProjGlobalParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. General tab: actual header says Select legal entities to enable Project Operations on Dynamics365 Customer Engagement. LeftLEGrid caption explicitly Legal entities without Enable multiple contract lines for a project feature turned on; columns Company_Left_DataArea/Company_Left_Name. RightLEGrid columns Company_Right_DataArea/Company_Right_Name. - 3. Read exact caller-named company identity and which side it appears on. The connection company CCUS is NOT the full scope: three left-side companies were observed and right side empty. Left current company/name controls explicitly readonly; HasLookup on readonly company is not a direct setter. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

### Develop project management strategy using Dynamics 365 Project Operations for manufacturing (80.10.200.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

The Stocked/Production-Based Deployment scenario addresses projects that involve inventory, production, and material requirements alongside resource management. This deployment integrates project management with supply chain and production modules in Dynamics 365 Finance, enabling material planning, procurement, and manufacturing tied to project tasks. It supports complex cost tracking, combining labor, material, and overhead for accurate project profitability analysis. This scenario is ideal for construction, manufacturing, or capital projects where physical goods are central to project execution.

#### Plan and manage the project (Develop project management strategy using Dynamics 365 Project Operations for manufacturing) (80.10.200.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Develop project management strategy using Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.10.200.300.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define project accounting and posting policies in Dynamics 365 Finance (80.10.200.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

Define project categories, groups, ledger integration, and posting behavior used to classify and account for project transactions in Dynamics 365 Finance.

#### Configure and maintain Project categories in Dynamics 365 Project Operations (80.10.200.400.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Setup > Categories > Project categories
- Menu item: &mi=Display:ProjCategory
- Functional area: Functional areas > Operations > Project delivery > Project setup

Use Project categories to perform the observed configuration task. Questions to ask include how teams use Project categories, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `80.10.200.400.010.100` Create Project categories — Prerequisites/setup: use an authorized user and representative Project categories data. Validate the observed create behavior on Project categories; the page must complete the action without unexpected validation or data loss.
- `80.10.200.400.010.200` View Project categories — Prerequisites/setup: use an authorized user and representative Project categories data. Validate the observed view behavior on Project categories; the page must complete the action without unexpected validation or data loss.
- `80.10.200.400.010.300` Update Project categories — Prerequisites/setup: use an authorized user and representative Project categories data. Validate the observed update behavior on Project categories; the page must complete the action without unexpected validation or data loss.
- `80.10.200.400.010.400` Delete Project categories — Prerequisites/setup: use an authorized user and representative Project categories data. Validate the observed delete behavior on Project categories; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Project groups in Dynamics 365 Project Operations (80.10.200.400.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Setup > Posting > Project groups
- Menu item: &mi=Display:ProjGroup
- Functional area: Functional areas > Operations > Project delivery > Project setup

Use Project groups to perform the observed configuration task. Questions to ask include how teams use Project groups, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `80.10.200.400.020.100` View Project groups — Prerequisites/setup: use an authorized user and representative Project groups data. Validate the observed view behavior on Project groups; the page must complete the action without unexpected validation or data loss.

## Develop project governance strategy (80.10.300.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- APQC: 5.1.1 Establish service delivery governance
- Functional area: Business process catalog > Project to profit

The "Develop Project Governance Strategy" process in Dynamics 365 finance and operations apps establishes the framework for oversight, decision-making, and accountability throughout the project lifecycle. This includes defining governance bodies (e.g., steering committees), roles and responsibilities, escalation paths, and key performance indicators (KPIs). Dynamics 365 finance and operations apps supports governance by enabling workflow-driven approvals, audit trails, role-based access controls, and automated notifications for key governance events (such as budget overruns or milestone completions). The system also facilitates the documentation and tracking of governance meetings, decisions, and action items.

### Develop project governance strategy using Dynamics 365 Project Operations Core (80.10.300.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

The Lite Deployment governance strategy focuses on enabling oversight and accountability for projects that primarily involve time and expense tracking without complex resource or inventory management. In Dynamics 365 F\&O, governance is achieved through configurable approval workflows, audit trails, and role-based security. Steering committees and governance bodies can monitor project health via dashboards and KPIs, ensuring compliance with organizational standards. This deployment emphasizes simplicity while maintaining transparency and control over project decisions.

### Develop project governance strategy using Dynamics 365 Project Operations Integrated with ERP (80.10.300.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

This scenario supports governance for projects requiring resource scheduling and cost tracking but without inventory involvement. Governance in Dynamics 365 F\&O includes resource allocation approvals, risk escalation workflows, and compliance monitoring. Steering committees can review utilization and profitability reports to make informed decisions. The system enforces accountability through audit trails and configurable governance checkpoints tied to resource planning and financial performance.

#### Plan and manage the project (Develop project governance strategy using Dynamics 365 Project Operations Integrated with ERP) (80.10.300.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Develop project governance strategy using Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.10.300.200.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Develop project governance strategy using Dynamics 365 Project Operations for manufacturing (80.10.300.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

This scenario addresses governance for projects involving inventory, production, and material requirements. Governance in Dynamics 365 finance and operations apps spans procurement approvals, material requisition oversight, and production scheduling compliance. The system provides dashboards for monitoring material consumption, cost variances, and supplier performance. Governance workflows ensure adherence to contractual obligations and financial controls, reducing risk in complex, high-value projects.

#### Plan and manage the project (Develop project governance strategy using Dynamics 365 Project Operations for manufacturing) (80.10.300.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Develop project governance strategy using Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.10.300.300.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Develop project approval processes (80.10.400.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.1.1 Establish service delivery governance
- Functional area: Business process catalog > Project to profit

The "Develop Project Approval Processes" in Dynamics 365 finance and operations apps defines the structured steps required to authorize projects, budgets, and major changes. This includes initial project requests, business case submissions, budget approvals, and change order management. Dynamics 365 finance and operations apps enables organizations to configure multi-level approval workflows, enforce segregation of duties, and maintain a complete audit trail of all approvals and rejections. The system supports conditional routing based on project type, value, or risk, and integrates with financial controls to prevent unauthorized spending.

### Use business process flows in Dynamics 365 customer engagement apps to manage project management processes (80.10.400.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Service
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup

#### Manage projects (Use business process flows in Dynamics 365 customer engagement apps to manage project management processes) (80.10.400.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Customer Service
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the Projects page, perform the work that backs "Use business process flows in Dynamics 365 customer engagement apps to manage project management processes".

Test cases:

- `80.10.400.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.10.400.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.10.400.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.10.400.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use workflows in Dynamics 365 finance and operations apps to manage expense approval processes (80.10.400.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Project delivery > Project setup

Dynamics 365 Finance and Operations provides a robust workflow engine that enables organizations to automate expense approval processes. This functionality allows companies to configure multi-level approval hierarchies based on parameters such as expense type, amount thresholds, and project association. The workflow ensures compliance by enforcing segregation of duties and maintaining a complete audit trail of all approvals and rejections. Users can submit expense reports directly within Dynamics 365, triggering automated routing to designated approvers, with notifications and escalation rules to prevent delays. Integration with financial dimensions ensures accurate posting to the general ledger and project accounts.

### Use Power Automate flow to manage project approval processes (80.10.400.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Operations > Project delivery > Project setup

Power Automate extends the approval capabilities of Dynamics 365 Finance by enabling organizations to design flexible, cross-application workflows for project approvals. This approach allows integration with external systems such as SharePoint, Teams, and email for notifications and document collaboration. Power Automate flows can be configured to handle complex approval scenarios, including conditional routing, parallel approvals, and integration with custom business logic. This provides agility for organizations that require approval processes beyond the standard Dynamics 365 workflow engine, ensuring seamless connectivity across the Microsoft ecosystem.
