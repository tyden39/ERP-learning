# Manage background jobs (99.40.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Power Automate; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate


## Identify background jobs (99.40.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Identify batch jobs in finance and operations apps (99.40.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

## Create background job schedule (99.40.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Create a background job schedule in finance and operations apps (99.40.020.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview

#### Create a background job schedule on the Batch job page (99.40.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Inquiries > Batch jobs > Batch jobs
- Menu item: BatchJob
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-batch-job-critical; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/sysadmin/create-batch-job; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing

On the Batch job page, perform the work that backs "Create a background job schedule in finance and operations apps".

Test cases:

- `99.40.020.100.100.100` Create a Batch job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.020.100.100.200` View a Batch job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.020.100.100.300` Update a Batch job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.020.100.100.400` Delete a Batch job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure active periods for batch job in Dynamics 365 Finance (99.40.020.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Setup > Active periods for batch jobs
- Menu item: BatchJobActivePeriod
- Functional area: Functional areas > Information technology > Applications > System administration

Create and configure active periods for batch job in Dynamics 365 Finance is performed by system administrators when the business needs to review or maintain this surface. Open System administration > Setup > Active periods for batch jobs from the home page. Relevant captured information includes Active period, Name, Active from, Active to. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how permitted processing windows are chosen, what exceptions require out-of-hours processing, and who approves schedule changes. Listen for indicators such as overlapping windows, time-zone differences, and competing batch workloads.

Test cases:

- `99.40.020.100.910.100` Create active periods for batch job — Start at the Dynamics 365 home page with access to System administration > Setup > Active periods for batch jobs. Use an authorized test context and project-supplied values when a record is required. Objective: Create active periods for batch job. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.40.020.100.910.200` View active periods for batch job — Start at the Dynamics 365 home page with access to System administration > Setup > Active periods for batch jobs. Use an authorized test context and project-supplied values when a record is required. Objective: View active periods for batch job. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.40.020.100.910.300` Delete active periods for batch job — Start at the Dynamics 365 home page with access to System administration > Setup > Active periods for batch jobs. Use an authorized test context and project-supplied values when a record is required. Objective: Delete active periods for batch job. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

#### Review batch groups in finance and operations apps (99.40.020.100.920)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: System administration
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Setup > Batch Group
- Menu item: BatchGroup
- Functional area: Functional areas > Information technology > Applications > System administration

Review batch groups in finance and operations apps is performed by system administrators when the business needs to review or maintain this surface. Open System administration > Setup > Batch Group from the home page. Relevant captured information includes Group, AOS instance name, Description. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how workloads are assigned to server capacity, what exceptions affect routing, and who reviews allocation changes. Listen for indicators such as unbalanced workloads, incorrect instance assignment, and unclear support ownership.

Test cases:

- `99.40.020.100.920.200` View batch group — Start at the Dynamics 365 home page with access to System administration > Setup > Batch Group. Use an authorized test context and project-supplied values when a record is required. Objective: View batch group. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Create a background job schedule in customer engagement apps (99.40.020.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job

## Configure and run background jobs (99.40.030.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Power Automate; Project Operations
- Functional area: Business process catalog > Administer to operate

### Create a batch schedule (99.40.030.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Review system job parameters in Dynamics 365 Finance (99.40.030.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > System job parameters
- Menu item: &mi=Display:SystemJobParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Review the four exact captured system-job parameter sections. During discovery, ask which captured maintenance area is in scope; no parameter fields, schedule changes, crawler execution, Save result, or downstream job outcome are asserted. During discovery, ask how Save should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Save, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.40.030.100.100.100` View system job parameter sections — Test type: Read. Review only the exact captured parameter tabs; no fields or Save outcome are inferred.

### Create Power Automate flows (99.40.030.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Information technology > Applications > System administration

## Monitor background jobs (99.40.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Power Automate; Project Operations
- Functional area: Business process catalog > Administer to operate

### Monitor batch jobs (99.40.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Monitor Power Automate flow runs (99.40.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Information technology > Applications > System administration

## Retry background jobs (99.40.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Retry background jobs in finance and operations apps (99.40.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview

#### Retry background jobs on the Batch job page (99.40.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Inquiries > Batch jobs > Batch jobs
- Menu item: BatchJob
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-batch-job-critical; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/sysadmin/create-batch-job; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing

On the Batch job page, perform the work that backs "Retry background jobs in finance and operations apps".

Test cases:

- `99.40.050.100.100.100` Create a Batch job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.050.100.100.200` View a Batch job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.050.100.100.300` Update a Batch job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.050.100.100.400` Delete a Batch job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Retry background jobs in customer engagement apps (99.40.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job

## Handle background job errors and exceptions (99.40.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Handle background job errors and exceptions in finance and operations apps (99.40.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview

#### Handle background job errors on the Batch job page (99.40.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Inquiries > Batch jobs > Batch jobs
- Menu item: BatchJob
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-batch-job-critical; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/sysadmin/create-batch-job; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing

On the Batch job page, perform the work that backs "Handle background job errors and exceptions in finance and operations apps".

Test cases:

- `99.40.060.100.100.100` Create a Batch job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.060.100.100.200` View a Batch job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.060.100.100.300` Update a Batch job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.40.060.100.100.400` Delete a Batch job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Handle background job errors and exceptions in customer engagement apps (99.40.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job

## Analyze background job performance and history (99.40.070.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Analyze batch job performance and history in finance and operations apps (99.40.070.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

## Maintain and optimize background jobs (99.40.080.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Business process catalog > Administer to operate

### Adjust batch jobs (99.40.080.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

## Clean up and archive background jobs (99.40.090.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Clean up and archive background jobs in finance and operations apps (99.40.090.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview

### Clean up and archive background jobs in customer engagement apps (99.40.090.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/power-platform/admin/cancel-delete-system-job
