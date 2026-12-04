# Manage project delivery (80.40.000.000)

End-to-end process: **Project to profit** (80.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 5.3 Deliver service to customer
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-deliver-project-work

The manage project delivery business process area is key to tracking the work that is delivered on a project. It helps ensure that the final outcomes are provided to stakeholders in a diligent and timely manner. During this phase, all the tasks, activities, and milestones that are outlined in the project plan are performed and completed. Depending on the nature of the project, work might include various activities, such as the examples in the following list:

- Design
- Development
- Testing
- Documentation
- Quality assurance

We recommend that you use a structured approach to track, record, and manage the effort that team members and resources invest in these activities. In this way, you gain valuable insights into how the project is progressing and how project objectives are being met.

This business process area also covers the evaluation of project performance, estimation of task completion times, and identification of potential bottlenecks. In addition, it facilitates the assessment of resource allocation, and therefore helps optimize workforce utilization and enhance project efficiency. Through the systematic capture of project time, organizations enhance their ability to deliver projects on schedule, allocate resources effectively, and boost overall productivity.

Ideally, the structure of the manage project delivery business process is defined during the early stages of project implementation. By outlining the manage project delivery process as project parameters, timelines, and resource allocation are being established, you ensure that accurate data collection begins from the project's inception. Although the process might naturally evolve as the project progresses, it's important to lay its foundation before the project work begins.


## Govern projects (80.40.005.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.3.1.3 Modify/revise and approve project plan
- Functional area: Business process catalog > Project to profit

### Govern projects with Dynamics 365 Project Operations (80.40.005.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Governing projects with Dynamics 365 Project Operations provides organizations with a comprehensive platform for project oversight, compliance, and control. The solution enables project managers and executives to monitor project health, enforce governance policies, manage risks, and ensure alignment with organizational objectives. Key features include project stage gates, approval workflows, audit trails, document management, and real-time dashboards for KPIs such as budget adherence, schedule performance, and resource utilization. Integration with financials, resource management, and time/expense modules ensures that governance is embedded throughout the project lifecycle.

#### Manage projects (Govern projects with Dynamics 365 Project Operations) (80.40.005.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Govern projects with Dynamics 365 Project Operations".

Test cases:

- `80.40.005.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.005.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.005.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.005.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Govern projects with Dynamics 365 Business Central (80.40.005.101)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Govern projects with Azure DevOps (80.40.005.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

#### Manage projects (Govern projects with Azure DevOps) (80.40.005.200.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Other
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the Projects page, perform the work that backs "Govern projects with Azure DevOps".

Test cases:

- `80.40.005.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.005.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.005.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.005.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Govern projects with Microsoft 365 (80.40.005.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Governing projects with Microsoft 365 leverages the collaboration, communication, and document management capabilities of tools such as Teams, SharePoint, and Planner. Project governance activities—such as document approvals, meeting management, and communication tracking—are managed within Microsoft 365 and integrated with Dynamics 365 Project Operations. This ensures that all project artifacts, decisions, and communications are captured, versioned, and auditable, supporting compliance and knowledge management.

## Control project scope (80.40.008.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.3.1.3 Modify/revise and approve project plan
- Functional area: Business process catalog > Project to profit

Controlling project scope in Dynamics 365 F\&O ensures that all project deliverables, requirements, and boundaries are clearly defined, tracked, and managed. The system supports scope change requests, approvals, and documentation, with audit trails and integration to project schedules and budgets. This helps prevent scope creep and ensures alignment with client and organizational objectives.

### Control project scope in Dynamics 365 Project Operations Core (80.40.008.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

In a lite deployment of Dynamics 365 Project Operations, controlling project scope focuses on managing high-level deliverables, requirements, and boundaries for professional services or project-based organizations. The system enables project managers to document the initial scope, track scope changes, and enforce approval workflows for any modifications. Audit trails and integration with project schedules and budgets ensure that all scope changes are visible, controlled, and aligned with contractual commitments.

### Control project scope in Dynamics 365 Project Operations Integrated with ERP (80.40.008.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

In a resource non-stocked deployment, project scope control extends to detailed resource planning, allowing organizations to manage scope changes that impact labor, skills, and resource allocations. The system supports granular tracking of scope modifications, resource reassignments, and integration with time tracking and resource management modules. Approval workflows and audit trails ensure that all changes are reviewed and compliant with organizational policies.

#### Manage projects (Control project scope in Dynamics 365 Project Operations Integrated with ERP) (80.40.008.200.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Control project scope in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.40.008.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.008.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.008.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.008.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Control project scope in Dynamics 365 Project Operations for manufacturing (80.40.008.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

In a stocked/production-based deployment, project scope control includes managing changes that affect materials, inventory, and production activities in addition to labor and deliverables. The system enables tracking of scope changes at the Work Breakdown Structure (WBS) level, with integration to procurement, inventory, and production modules. Approval workflows, audit trails, and impact analysis ensure that all scope changes are visible, controlled, and aligned with supply chain and operational plans.

#### Manage projects (Control project scope in Dynamics 365 Project Operations for manufacturing) (80.40.008.300.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Control project scope in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.008.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.008.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.008.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.008.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Control project scope in Microsoft Project (80.40.008.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Microsoft Project enables detailed scope control through advanced scheduling, task management, and change tracking. Project managers can document scope changes, update project plans, and analyze the impact of modifications on schedules and resources. Integration with Dynamics 365 F\&O ensures that all scope changes in Microsoft Project are reflected in operational and financial systems, supporting unified reporting and compliance.

## Track project expenses (80.40.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.3.3 Complete service delivery
- Functional area: Business process catalog > Project to profit

Tracking project expenses in Dynamics 365 F\&O enables organizations to capture, categorize, and monitor all costs associated with a project, including labor, materials, travel, and subcontractor expenses. The system supports expense entry, approval workflows, integration with procurement and accounts payable, and real-time reporting on expense status and variances.

### Enter project expenses using credit card transaction import in Dynamics 365 Project Operations (80.40.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Dynamics 365 Project Operations allows organizations to import credit card transactions directly into the system, streamlining the process of capturing project-related expenses. Imported transactions can be matched to projects, categorized, and routed for approval. The system supports integration with major credit card providers, automated reconciliation, and audit trails, ensuring accuracy and compliance in expense management.

#### Manage projects (Enter project expenses using credit card transaction import in Dynamics 365 Project Operations) (80.40.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project expenses using credit card transaction import in Dynamics 365 Project Operations".

Test cases:

- `80.40.020.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enter project expenses using purchase transactions in Dynamics 365 Business Central (80.40.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Enter project expenses using an expense journal in Dynamics 365 Project Operations for manufacturing (80.40.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

#### Manage projects (Enter project expenses using an expense journal in Dynamics 365 Project Operations for manufacturing) (80.40.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project expenses using an expense journal in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.020.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enter project expenses using an entry journal in Dynamics 365 Project Operations Integrated with ERP (80.40.020.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

In a resource non-stocked deployment, entry journals in Dynamics 365 Project Operations are used to record labor, travel, and other non-material project expenses. Users can allocate expenses to specific projects, tasks, or resources, with approval workflows and integration to time tracking and resource management modules.

#### Manage projects (Enter project expenses using an entry journal in Dynamics 365 Project Operations Integrated with ERP) (80.40.020.250.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project expenses using an entry journal in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.40.020.250.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.250.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.250.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.250.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enter project expenses using the Expense management module in Dynamics 365 Project Operations (80.40.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The Expense management module in Dynamics 365 Project Operations provides a comprehensive platform for capturing, approving, and reimbursing project-related expenses. Users can submit expenses via web or mobile, attach receipts, and allocate costs to projects or tasks. The module supports policy enforcement, automated approvals, integration with payroll and AP, and real-time reporting.

#### Manage projects (Enter project expenses using the Expense management module in Dynamics 365 Project Operations) (80.40.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project expenses using the Expense management module in Dynamics 365 Project Operations".

Test cases:

- `80.40.020.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the expense mobile app in Dynamics 365 Project Operations (80.40.020.350)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The expense mobile app in Dynamics 365 Project Operations enables users to capture and submit project expenses on the go. Users can photograph receipts, enter expense details, and allocate costs to projects or tasks. The app supports offline entry, automated policy checks, and integration with the main expense management module.

#### Manage projects (Use the expense mobile app in Dynamics 365 Project Operations) (80.40.020.350.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Use the expense mobile app in Dynamics 365 Project Operations".

Test cases:

- `80.40.020.350.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.350.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.350.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.350.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the expense entry agent to automatically create expenses in Dynamics 365 Project Operations (80.40.020.375)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The expense entry agent in Dynamics 365 Project Operations leverages automation and AI to create expenses from imported data sources such as credit card feeds, email receipts, or travel bookings. The agent matches transactions to projects, applies policies, and routes expenses for approval, reducing manual effort and improving compliance.

#### Manage projects (Use the expense entry agent to automatically create expenses in Dynamics 365 Project Operations) (80.40.020.375.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Use the expense entry agent to automatically create expenses in Dynamics 365 Project Operations".

Test cases:

- `80.40.020.375.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.375.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.375.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.375.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enter project expenses using general journal in Dynamics 365 Finance (80.40.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

General journals in Dynamics 365 Finance allow for manual entry of project expenses, providing flexibility for unique or complex transactions. Expenses can be allocated to projects, tasks, or cost categories, with approval workflows and integration to financial reporting.

#### Manage projects (Enter project expenses using general journal in Dynamics 365 Finance) (80.40.020.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project expenses using general journal in Dynamics 365 Finance".

Test cases:

- `80.40.020.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.020.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enter project expenses using general journal in Dynamics 365 Business Central (80.40.020.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Enter project expenses in Dynamics 365 Project Operations Core (80.40.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

## Track project time (80.40.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.3.3 Complete service delivery
- Functional area: Business process catalog > Project to profit

Dynamics 365 F\&O provides comprehensive time tracking for project resources, allowing employees to enter and allocate time to specific projects or tasks. The system supports approval workflows, integration with payroll and resource management, and reporting on time utilization and variances.

### Enter project time through an Hours journal in Dynamics 365 Project Operations for manufacturing (80.40.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

In a stocked/production-based deployment, the Hours journal in Dynamics 365 Project Operations enables users to record time spent on project activities, particularly those linked to production, inventory, or material handling. Employees or supervisors can enter hours against specific work packages, tasks, or production orders. The system supports approval workflows, integration with payroll and costing, and provides audit trails for compliance and reporting.

#### Manage timesheets (Enter project time through an Hours journal in Dynamics 365 Project Operations for manufacturing) (80.40.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the All timesheets page, perform the work that backs "Enter project time through an Hours journal in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.050.100.100.200` View a All timesheets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Project timesheets in Dynamics 365 Project Operations for manufacturing (80.40.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Project timesheets in Dynamics 365 Project Operations provide a structured way for employees to record time spent on project tasks, production activities, or service delivery. Timesheets can be submitted for approval, routed through multi-level workflows, and integrated with payroll, billing, and project costing. The system supports compliance with labor policies and provides real-time visibility into project progress and resource utilization.

#### Manage timesheets (Use Project timesheets in Dynamics 365 Project Operations for manufacturing) (80.40.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the All timesheets page, perform the work that backs "Use Project timesheets in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.050.200.100.200` View a All timesheets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Project timesheets in Dynamics 365 Business Central (80.40.050.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Define warehouses with required characteristics and functionality

### Enter project time using time entry in Dynamics 365 Project Operations (80.40.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Define warehouses with required characteristics and functionality

#### Manage timesheets (Enter project time using time entry in Dynamics 365 Project Operations) (80.40.050.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the All timesheets page, perform the work that backs "Enter project time using time entry in Dynamics 365 Project Operations".

Test cases:

- `80.40.050.300.100.200` View a All timesheets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Time entry (CE side) in Dynamics 365 Business Central (80.40.050.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Time entry (CE side)

### Enter project time using entry journals in Dynamics 365 Project Operations (80.40.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Entry journals in Dynamics 365 Project Operations (lite/resource non-stocked) provide a flexible way to record project time, especially for ad hoc or bulk entries. Supervisors or administrators can enter time for multiple employees or tasks, with approval workflows and integration to payroll and costing.

#### Manage projects (Enter project time using entry journals in Dynamics 365 Project Operations) (80.40.050.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project time using entry journals in Dynamics 365 Project Operations".

Test cases:

- `80.40.050.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.050.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.050.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.050.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the mobile app to record time in Dynamics 365 Business Central (80.40.050.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Set zones for efficient storage and easy put-aways/picking

### Enter project time using time entry agent in Dynamics 365 Project Operations (80.40.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Set zones for efficient storage and easy put-aways/picking

#### Manage timesheets (Enter project time using time entry agent in Dynamics 365 Project Operations) (80.40.050.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Timesheets > All timesheets
- Menu item: TSTimesheetEntryGridViewAllTimesheets
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the All timesheets page, perform the work that backs "Enter project time using time entry agent in Dynamics 365 Project Operations".

Test cases:

- `80.40.050.500.100.200` View a All timesheets record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use the mobile app to record time with Dynamics 365 Project Operations (80.40.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The mobile app in Dynamics 365 Project Operations enables users to record and submit project time from any location. Users can enter hours, select projects or tasks, and submit for approval. The app supports offline entry, automated policy checks, and integration with the main time tracking module.

#### Manage projects (Use the mobile app to record time with Dynamics 365 Project Operations) (80.40.050.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Use the mobile app to record time with Dynamics 365 Project Operations".

Test cases:

- `80.40.050.600.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.050.600.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.050.600.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.050.600.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Track project fees (80.40.055.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- APQC: 5.3.3 Complete service delivery
- Functional area: Business process catalog > Project to profit

Tracking project fees in Dynamics 365 F\&O involves managing all billable and non-billable charges associated with a project, including fixed fees, milestone payments, and variable charges. The system supports fee schedules, billing rules, and integration with invoicing and revenue recognition.

### Enter project fee using an entry journal in Dynamics 365 Project Operations (80.40.055.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The entry journal in Dynamics 365 Project Operations allows users to manually record project fees, such as fixed fees, milestone payments, or ad hoc charges, directly against a project or task. This method provides flexibility for entering fees that may not be part of a standard billing schedule or that require manual adjustment. Entry journals support multi-level approvals, audit trails, and integration with project billing, revenue recognition, and financial reporting modules, ensuring that all fee entries are tracked, approved, and compliant with organizational policies.

#### Manage projects (Enter project fee using an entry journal in Dynamics 365 Project Operations) (80.40.055.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project fee using an entry journal in Dynamics 365 Project Operations".

Test cases:

- `80.40.055.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.055.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.055.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.055.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enter project fees using a fee journal in Dynamics 365 Project Operations for manufacturing (80.40.055.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

In a stocked/production-based deployment, the fee journal in Dynamics 365 Project Operations is designed to record and manage project fees associated with production, inventory, or material-based activities. Fee journals allow users to allocate fees to specific work packages, production orders, or deliverables, supporting both standard and variable fee structures. The system provides integration with procurement, inventory, and production modules, as well as approval workflows and audit trails for compliance and reporting.

#### Manage projects (Enter project fees using a fee journal in Dynamics 365 Project Operations for manufacturing) (80.40.055.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project fees using a fee journal in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.055.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.055.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.055.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.055.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Purchase project materials (80.40.110.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Project to profit

Dynamics 365 F\&O enables organizations to manage the procurement of materials required for project delivery. The system supports requisitioning, purchase order creation, approval workflows, supplier management, and integration with inventory and AP.

### Create project Request for Quotations (RFQ's) in Dynamics 365 Project Operations for manufacturing (80.40.110.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project quotations
- Menu item: SalesQuotationsListPage_Proj
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Creating project RFQs in Dynamics 365 Project Operations (stocked/production-based deployment) enables organizations to solicit competitive bids from suppliers for project-specific materials or services. The system allows users to define RFQ lines linked to project tasks or WBS elements, send RFQs to multiple vendors, and compare responses. Integration with procurement, inventory, and project costing ensures that awarded quotes are seamlessly converted into purchase orders and tracked against project budgets.

#### Manage project quotations (Create project Request for Quotations (RFQ's) in Dynamics 365 Project Operations for manufacturing) (80.40.110.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project quotations
- Menu item: SalesQuotationsListPage_Proj
- Functional area: Functional areas > Operations > Project delivery > Project delivery

On the Project quotations page, perform the work that backs "Create project Request for Quotations (RFQ's) in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.110.100.100.100` Create a Project quotations record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.100.100.200` View a Project quotations record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create project purchase orders in Dynamics 365 Project Operations (80.40.110.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Project purchase orders in Dynamics 365 Project Operations allow users to procure materials, equipment, or services directly for a project. Purchase orders can be linked to specific project tasks, WBS elements, or deliverables, and support multi-level approval workflows, budget checks, and integration with inventory and accounts payable. The system provides real-time visibility into order status, receipts, and invoicing.

#### Manage projects (Create project purchase orders in Dynamics 365 Project Operations) (80.40.110.150.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create project purchase orders in Dynamics 365 Project Operations".

Test cases:

- `80.40.110.150.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.150.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.150.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.150.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create project purchase orders in Dynamics 365 Business Central (80.40.110.151)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Define sites to suit purpose and ensure proper storage/functionality

### Create project purchase requisitions in Dynamics 365 Project Operations (80.40.110.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Define sites to suit purpose and ensure proper storage/functionality

#### Manage projects (Create project purchase requisitions in Dynamics 365 Project Operations) (80.40.110.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create project purchase requisitions in Dynamics 365 Project Operations".

Test cases:

- `80.40.110.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create intercompany project purchase orders in Dynamics 365 Project Operations for manufacturing (80.40.110.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Intercompany project purchase orders in Dynamics 365 Project Operations (stocked/production-based deployment) allow organizations to procure materials or services from other legal entities within the enterprise. The system manages intercompany pricing, tax, and logistics, and ensures that costs and revenues are allocated correctly across entities. Integration with inventory, procurement, and project costing provides end-to-end traceability and compliance.

#### Manage projects (Create intercompany project purchase orders in Dynamics 365 Project Operations for manufacturing) (80.40.110.250.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create intercompany project purchase orders in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.110.250.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.250.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.250.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.250.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create project purchase agreements in Dynamics 365 Project Operations for manufacturing (80.40.110.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Project purchase agreements in Dynamics 365 Project Operations (stocked/production-based deployment) allow organizations to establish long-term contracts with suppliers for project-specific materials or services. Agreements can define pricing, delivery schedules, and terms, and can be referenced on purchase orders and requisitions. The system supports compliance, spend analysis, and integration with procurement and project costing.

#### Manage projects (Create project purchase agreements in Dynamics 365 Project Operations for manufacturing) (80.40.110.700.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create project purchase agreements in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.110.700.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.700.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.700.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.110.700.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Use and track project materials (80.40.115.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- APQC: 4.2.3.1 Process/Review requisitions
- Functional area: Business process catalog > Project to profit

Dynamics 365 F\&O provides tools for tracking the usage and consumption of project materials, including inventory management, material issuance, and consumption reporting. Integration with procurement and project costing ensures accurate tracking of material costs.

### Record item consumption for a project in an item journal in Dynamics 365 Project Operations for manufacturing (80.40.115.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Recording item consumption for a project using an item journal in Dynamics 365 Project Operations (stocked/production-based deployment) enables organizations to accurately track the usage of inventory items and materials against specific projects or tasks. Item journals allow users to log the withdrawal of materials from inventory, allocate costs to projects, and ensure real-time updates to inventory balances and project costing. The process supports approval workflows, audit trails, and integration with procurement, inventory, and financial modules.

#### Manage projects (Record item consumption for a project in an item journal in Dynamics 365 Project Operations for manufacturing) (80.40.115.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Record item consumption for a project in an item journal in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.115.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create item requirements (sales orders) for a project in Dynamics 365 Project Operations for manufacturing (80.40.115.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Creating item requirements (sales orders) for a project in Dynamics 365 Project Operations allows organizations to plan and reserve inventory items for specific project tasks or deliverables. Item requirements generate demand for materials, trigger procurement or inventory allocation, and ensure that materials are available when needed for project execution. The process integrates with supply chain, inventory, and project costing modules, supporting end-to-end material planning and fulfillment.

#### Manage projects (Create item requirements (sales orders) for a project in Dynamics 365 Project Operations for manufacturing) (80.40.115.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create item requirements (sales orders) for a project in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.115.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the Material usage to log item consumption in Dynamics 365 Project Operations (80.40.115.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The Material usage feature in Dynamics 365 Project Operations (lite/resource non-stocked deployment) enables users to log the consumption of non-inventory or ad hoc materials directly against a project or task. This approach is ideal for professional services or field-based work where materials are not managed through inventory. Users can enter material usage via web or mobile, allocate costs to projects, and trigger approval workflows.

#### Manage projects (Use the Material usage to log item consumption in Dynamics 365 Project Operations) (80.40.115.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Use the Material usage to log item consumption in Dynamics 365 Project Operations".

Test cases:

- `80.40.115.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enter project materials using an entry journal in Dynamics 365 Project Operations (80.40.115.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Entry journals in Dynamics 365 Project Operations (lite/resource non-stocked deployment) provide a flexible way to record project material usage, especially for ad hoc or bulk entries. Supervisors or administrators can enter material costs for multiple projects or tasks, with approval workflows and integration to project costing and financial reporting.

#### Manage projects (Enter project materials using an entry journal in Dynamics 365 Project Operations) (80.40.115.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Enter project materials using an entry journal in Dynamics 365 Project Operations".

Test cases:

- `80.40.115.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.115.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create project vendor invoices in Dynamics 365 Project Operations (80.40.115.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

Project vendor invoices in Dynamics 365 Project Operations allow organizations to capture and process invoices from suppliers for project-related materials or services. The system supports invoice matching to purchase orders or contracts, approval workflows, integration with accounts payable, and allocation of costs to projects or tasks. This ensures accurate financial tracking, compliance, and timely payment to vendors.

#### Manage project invoices (Create project vendor invoices in Dynamics 365 Project Operations) (80.40.115.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project invoices
- Menu item: ProjInvoiceListPage
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-substitution-and-adjustment-invoices

On the Project invoices page, perform the work that backs "Create project vendor invoices in Dynamics 365 Project Operations".

Test cases:

- `80.40.115.500.100.200` View a Project invoices record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Produce project materials (80.40.120.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- APQC: 4.3.1 Schedule production
- Functional area: Business process catalog > Project to profit

For organizations that manufacture or assemble materials for projects, Dynamics 365 F\&O supports production order management, BOM tracking, and integration with inventory and costing. This enables accurate tracking of production costs and material availability.

### Design a bill of materials for a project production order manually (engineer to order) in Dynamics 365 Project Operations for manufacturing (80.40.120.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

In a stocked/production-based deployment, Dynamics 365 Project Operations enables users to manually design a bill of materials (BOM) for project production orders, supporting engineer-to-order (ETO) scenarios. This process allows project engineers or managers to define custom BOMs tailored to unique project requirements, specifying all components, subassemblies, and raw materials needed for production. The system supports version control, approval workflows, and integration with procurement, inventory, and costing modules, ensuring that all materials are accurately planned, sourced, and tracked throughout the project lifecycle.

#### Manage projects (Design a bill of materials for a project production order manually (engineer to order) in Dynamics 365 Project Operations for manufacturing) (80.40.120.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Design a bill of materials for a project production order manually (engineer to order) in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.120.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create project production orders in Dynamics 365 Project Operations for manufacturing (80.40.120.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Project production orders in Dynamics 365 Project Operations allow organizations to initiate and manage the manufacturing or assembly of materials specifically for a project. Production orders can be linked to project tasks, WBS elements, or deliverables, and support scheduling, resource allocation, and material consumption tracking. The system integrates with inventory, procurement, and costing modules, providing real-time visibility into production status, costs, and progress against project milestones.

#### Manage projects (Create project production orders in Dynamics 365 Project Operations for manufacturing) (80.40.120.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create project production orders in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.120.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create a BOM journals for project production in Dynamics 365 Project Operations for manufacturing (80.40.120.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

BOM journals in Dynamics 365 Project Operations are used to record the consumption of materials against a project production order. Users can log the withdrawal of components from inventory, allocate costs to the project, and update inventory balances in real time. BOM journals support approval workflows, audit trails, and integration with costing and financial modules, ensuring accurate material tracking and compliance.

#### Manage projects (Create a BOM journals for project production in Dynamics 365 Project Operations for manufacturing) (80.40.120.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Create a BOM journals for project production in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.40.120.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.120.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Subcontract project components (80.40.140.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- APQC: 4.3.1 Schedule production
- Functional area: Business process catalog > Project to profit

Dynamics 365 F\&O enables organizations to manage subcontracted work, including subcontractor selection, contract management, progress tracking, and integration with procurement and AP. The system supports approval workflows, milestone tracking, and compliance management.

### Subcontract components (time, expense categories and materials) for a project in Dynamics 365 Project Operations (80.40.140.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

Dynamics 365 Project Operations enables organizations to subcontract project components—including labor (time), expense categories, and materials—by associating subcontractor work directly with project tasks or deliverables. The system supports the creation of subcontractor agreements, assignment of work, tracking of subcontractor time and expenses, and integration with project billing and cost management. Approval workflows, compliance checks, and audit trails ensure that all subcontracted activities are visible, controlled, and compliant with organizational and regulatory requirements.

#### Manage project contracts (Subcontract components (time, expense categories and materials) for a project in Dynamics 365 Project Operations) (80.40.140.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Subcontract components (time, expense categories and materials) for a project in Dynamics 365 Project Operations".

Test cases:

- `80.40.140.100.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.100.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.100.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.100.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Subcontract components using a project purchase order in Dynamics 365 Supply Chain Management (80.40.140.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

In Dynamics 365 Supply Chain Management, subcontracting project components via project purchase orders allows organizations to procure services or materials from external vendors specifically for project delivery. Purchase orders can be linked to project tasks, WBS elements, or deliverables, and support multi-level approval workflows, budget checks, and integration with inventory and accounts payable. The system provides real-time visibility into order status, receipts, and invoicing, ensuring that subcontracted work is tracked and costed accurately.

#### Manage project contracts (Subcontract components using a project purchase order in Dynamics 365 Supply Chain Management) (80.40.140.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Subcontract components using a project purchase order in Dynamics 365 Supply Chain Management".

Test cases:

- `80.40.140.200.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.200.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.200.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.200.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Subcontract materials using a project production order in Dynamics 365 Supply Chain Management (manufacturing deployment type) (80.40.140.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

In a stocked/production-based deployment, subcontracting materials using a project production order in Dynamics 365 Supply Chain Management allows organizations to outsource specific production steps or material fabrication to external vendors. The system supports the creation of production orders that include subcontracted operations, tracks material flow between the organization and subcontractor, and integrates with procurement, inventory, and costing modules. Approval workflows and audit trails ensure compliance and accurate project costing.

#### Manage project contracts (Subcontract materials using a project production order in Dynamics 365 Supply Chain Management (manufacturing deployment type)) (80.40.140.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Project management and accounting > Projects > Project contracts
- Menu item: ProjProjectContractsListPage
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/create-post-project-invoice-public-sector-customer; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing

On the Project contracts page, perform the work that backs "Subcontract materials using a project production order in Dynamics 365 Supply Chain Management (manufacturing deployment type)".

Test cases:

- `80.40.140.300.100.100` Create a Project contracts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.300.100.200` View a Project contracts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.300.100.300` Update a Project contracts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.140.300.100.400` Delete a Project contracts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Manage project communications (80.40.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- APQC: 5.3.3 Complete service delivery
- Functional area: Business process catalog > Project to profit

Dynamics 365 F\&O, integrated with Microsoft 365, supports project communication management through Teams, Outlook, and SharePoint. This includes meeting scheduling, action item tracking, and centralized communication logs, ensuring all project stakeholders are informed and aligned.

### Manage project communication using SharePoint as a repository with Dynamics 365 Project Operations (80.40.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

There are native features in Dynamics 365 to support the development and distribution of project communications. It is recommended to consider using Microsoft Word, Outlook, and Teams to manage this process. If a more robust solution is required, we recommend looking for an ISV solution in AppSource.

### Manage project communication using Microsoft Teams as a repository with Dynamics 365 Project Operations (80.40.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

There are native features in Dynamics 365 to support the development and distribution of project communications. It is recommended to consider using Microsoft Word, Outlook, and Teams to manage this process. If a more robust solution is required, we recommend looking for an ISV solution in AppSource.

#### Manage projects (Manage project communication using Microsoft Teams as a repository with Dynamics 365 Project Operations) (80.40.200.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manage project communication using Microsoft Teams as a repository with Dynamics 365 Project Operations".

Test cases:

- `80.40.200.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project communication using Timelines in Dynamics 365 Project Operations (80.40.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The Timeline feature in Dynamics 365 Project Operations provides a unified, chronological view of all project-related communications, activities, and updates. This includes emails, notes, phone calls, appointments, and system-generated notifications, all linked to the project record. The Timeline enables project managers and team members to quickly review the history of interactions, decisions, and status changes, supporting transparency, accountability, and efficient onboarding of new team members. It also facilitates compliance by ensuring that all communications are centrally logged and easily retrievable.

#### Manage projects (Manage project communication using Timelines in Dynamics 365 Project Operations) (80.40.200.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manage project communication using Timelines in Dynamics 365 Project Operations".

Test cases:

- `80.40.200.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project communication using Document Handling in Dynamics 365 Project Operations (80.40.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Document Handling in Dynamics 365 Project Operations allows users to attach, categorize, and manage documents directly within project records. This includes contracts, change orders, drawings, correspondence, and compliance documents. The feature supports document versioning, metadata tagging, and secure access controls. Document Handling ensures that all critical project documents are stored in context, easily accessible to authorized users, and linked to relevant transactions or milestones. It also supports automated document generation and template management for standard project communications.

#### Manage projects (Manage project communication using Document Handling in Dynamics 365 Project Operations) (80.40.200.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manage project communication using Document Handling in Dynamics 365 Project Operations".

Test cases:

- `80.40.200.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.200.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project communication using status report copilot in Dynamics 365 Project Operations (80.40.200.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

The Status Report Copilot in Dynamics 365 Project Operations leverages AI to automate the creation, distribution, and tracking of project status reports. It aggregates data from project schedules, financials, risks, and communications to generate comprehensive, standardized status updates. Project managers can review, edit, and approve reports before distribution to stakeholders. The Copilot also tracks acknowledgments, feedback, and follow-up actions, ensuring that status reporting is consistent, timely, and actionable. Integration with Teams and Outlook enables seamless sharing and collaboration on status reports.

## Manage project knowledge and documentation (80.40.300.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 5.3.3 Complete service delivery
- Functional area: Business process catalog > Project to profit

Dynamics 365 F\&O, with SharePoint integration, provides a centralized repository for all project documentation and knowledge assets. This includes version control, document approvals, and secure access management, supporting compliance and knowledge sharing.

### Manage project documentation using SharePoint as a repository with Dynamics 365 Project Operations (80.40.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

This scenario enables organizations to leverage Microsoft SharePoint as the centralized repository for all project documentation within Dynamics 365 Project Operations. SharePoint integration allows project teams to store, organize, and collaborate on documents such as contracts, drawings, specifications, and correspondence. Documents are linked directly to project records in Dynamics 365, ensuring that all stakeholders have secure, role-based access to the latest versions. SharePoint’s version control, metadata tagging, and workflow capabilities support compliance, auditability, and streamlined collaboration across distributed teams.

### Manage project documentation using Microsoft Teams as a repository with Dynamics 365 Project Operations (80.40.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

This scenario utilizes Microsoft Teams as the collaborative workspace for project documentation and knowledge sharing, integrated with Dynamics 365 Project Operations. Each project can have a dedicated Teams channel, automatically provisioned and linked to the Dynamics 365 project record. Project members can share files, collaborate on documents, and maintain a persistent record of discussions and decisions. Files stored in Teams are accessible from Dynamics 365, ensuring that project documentation is both discoverable and auditable. Integration supports real-time collaboration, reduces reliance on email, and ensures that key documents are not siloed in personal storage.

#### Manage projects (Manage project documentation using Microsoft Teams as a repository with Dynamics 365 Project Operations) (80.40.300.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manage project documentation using Microsoft Teams as a repository with Dynamics 365 Project Operations".

Test cases:

- `80.40.300.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project documentation using Timelines in Dynamics 365 Project Operations (80.40.300.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

The Timeline feature in Dynamics 365 Project Operations provides a unified, chronological view of all project-related documentation and activities. This includes emails, notes, file attachments, appointments, and system-generated notifications, all linked to the project record. The Timeline enables project managers and team members to quickly review the history of document submissions, approvals, and changes, supporting transparency, compliance, and efficient onboarding of new team members. It also facilitates auditability by ensuring that all documentation events are centrally logged and easily retrievable.

#### Manage projects (Manage project documentation using Timelines in Dynamics 365 Project Operations) (80.40.300.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manage project documentation using Timelines in Dynamics 365 Project Operations".

Test cases:

- `80.40.300.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project documentation using Document Handling in Dynamics 365 Project operations (80.40.300.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Document Handling in Dynamics 365 Project Operations allows users to attach, categorize, and manage documents directly within project records. This includes contracts, change orders, drawings, compliance documents, and correspondence. The feature supports document versioning, metadata tagging, secure access controls, and automated document generation from templates. Document Handling ensures that all critical project documents are stored in context, easily accessible to authorized users, and linked to relevant transactions or milestones. It also supports compliance and audit requirements through robust tracking and reporting.

#### Manage projects (Manage project documentation using Document Handling in Dynamics 365 Project operations) (80.40.300.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Manage project documentation using Document Handling in Dynamics 365 Project operations".

Test cases:

- `80.40.300.400.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.400.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.400.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.40.300.400.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage project documentation using Microsoft 365 copilot (80.40.300.500)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Operations > Project delivery > Project delivery
- References: https://support.microsoft.com/word/copilot/draft-and-add-content-with-copilot-in-word
https://support.microsoft.com/word/copilot/create-a-summary-of-your-document-with-copilot-in-word

Microsoft 365 Copilot leverages AI to assist with the creation, organization, and retrieval of project documentation within the Microsoft 365 ecosystem, integrated with Dynamics 365 Project Operations. Copilot can generate draft documents, summarize lengthy files, extract key insights, and automate repetitive documentation tasks. It can also help users locate relevant documents across SharePoint, Teams, and Dynamics 365, ensuring that project knowledge is easily accessible and actionable. Copilot’s integration with Dynamics 365 enhances productivity, reduces manual effort, and supports compliance by ensuring documentation is complete and consistent.
