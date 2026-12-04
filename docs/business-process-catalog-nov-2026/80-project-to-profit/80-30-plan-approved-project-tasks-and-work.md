# Plan approved project tasks and work (80.30.000.000)

End-to-end process: **Project to profit** (80.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot; Project Operations
- APQC: 5.2 Manage service delivery resources
- Functional area: Business process catalog > Project to profit
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/project-to-profit-manage-project-scope-schedule-overview

Resources and the schedule are critical during the project lifecycle. The ability to track these two types of information helps ensure that your project is in a healthy state. To get started, define a baseline at the beginning of your project. Then, during the project's lifecycle, refine that baseline through estimation to complete by adjusting the resources and schedule.

As a project manager, you should first collect requirements, define the project scope, and plan the project, including all required costs and generated revenue. Once you have all these elements, you can create and define the first budget baseline to follow. During the project lifecycle, you should periodically reassess the resources and schedule to ensure they reflect changes, and validate that your project is profitable according to the baseline.

This business process should be defined and incorporated into the overall implementation during the project planning phase, which is typically the first step of your project.


## Define project scope (80.30.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.2.1 Manage service delivery resource demand
- Functional area: Business process catalog > Project to profit

### Define project scope in Dynamics 365 Project Operations Core (80.30.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

In a lite deployment of Dynamics 365 Project Operations, defining project scope centers on capturing high-level project details, deliverables, and objectives without deep integration to inventory or production modules. The process typically begins with the creation of a project record, where users specify the project name, customer, contract type, and key milestones. The scope is documented through project tasks, timelines, and budget estimates, with the ability to track changes and approvals. This scenario is ideal for professional services or project-based organizations that require streamlined project management without complex resource or inventory tracking.

### Define project scope in Dynamics 365 Business Central (80.30.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Use Batch processing in both A/R and A/P sections and electronics devices

### Define project scope in Dynamics 365 Project Operations Integrated with ERP (80.30.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Use Batch processing in both A/R and A/P sections and electronics devices

#### Manage projects (Define project scope in Dynamics 365 Project Operations Integrated with ERP) (80.30.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Define project scope in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.30.020.200.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.020.200.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.020.200.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.020.200.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Plan project scope in Dynamics 365 Business Central (80.30.020.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Using built-in reports along with Power BI

### Define project scope in Dynamics 365 Project Operations for manufacturing (80.30.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Using built-in reports along with Power BI

#### Manage projects (Define project scope in Dynamics 365 Project Operations for manufacturing) (80.30.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Finance > Accounts receivable > Project financials
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Define project scope in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.30.020.300.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.020.300.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.020.300.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.020.300.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define project scope in Microsoft Project (80.30.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Defining project scope in Microsoft Project involves creating a detailed work breakdown structure (WBS), scheduling tasks, assigning resources, and setting milestones. Microsoft Project provides advanced scheduling and dependency management capabilities, allowing project managers to model complex project plans. Integration with Dynamics 365 finance and operations apps enables synchronization of project tasks, timelines, and resource assignments, ensuring that financial and operational data are aligned with the project plan.

### Use Microsoft Syntex to define project scope (80.30.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Microsoft Syntex leverages AI to extract, classify, and organize unstructured project scope documents, such as contracts, statements of work, and technical specifications. Syntex can automatically identify key terms, deliverables, and milestones, and populate structured data fields in Dynamics 365 F\&O. This enhances the accuracy and efficiency of project scope definition, reduces manual data entry, and ensures that all relevant information is captured and searchable.

### Use Microsoft 365 to define project scope (80.30.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Finance > Accounts receivable > Project financials

Microsoft 365 tools (such as Word, Excel, Teams, and SharePoint) are often used to collaboratively define and document project scope. Teams can co-author scope documents, track changes, and manage approvals using workflows and version control. Integration with Dynamics 365 F\&O enables seamless transfer of scope details from Microsoft 365 documents into structured project records, ensuring consistency and reducing duplication of effort.

## Plan projects resources (80.30.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.2.1 Manage service delivery resource demand
- Functional area: Business process catalog > Project to profit

Resource planning in Dynamics 365 finance and operations apps enables organizations to identify, allocate, and schedule the necessary labor, equipment, and materials required to execute a project. The system supports resource forecasting, skills matching, and availability checks, allowing project managers to optimize resource utilization. Resource requirements can be defined at the project or task level, and Dynamics 365 finance and operations apps provides visibility into resource assignments, utilization rates, and potential conflicts. Integration with HR and asset management modules ensures that both human and physical resources are considered in the planning process.

### Use the Unified Resource Scheduling to plan project resources in Dynamics 365 Project Operations (80.30.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Unified Resource Scheduling (URS) in Dynamics 365 Project Operations provides a centralized, intelligent platform for scheduling people, equipment, and facilities across projects. URS enables project managers and resource planners to view resource availability, skills, and location in real time, and to assign resources to project tasks using a visual drag-and-drop interface. The system supports advanced filtering, resource pools, and booking rules, ensuring optimal allocation and utilization. URS integrates with calendars, time tracking, and project financials, providing end-to-end visibility and control over resource planning.

#### Plan and manage the project (Use the Unified Resource Scheduling to plan project resources in Dynamics 365 Project Operations) (80.30.030.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Use the Unified Resource Scheduling to plan project resources in Dynamics 365 Project Operations".

Test cases:

- `80.30.030.100.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Copy a previous project in Dynamics 365 Business Central (80.30.030.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Set Up a New Production Order for Rework

### Plan project resources in Dynamics 365 Project Operations for manufacturing (80.30.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Set Up a New Production Order for Rework

#### Plan and manage the project (Plan project resources in Dynamics 365 Project Operations for manufacturing) (80.30.030.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Plan project resources in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.30.030.200.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create an external project manually in Dynamics 365 Business Central (80.30.030.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Link cases with specific production orders, items, or lots

### Plan project resources with Microsoft Project (80.30.030.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project setup

Link cases with specific production orders, items, or lots

### Create an internal project manually in Dynamics 365 Business Central (80.30.030.251)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Create an internal project manually

### Use intelligent resource recommendations in Dynamics 365 Project Operations (80.30.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Intelligent resource recommendations in Dynamics 365 Project Operations leverage AI and machine learning to suggest optimal resources for project tasks based on skills, availability, location, and historical performance. The system analyzes project requirements and resource profiles to recommend the best-fit personnel or equipment, reducing manual effort and improving utilization. Recommendations can be reviewed, adjusted, and approved by project managers, ensuring that assignments align with business goals and constraints.

#### Plan and manage the project (Use intelligent resource recommendations in Dynamics 365 Project Operations) (80.30.030.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Use intelligent resource recommendations in Dynamics 365 Project Operations".

Test cases:

- `80.30.030.300.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Import project resources from a third-party planning tool into Dynamics 365 Project Operations (80.30.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Dynamics 365 Project Operations supports the import of project plans from third-party planning tools (such as Primavera P6, Smartsheet, or others) via standard file formats (e.g., XML, CSV). This enables organizations to leverage existing planning investments while consolidating project and resource data in Dynamics 365. Imported plans can include tasks, dependencies, resource assignments, and schedules, which are mapped to Dynamics 365 project records for integrated management and reporting.

#### Plan and manage the project (Import project resources from a third-party planning tool into Dynamics 365 Project Operations) (80.30.030.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Import project resources from a third-party planning tool into Dynamics 365 Project Operations".

Test cases:

- `80.30.030.400.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Plan project tasks (80.30.040.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot; Project Operations
- APQC: 5.2.1 Manage service delivery resource demand
- Functional area: Business process catalog > Project to profit

Planning project tasks in Dynamics 365 F\&O involves breaking down the project scope into manageable work packages or tasks, sequencing them, and assigning dependencies. The system allows users to define work breakdown structures (WBS), set task durations, assign resources, and establish milestones. Task planning supports both top-down and bottom-up approaches and integrates with scheduling tools (e.g., Microsoft Project, P6) for advanced planning needs. Task templates and standard WBS structures can be leveraged for repeatable project types.

### Plan project tasks in Dynamics 365 Project Operations (80.30.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

Planning project tasks in Dynamics 365 Project Operations enables organizations to define, schedule, and manage the individual activities required to deliver a project. Users can create tasks, assign durations, set dependencies, allocate resources, and establish milestones directly within the project record. The system supports both simple and complex project structures, allowing for real-time updates, progress tracking, and integration with financial and resource management modules. This ensures that all project activities are visible, measurable, and aligned with overall project objectives.

#### Manage projects (Plan project tasks in Dynamics 365 Project Operations) (80.30.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjTable
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

On the Projects page, perform the work that backs "Plan project tasks in Dynamics 365 Project Operations".

Test cases:

- `80.30.040.100.100.100` Create a Projects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.040.100.100.200` View a Projects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.040.100.100.300` Update a Projects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.040.100.100.400` Delete a Projects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Plan project tasks in Dynamics 365 Business Central (80.30.040.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

### Use the Work Breakdown Structure (WBS) to plan project tasks in Dynamics 365 Project Operations for manufacturing (80.30.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

The Work Breakdown Structure (WBS) in Dynamics 365 Project Operations provides a hierarchical framework for decomposing a project into manageable work packages and tasks. In a stocked/production-based deployment, WBS supports the integration of tasks with inventory, procurement, and production activities. Users can define deliverables, assign resources, link tasks to material requirements, and track progress at multiple levels. The WBS enables detailed planning, cost tracking, and alignment with supply chain processes, making it ideal for construction, manufacturing, or infrastructure projects.

#### Plan and manage the project (Use the Work Breakdown Structure (WBS) to plan project tasks in Dynamics 365 Project Operations for manufacturing) (80.30.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Use the Work Breakdown Structure (WBS) to plan project tasks in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.30.040.200.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Plan project tasks with Microsoft Project (80.30.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project setup

Microsoft Project offers advanced scheduling and task management capabilities, allowing project managers to create detailed project plans, define dependencies, allocate resources, and manage timelines. Integration with Dynamics 365 F\&O enables synchronization of tasks, schedules, and resource assignments, ensuring that project plans are reflected in operational and financial systems. Microsoft Project is ideal for complex projects requiring granular planning, scenario analysis, and critical path management.

### Import project plan from a third-party planning tool into Dynamics 365 Project Operations (80.30.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Dynamics 365 Project Operations supports the import of project plans from third-party planning tools (such as Primavera P6, Smartsheet, or others) via standard file formats (e.g., XML, CSV). This allows organizations to leverage existing planning investments while consolidating project and task data in Dynamics 365. Imported plans can include tasks, dependencies, resource assignments, and schedules, which are mapped to Dynamics 365 project records for integrated management and reporting.

#### Plan and manage the project (Import project plan from a third-party planning tool into Dynamics 365 Project Operations) (80.30.040.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Import project plan from a third-party planning tool into Dynamics 365 Project Operations".

Test cases:

- `80.30.040.400.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Import a project plan from Microsoft Project into Dynamics 365 Project Operations (80.30.040.410)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

Dynamics 365 Project Operations provides native integration with Microsoft Project, enabling users to import project plans, including tasks, dependencies, schedules, and resource assignments. This ensures that detailed project planning performed in Microsoft Project is seamlessly transferred to Dynamics 365 for execution, tracking, and reporting. The integration supports bidirectional updates, allowing changes in either system to be reflected in the other.

### Import a project plan from Excel in Dynamics 365 Project Operations (80.30.040.420)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Dynamics 365 Project Operations allows users to import project plans from Excel, enabling rapid creation or update of project tasks, schedules, and assignments. Excel templates can be used to capture task details, dependencies, and resource allocations, which are then mapped to Dynamics 365 project records. This feature is particularly useful for organizations that rely on spreadsheets for initial planning or for bulk updates to project data.

#### Plan and manage the project (Import a project plan from Excel in Dynamics 365 Project Operations) (80.30.040.420.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Import a project plan from Excel in Dynamics 365 Project Operations".

Test cases:

- `80.30.040.420.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Integrate with an external scheduler into Dynamics 365 Project Operations (80.30.040.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Dynamics 365 Project Operations supports integration with external scheduling tools, enabling organizations to synchronize project tasks, dependencies, and schedules across systems. This integration ensures that project plans developed in specialized scheduling tools are reflected in Dynamics 365 for execution, resource management, and financial tracking. The system supports bidirectional updates, allowing for real-time collaboration and alignment between planning and execution teams.

#### Plan and manage the project (Integrate with an external scheduler into Dynamics 365 Project Operations) (80.30.040.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Integrate with an external scheduler into Dynamics 365 Project Operations".

Test cases:

- `80.30.040.500.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Generate project task plans using Copilot in Dynamics 365 Project Operations (80.30.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/project-operations/project-management/copilot-features

Project managers use Copilot in Dynamics 365 Project Operations to generate a task plan from a project description. Copilot suggests tasks with durations and effort, which the project manager reviews and adjusts in the project schedule before work begins.

### Plan and track project tasks using the Project Manager agent in Microsoft Planner (80.30.040.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://support.microsoft.com/planner/copilot/create-a-plan-from-scratch-with-planner-agent

Teams use the Project Manager agent in Microsoft Planner to turn plan goals into a task list, have the agent complete assigned tasks, and produce status reports on progress. The plan owner reviews the generated tasks and agent output to keep the project on track.

## Assign project resources (80.30.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.2.1 Manage service delivery resource demand
- Functional area: Business process catalog > Project to profit

Assigning project resources in Dynamics 365 finance and operations apps involves linking specific personnel, equipment, or materials to project tasks or phases. The system supports assignment based on availability, skills, and location, and provides visibility into resource workloads and conflicts. Assignments can be made manually or through automated rules, and notifications can be triggered for resource allocation changes. Dynamics 365 finance and operations apps also supports tracking of actual resource usage against planned assignments for performance analysis.

### Use the Work Breakdown Structure (WBS) to plan resource assignments for project tasks in Dynamics 365 Project Operations for manufacturing (80.30.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

In a stocked/production-based deployment, the Work Breakdown Structure (WBS) in Dynamics 365 Project Operations provides a hierarchical framework for organizing project deliverables and tasks. Each WBS element can be linked to specific resource requirements, including labor, equipment, and materials. This enables project managers to assign resources at the work package or task level, ensuring that all necessary resources are available for each phase of the project. The WBS supports integration with inventory, procurement, and production modules, allowing for seamless coordination between project planning and supply chain activities.

#### Plan and manage the project (Use the Work Breakdown Structure (WBS) to plan project tasks in Dynamics 365 Project Operations for manufacturing) (80.30.050.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Use the Work Breakdown Structure (WBS) to plan project tasks in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.30.050.100.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Assign project resources in Microsoft Project (80.30.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Project delivery > Project setup

Dynamics 365 Project Operations allows project managers to manually assign resources—such as personnel, equipment, or materials—to projects or specific tasks. This can be done directly within the project record, using resource pools, skill matrices, and availability calendars. Manual assignment provides flexibility for ad hoc or rapidly changing project environments, ensuring that resource allocation can be tailored to specific project needs.

### Define characteristics of resources in Dynamics 365 Business Central (80.30.050.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Establish consistent processes for inventory counting by mandating specific steps

### Manually assign resources to a project  in Dynamics 365 Project Operations (80.30.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Establish consistent processes for inventory counting by mandating specific steps

#### Plan and manage the project (Manually assign resources to a project  in Dynamics 365 Project Operations) (80.30.050.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Manually assign resources to a project  in Dynamics 365 Project Operations".

Test cases:

- `80.30.050.300.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Import resource assignments from a third-party to Dynamics 365 Project Operations (80.30.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Dynamics 365 Project Operations supports the import of resource assignments from third-party planning or scheduling tools via standard file formats (e.g., XML, CSV). This enables organizations to leverage existing planning investments while consolidating resource data in Dynamics 365. Imported assignments can include personnel, equipment, and material allocations, which are mapped to Dynamics 365 project records for integrated management and reporting.

#### Plan and manage the project (Import resource assignments from a third-party to Dynamics 365 Project Operations) (80.30.050.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Import resource assignments from a third-party to Dynamics 365 Project Operations".

Test cases:

- `80.30.050.400.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually assign resources to a project in Dynamics 365 Business Central (80.30.050.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Assign resources from another company in Dynamics 365 Project Operations (80.30.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

#### Plan and manage the project (Assign resources from another company in Dynamics 365 Project Operations) (80.30.050.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Assign resources from another company in Dynamics 365 Project Operations".

Test cases:

- `80.30.050.500.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Request resources for a project in Dynamics 365 Project Operations (80.30.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Dynamics 365 Project Operations enables project managers to formally request resources for a project, triggering workflows for resource identification, approval, and assignment. Requests can specify required skills, availability, location, and other criteria. The system supports automated matching, approval routing, and notifications, ensuring that resource requests are fulfilled efficiently and in alignment with project needs.

#### Plan and manage the project (Request resources for a project in Dynamics 365 Project Operations) (80.30.050.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Project management
- Menu item: ProjManagementWorkspace
- Functional area: Functional areas > Operations > Project delivery > Project setup
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/practice-manager-power-bi; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

On the Project management page, perform the work that backs "Request resources for a project in Dynamics 365 Project Operations".

Test cases:

- `80.30.050.600.100.200` View a Project management record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Forecast project resources (80.30.060.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.2.2 Create and manage resource plan
- Functional area: Business process catalog > Project to profit

Forecasting project resources in Dynamics 365 finance and operations apps enables organizations to predict future resource needs based on project schedules, task plans, and historical data. The system supports scenario analysis, resource leveling, and what-if modeling to optimize resource allocation and minimize bottlenecks. Forecasts can be generated at various levels (project, task, resource type) and are integrated with financial forecasting for comprehensive project planning.

### Create project forecasts in Dynamics 365 Project Operations (80.30.060.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

Creating project forecasts in Dynamics 365 Project Operations enables organizations to estimate future resource needs, costs, and revenues for projects. Forecasts can be generated at the project, phase, or task level, and can include labor, materials, equipment, and expenses. The system supports both top-down and bottom-up forecasting, allowing project managers to model different scenarios and adjust forecasts as project conditions change. Forecasts are integrated with project budgets, actuals, and financial reporting, providing a comprehensive view of project performance and enabling proactive decision-making.

#### Manage project forecasts and budgets (Create project forecasts in Dynamics 365 Project Operations) (80.30.060.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Create project forecasts in Dynamics 365 Project Operations".

Test cases:

- `80.30.060.100.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.100.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.100.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define characteristics required for project task in Dynamics 365 Business Central (80.30.060.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

### Use the Work Breakdown Structure to create a project forecast in Dynamics 365 Project Operations for manufacturing (80.30.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

By using workflow, set specific processes and procedures to ensure adherence to warehouse policies

#### Manage project forecasts and budgets (Use the Work Breakdown Structure to create a project forecast in Dynamics 365 Project Operations for manufacturing) (80.30.060.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Use the Work Breakdown Structure to create a project forecast in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.30.060.200.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.200.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.200.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Business Performance Planning to create project forecasts in Dynamics 365 Finance (80.30.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

Business Performance Planning (BPP) in Dynamics 365 Finance provides advanced tools for creating, managing, and analyzing project forecasts as part of broader financial and operational planning. BPP enables organizations to model multiple scenarios, set targets, and align project forecasts with corporate budgets and strategic objectives. The system supports integration with project operations, resource management, and financial reporting, providing a unified platform for planning and performance management.

#### Manage project forecasts and budgets (Use Business Performance Planning to create project forecasts in Dynamics 365 Finance) (80.30.060.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Use Business Performance Planning to create project forecasts in Dynamics 365 Finance".

Test cases:

- `80.30.060.300.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.300.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.300.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually create a work breakdown structure in Dynamics 365 Business Central (80.30.060.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Define steps and requirements for replenishment to ensure consistency of proper procedures

### Sync forecasts from project estimates in Dynamics 365 Project Operations (80.30.060.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project quotations
- Menu item: SalesQuotationsListPage_Proj
- Functional area: Functional areas > Operations > Project delivery > Project setup

Define steps and requirements for replenishment to ensure consistency of proper procedures

#### Manage project quotations (Sync forecasts from project estimates in Dynamics 365 Project Operations) (80.30.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > Project quotations
- Menu item: SalesQuotationsListPage_Proj
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the Project quotations page, perform the work that backs "Sync forecasts from project estimates in Dynamics 365 Project Operations".

Test cases:

- `80.30.060.400.100.100` Create a Project quotations record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.400.100.200` View a Project quotations record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Sync project budgets from Dataverse to forecasts in Dynamics 365 Project Operations (80.30.060.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

Dynamics 365 Project Operations supports synchronization of project budgets stored in Microsoft Dataverse with project forecasts. This ensures that forecasted resource needs, costs, and revenues are aligned with approved budgets, and that any changes in budget are reflected in project forecasts. The integration supports automated updates, audit trails, and reporting, enabling organizations to maintain financial control and compliance across projects.

#### Manage project forecasts and budgets (Sync project budgets from Dataverse to forecasts in Dynamics 365 Project Operations) (80.30.060.500.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Sync project budgets from Dataverse to forecasts in Dynamics 365 Project Operations".

Test cases:

- `80.30.060.500.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.500.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.060.500.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Manage project budget (80.30.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 5.2.2 Create and manage resource plan
- Functional area: Business process catalog > Project to profit

Managing project budgets in Dynamics 365 F\&O involves establishing, monitoring, and controlling the financial plan for a project. The system supports budget creation at multiple levels (overall, phase, task), budget revisions, and real-time tracking of actuals vs. budget. Dynamics 365 finance and operations apps provides tools for cost control, variance analysis, and integration with procurement and expense management. Budget workflows ensure that changes are reviewed and approved according to governance policies.

### Budget projects in Dynamics 365 Project Operations Core (80.30.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project setup

In a lite deployment of Dynamics 365 Project Operations, project budgeting focuses on capturing high-level cost estimates and revenue projections for professional services or project-based organizations. Users can define budgets at the project or phase level, allocate costs to labor, expenses, and subcontractors, and track budget revisions over the project lifecycle. The system supports integration with time and expense management, enabling real-time visibility into budget consumption and variance analysis.

### Budget projects in Dynamics 365 Business Central (80.30.070.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Project delivery > Project setup

Define steps and requirements for receiving to ensure consistency of proper procedures

### Budget projects in Dynamics 365 Project Operations Integrated with ERP (80.30.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

Define steps and requirements for receiving to ensure consistency of proper procedures

#### Manage project forecasts and budgets (Budget projects in Dynamics 365 Project Operations Integrated with ERP) (80.30.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Budget projects in Dynamics 365 Project Operations Integrated with ERP".

Test cases:

- `80.30.070.200.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.200.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.200.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Budget projects in Dynamics 365 Project Operations for manufacturing (80.30.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

In a stocked/production-based deployment, project budgeting includes materials, inventory, and production costs in addition to labor and expenses. Budgets can be allocated to specific work packages or tasks within the Work Breakdown Structure (WBS), and are integrated with procurement, inventory, and production modules. The system supports tracking of material consumption, production orders, and cost variances, providing comprehensive financial control for complex projects.

#### Manage project forecasts and budgets (Budget projects in Dynamics 365 Project Operations for manufacturing) (80.30.070.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Budget projects in Dynamics 365 Project Operations for manufacturing".

Test cases:

- `80.30.070.300.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.300.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.300.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the budgeting module to budget projects in Dynamics 365 Finance (80.30.070.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

The budgeting module in Dynamics 365 Finance provides advanced tools for creating, managing, and controlling project budgets. Users can define multi-level budgets, set up budget control rules, and track budget revisions and approvals. The module supports integration with procurement, expense management, and financial reporting, enabling organizations to maintain financial discipline and compliance across all projects.

#### Manage project forecasts and budgets (Use the budgeting module to budget projects in Dynamics 365 Finance) (80.30.070.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Use the budgeting module to budget projects in Dynamics 365 Finance".

Test cases:

- `80.30.070.400.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.400.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.400.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use a financial dimension to budget projects in Dynamics 365 Finance (80.30.070.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

Financial dimensions in Dynamics 365 Finance allow organizations to allocate and track project budgets by department, cost center, region, or other attributes. Budgets can be created and reported at the dimension level, providing granular visibility into project costs and enabling multi-dimensional analysis. This approach supports flexible reporting and alignment with organizational structures.

#### Manage project forecasts and budgets (Use a financial dimension to budget projects in Dynamics 365 Finance) (80.30.070.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Use a financial dimension to budget projects in Dynamics 365 Finance".

Test cases:

- `80.30.070.500.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.500.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.500.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Microsoft Project to budget projects (80.30.070.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Project delivery > Project setup

Microsoft Project enables detailed project budgeting through advanced scheduling, resource allocation, and cost estimation. Budgets created in Microsoft Project can be imported into Dynamics 365 Finance, ensuring that project plans and financial data are aligned. The integration supports bidirectional updates, allowing changes in either system to be reflected in the other.

### Use Business Performance Planning to budget projects in Dynamics 365 Finance (80.30.070.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

Business Performance Planning (BPP) in Dynamics 365 Finance provides advanced tools for creating, managing, and analyzing project budgets as part of broader financial and operational planning. BPP enables organizations to model multiple scenarios, set targets, and align project budgets with corporate objectives. The system supports integration with project operations, resource management, and financial reporting, providing a unified platform for planning and performance management.

#### Manage project forecasts and budgets (Use Business Performance Planning to budget projects in Dynamics 365 Finance) (80.30.070.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Use Business Performance Planning to budget projects in Dynamics 365 Finance".

Test cases:

- `80.30.070.700.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.700.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.700.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Import project budgets from a third-party to Dynamics 365 Project Operations (80.30.070.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

Dynamics 365 Project Operations supports the import of project budgets from third-party planning or financial tools via standard file formats (e.g., XML, CSV). This enables organizations to leverage existing budgeting investments while consolidating budget data in Dynamics 365. Imported budgets can include labor, materials, equipment, and expenses, which are mapped to Dynamics 365 project records for integrated management and reporting.

#### Manage project forecasts and budgets (Import project budgets from a third-party to Dynamics 365 Project Operations) (80.30.070.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All project forecasts
- Menu item: ProjForecastListPagev2
- Functional area: Functional areas > Operations > Project delivery > Project setup

On the All project forecasts page, perform the work that backs "Import project budgets from a third-party to Dynamics 365 Project Operations".

Test cases:

- `80.30.070.800.100.200` View a All project forecasts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.800.100.300` Update a All project forecasts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `80.30.070.800.100.400` Delete a All project forecasts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
