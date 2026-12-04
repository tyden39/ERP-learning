# Manage time and attendance (55.50.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft Copilot Studio
- APQC: 7.1 Develop and manage human resources planning, policies, and strategies
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-performance-growth

Managing employee time and attendance is a critical aspect of organizational efficiency, playing a pivotal role in ensuring optimal workforce productivity and compliance. In today's dynamic business environment, the use of Dynamics 365 products, such as Human Resources, Project Operations, Field Service, and Supply Chain Management, can help organizations streamline these crucial processes. These tools enable an interconnected approach to time and attendance management including leave and absence management, fostering a more cohesive and efficient work environment.

The process of managing employee time and attendance encompasses several key business processes that are supported by Dynamics 365. Organizations typically start by defining and managing time and attendance policies to align with their specific requirements. Dynamics 365 Human Resources supports flexible configuration for leave and absence policies and plans including sick time, paid time off, selling or borrowing leave, and the leave accrual process.

In addition, you can use Dynamics 365 Human Resources to record employee absences and facilitate requests for time off, all seamlessly integrated into the employee self-service experience. In addition, Dynamics 365 Commerce supports the ability to create and managing shifts.

Depending on your industry and time-reporting needs, Dynamics 365 allows employees to create and submit timesheets. This includes time clocks functionality with Dynamics 365 Commerce, Human Resources, and Supply Chain Management. For more complex manufacturing environments, you can use job card terminals on the production floor or the Time and attendance module in Dynamics 365 Supply Chain Management, providing a comprehensive overview of their work hours and production completed. Supervisors can then efficiently review and approve timesheets, ensuring accuracy and compliance.

When you use Dynamics 365 Field Service or Project Operations, you can record time against specific work orders or projects for detailed time reporting that can be easily allocated to the right financial resources for billing, cost recognition, and revenue recognition. The flexibility of the Dynamics 365 platform also allows for easy adjustments and corrections to timesheets, ensuring that the time and attendance data remains accurate and reflective of the dynamic nature of business operations.

Determining the high-level architecture of your solution early in the implementation for your time and attendance business processes is important, but you can leave the configuration and setup to the later stages of your project.


## Develop leave and absence policies (55.50.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

### Create leave and absence plans in Dynamics 365 Human Resources (55.50.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

#### Set up leave and absence plans (Create leave and absence plans in Dynamics 365 Human Resources) (55.50.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

On the Leave and absence plans page, perform the work that backs "Create leave and absence plans in Dynamics 365 Human Resources".

Test cases:

- `55.50.010.200.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.010.200.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.010.200.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.010.200.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Leave and absence > Manage leave > Leave and absence company calendar (55.50.010.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Leave and absence > Manage leave > Leave and absence company calendar
- Menu item: &mi=Display:LeaveCompanyCalendar
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

Read-only inspection of Leave and absence > Manage leave > Leave and absence company calendar through &mi=Display:LeaveCompanyCalendar. Leave-plan company-calendar scope and view-options inspection; no calendar creation or leave request. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.50.010.200.110.100` Read Leave and absence > Manage leave > Leave and absence company calendar — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Open exact LeaveCompanyCalendar, assert LeaveGanttCalendar and caller company. Read actual StartDate/EndDate and optional displayed Manager/Department scope before describing the company calendar. - 3. Open actual ViewOptions to LeaveGanttCalendarViewOptions and read ApprovedRequest, PendingRequest, WithRequests, WithoutRequests and WithBirthdays. The observed yes/yes/yes/no/no are current state, not approved defaults. - 4. Close view options and parent without Apply when only reading. If changes are later requested, require caller-provided dates/preferences and separately validated reference resolution; do not manufacture a calendar record. - 5. Return actual matching values and scope or explicit missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, Apply, activation or generation.

#### Create and configure a legacy leave type in Dynamics 365 Human Resources (55.50.010.200.600)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Workers > Leave > Leave types
- Menu item: HcmLeaveType
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

Maintain the distinct legacy leave-category definition for the approved leave-plan setup. Entitlement, accrual, worker history and payroll treatment are separate.

Test cases:

- `55.50.010.200.600.100` View legacy leave type — Read the exact existing legacy leave definition and its readonly pay linkage, without recording leave or changing a policy.

#### Create and configure an HR work calendar in Dynamics 365 Human Resources (55.50.010.200.610)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Leave and absence > Setup > Calendars > Calendars
- Menu item: HcmWorkCalendarTable
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

Maintain the captured HR calendar identity/name as part of approved leave-plan setup. Working dates, holidays, shifts and worker assignment remain separate.

Test cases:

- `55.50.010.200.610.100` View HR work calendar — Read the exact accepted HR calendar identity/name, not a similarly named resource or production calendar.
- `55.50.010.200.610.200` Create basic HR work-calendar definition — Create only the approved HR calendar identity/name through its actual NewCalendar popup and Create command.

## Record employee absences (55.50.020.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Microsoft Copilot Studio
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

In base Dynamics 365 Finance & Operations, recording employee absences enables organizations to track leave, sick days, and other types of absences. The system supports integration with HR modules, allowing for automated accrual calculations, absence approvals, and reporting. Absence data can be used for payroll processing, compliance, and workforce planning.

### Record employee absences in Employee self service for Dynamics 365 Human Resources (55.50.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

Employee self-service in Dynamics 365 Human Resources empowers employees to directly record their own absences, such as vacation, sick leave, or other time off, through a secure portal. This process typically includes selecting absence types, specifying dates, and submitting requests for approval. The system can automate notifications to managers, update attendance records, and integrate absence data into payroll and performance management modules. This self-service capability streamlines absence management, reduces administrative overhead, and enhances transparency for both employees and HR teams.

#### Set up leave and absence plans (Record employee absences in Employee self service for Dynamics 365 Human Resources) (55.50.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

On the Leave and absence plans page, perform the work that backs "Record employee absences in Employee self service for Dynamics 365 Human Resources".

Test cases:

- `55.50.020.100.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.100.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.100.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.100.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Record employee absences on behalf of an employee in Dynamics 365 Human Resources (55.50.020.110)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

Managers or HR representatives can record absences on behalf of employees in Dynamics 365 Human Resources. This process allows for centralized management of absences, ensuring accurate tracking when employees are unable to self-report. The system supports various absence types, approval workflows, and integration with payroll and compliance reporting. This capability is essential for organizations needing to maintain comprehensive attendance records and support regulatory requirements.

#### Set up leave and absence plans (Record employee absences on behalf of an employee in Dynamics 365 Human Resources) (55.50.020.110.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

On the Leave and absence plans page, perform the work that backs "Record employee absences on behalf of an employee in Dynamics 365 Human Resources".

Test cases:

- `55.50.020.110.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.110.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.110.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.110.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Record employee absences in the production manufacturing execution device with Dynamics 365 Supply Chain Management (55.50.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

In manufacturing environments, employee absences can be recorded directly through production floor devices integrated with Dynamics 365 Supply Chain Management. This enables real-time tracking of workforce availability, supports shift planning, and ensures accurate labor cost allocation. Absence data captured on the shop floor can be linked to production orders, resource scheduling, and payroll processing, providing a seamless connection between HR and operations.

#### Set up leave and absence plans (Record employee absences in the production manufacturing execution device with Dynamics 365 Supply Chain Management) (55.50.020.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

On the Leave and absence plans page, perform the work that backs "Record employee absences in the production manufacturing execution device with Dynamics 365 Supply Chain Management".

Test cases:

- `55.50.020.200.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.200.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.200.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.200.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Record employee absences in Dynamics 365 Project Operations (55.50.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

Dynamics 365 Project Operations allows project managers to record employee absences that impact project delivery, resource allocation, and billing. Absence data can be linked to project schedules, timesheets, and cost management, ensuring accurate forecasting and client invoicing. This functionality supports project-based organizations in managing workforce availability and optimizing project outcomes.

### Record employee absences in the Time and attendance module in Dynamics 365 Supply Chain Management (55.50.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

The Time and Attendance module in Dynamics 365 Supply Chain Management enables organizations to record, approve, and analyze employee absences alongside time worked. This module supports complex shift patterns, overtime calculations, and integration with payroll and compliance reporting. Absence data can be used for workforce planning, labor cost analysis, and regulatory compliance.

#### Set up leave and absence plans (Record employee absences in the Time and attendance module in Dynamics 365 Supply Chain Management) (55.50.020.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

On the Leave and absence plans page, perform the work that backs "Record employee absences in the Time and attendance module in Dynamics 365 Supply Chain Management".

Test cases:

- `55.50.020.400.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.400.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.400.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.020.400.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Check leave-of-absence compliance with a Copilot Studio agent (55.50.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Human resources > Payroll > Time and attendance
- References: https://adoption.microsoft.com/scenario-library/human-resources/
https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio

HR teams build an agent in Copilot Studio that checks absence requests and records against leave policy and applicable regulations. The agent connects to HR and benefits systems to confirm eligibility and route approvals, which reduces compliance errors in leave management.

## Manage shifts (55.50.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Teams
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Managing shifts in Dynamics 365 finance and operations apps allows organizations to define work schedules, assign shifts to employees, and track attendance. The system supports shift planning, overtime calculations, and integration with payroll and compliance modules.

### Approve shift trades with the Microsoft Teams Shift app (55.50.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Human resources > Payroll > Labor planning

This scenario enables managers and authorized personnel to review and approve requests from workers to trade scheduled shifts using the Microsoft Teams Shift app. The process typically involves a worker initiating a trade request, which is routed to a manager for approval. Upon approval, the system updates the shift assignments, ensuring compliance with labor rules, coverage requirements, and organizational policies. Integration with Dynamics 365 finance and operations apps allows for seamless tracking of shift changes, audit trails, and downstream impacts on payroll and timekeeping.

### Assign workers to shifts with the Microsoft Teams Shift app (55.50.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Human resources > Payroll > Labor planning

This scenario allows managers to assign workers to specific shifts using the Teams Shift app, with assignments reflected in Dynamics 365 finance and operations apps for timekeeping, payroll, and compliance. The process supports workforce planning, ensuring adequate coverage and adherence to scheduling policies. Dynamics 365 finance and operations apps integration provides visibility into worker availability, labor costs, and compliance with contractual obligations.

### Create shifts with the Microsoft Teams Shift app (55.50.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Human resources > Payroll > Labor planning

This scenario involves creating new shift schedules for workers using the Teams Shift app, with the option to synchronize shift data with Dynamics 365 finance and operations apps for payroll and compliance purposes. The process supports workforce planning, labor forecasting, and ensures that shift data is available for downstream financial and operational processes.

### Handle scheduling conflicts with the Microsoft Teams Shift app (55.50.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Human resources > Payroll > Labor planning

This scenario enables managers to identify and resolve scheduling conflicts (e.g., overlapping shifts, insufficient coverage) using the Teams Shift app, with potential integration to Dynamics 365 finance and operations apps for compliance and payroll impact. The process supports operational efficiency and ensures that labor rules and business requirements are met.

### Trade shifts with other workers with the Microsoft Teams Shift app (55.50.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Human resources > Payroll > Labor planning

This scenario allows workers to initiate and complete shift trades with colleagues using the Teams Shift app, with optional integration to Dynamics 365 finance and operations apps for timekeeping and payroll adjustments. The process supports flexibility in workforce management and ensures accurate tracking of shift changes.

## Request time off (55.50.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Requesting time off in Dynamics 365 finance and operations apps enables employees to submit leave requests, which can be routed through approval workflows. The system tracks leave balances, integrates with payroll, and supports compliance with company policies.

### Request time off in Employee Self-Service with Dynamics 365 Human Resources (55.50.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

This scenario enables employees to initiate time off requests directly through the Employee Self-Service portal in Dynamics 365 Human Resources. Employees can select the type of leave, specify dates, and submit requests for approval. The system automates routing to managers or HR for review, tracks balances, and updates attendance records upon approval. Integration with payroll ensures accurate calculation of leave and pay, while reporting tools provide visibility into leave trends and compliance.

#### Set up leave and absence plans (Request time off in Employee Self-Service with Dynamics 365 Human Resources) (55.50.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

On the Leave and absence plans page, perform the work that backs "Request time off in Employee Self-Service with Dynamics 365 Human Resources".

Test cases:

- `55.50.040.100.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.100.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.100.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.100.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Integrate time off requests from external system with Dynamics 365 Human resources (55.50.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

This scenario covers the automated integration of time off requests originating in an external HR or time management system into Dynamics 365 Human Resources. The integration ensures that approved time off is reflected in Dynamics 365 for payroll, compliance, and reporting purposes. Data flows via secure APIs or middleware, updating employee records and triggering downstream processes such as payroll calculations and absence reporting.

#### Set up leave and absence plans (Integrate time off requests from external system with Dynamics 365 Human resources) (55.50.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

On the Leave and absence plans page, perform the work that backs "Integrate time off requests from external system with Dynamics 365 Human resources".

Test cases:

- `55.50.040.200.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.200.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.200.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.200.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage time off requests in Dynamics 365 Project Operations (55.50.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

This scenario allows project managers and resource planners to view and manage employee time off requests within Dynamics 365 Project Operations. Approved time off is considered in project scheduling, resource allocation, and cost forecasting. The system provides visibility into resource availability and ensures that project timelines and budgets account for planned absences.

### Manually request time off in Dynamics 365 Human Resources (55.50.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

This scenario enables HR administrators or managers to manually enter time off requests on behalf of employees in Dynamics 365 Human Resources. The system supports manual entry for exceptional cases, such as retroactive leave or corrections, and ensures that all time off is accurately recorded for payroll and compliance.

#### Set up leave and absence plans (Manually request time off in Dynamics 365 Human Resources) (55.50.040.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Leave and absence

On the Leave and absence plans page, perform the work that backs "Manually request time off in Dynamics 365 Human Resources".

Test cases:

- `55.50.040.400.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.400.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.400.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.040.400.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Record employee time (55.50.050.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Microsoft Copilot Studio
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Recording employee time in Dynamics 365 finance and operations apps allows organizations to capture hours worked, overtime, and project allocations. The system supports integration with payroll, project accounting, and compliance modules, enabling accurate compensation and reporting.

### Record employee time in an hours journal on a project in Dynamics 365 Project Operations (55.50.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

This scenario involves employees recording their work hours directly into an hours journal associated with a specific project in Dynamics 365 Project Operations. The hours journal serves as a centralized repository for time entries, enabling project managers and finance teams to track labor costs, allocate resources, and ensure accurate billing and payroll processing. The process typically includes selecting the relevant project, entering the hours worked, and submitting the journal for approval. Integration with payroll and financial modules ensures that recorded time flows seamlessly into downstream processes such as invoicing, payroll, and project accounting.

### Record employe time through an integrate to a time clock with Dynamics 365 Project Operations (55.50.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

This scenario describes employees recording their work hours via physical or virtual time clocks, with the captured data integrated into Dynamics 365 Project Operations. Time clock systems automate the collection of clock-in/clock-out events, reducing manual entry errors and streamlining payroll and project cost allocation. Integration ensures that time data is transferred to Dynamics 365 for further processing, approval, and reporting.

### Record employee time through the project floor device in Dynamics 365 Supply Chain Management (55.50.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Payroll > Time and attendance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario involves employees using project floor devices (such as kiosks or tablets) to record time spent on specific tasks or projects within Dynamics 365 Supply Chain Management. The recorded time is used for labor tracking, production reporting, and cost allocation, supporting operational efficiency and accurate payroll processing.

#### Manage worker records (Record employee time through the project floor device in Dynamics 365 Supply Chain Management) (55.50.050.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Payroll > Time and attendance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Record employee time through the project floor device in Dynamics 365 Supply Chain Management".

Test cases:

- `55.50.050.300.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.050.300.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.050.300.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.50.050.300.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use project timesheets to record time in Dynamics 365 Project Operations (55.50.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

This scenario allows employees to enter their work hours on project timesheets within Dynamics 365 Project Operations. Timesheets are submitted for approval and used for project cost tracking, billing, and payroll. The process supports detailed labor allocation and integrates with financial and HR modules for end-to-end visibility.

### Use the time clock in Time and attendance with Dynamics 365 Supply Chain Management (55.50.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

This scenario involves employees using time clocks integrated with the Time and Attendance module in Dynamics 365 Supply Chain Management to record work hours. The system automates time capture, supports shift management, and ensures accurate payroll and compliance reporting.

### Use the Time entry page in Dynamics 365 Project Operations (lite deployment) (55.50.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Payroll > Time and attendance

This scenario allows employees to record their work hours using the Time Entry page in a lite deployment of Dynamics 365 Project Operations. The process is streamlined for organizations that require basic time tracking without advanced project accounting features.

### Reconcile timesheets with a Copilot Studio agent (55.50.050.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Human resources > Payroll > Time and attendance
- References: https://adoption.microsoft.com/scenario-library/human-resources/
https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio

Payroll and HR teams build an agent in Copilot Studio that compares recorded time with schedules and other time data and flags discrepancies before payroll is processed. Reviewers investigate the flagged entries, which improves payroll accuracy and helps prevent time fraud.

## Request travel (55.50.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire

Document link : 55.50.100 Request travel.docx [https://microsoft.sharepoint.com/:w:/t/BusinessApplicationsContentHub/ETsJXgR_BGZImz6uQMYvPLEBeKAAd9pg2cJup0GB_vV88g?e=zEHQy6]

### Use travel requisitions to request travel in Dynamics 365 Finance (55.50.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Expense management

## Manage employee travel (55.50.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.1.2 Develop and implement workforce strategy and policies
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-travel-expenses

Managing employee travel in Dynamics 365 finance and operations apps involves tracking travel arrangements, expenses, and compliance with company policies. The system supports integration with expense management and payroll modules.

### Submit expense report in Dynamics 365 Finance (55.50.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Expense management

In Microsoft Dynamics 365 Finance, employees can submit expense reports to record and request reimbursement for business-related expenditures. The process typically involves entering expense details, attaching receipts, categorizing expenses, and submitting the report for approval. The system supports automated workflows for review and approval, integration with corporate policies, and direct payment processing. Expense reports can be linked to projects, cost centers, or travel requests, ensuring accurate financial tracking and compliance with company policies.

#### Maintain statistics group in Dynamics 365 Finance (55.50.200.100.410)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Calculations and codes > Statistics groups
- Menu item: TrvCostTypeStatistics
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Statistics groups form profile to maintain statistics group in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.50.200.100.410.100` Update statistics group — Prerequisite: open the cached Statistics groups page and perform one profile-supported objective: Update statistics group. Do not infer continuation beyond captured controls.
- `55.50.200.100.410.200` View statistics group — Prerequisite: open the cached Statistics groups page and perform one profile-supported objective: View statistics group. Do not infer continuation beyond captured controls.
- `55.50.200.100.410.300` Open in Microsoft Office — Prerequisite: open the cached Statistics groups page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Create and configure subcategory code in Dynamics 365 Finance (55.50.200.100.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Calculations and codes > Subcategory codes
- Menu item: TrvPBSSubCategoryCodes
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Subcategory codes form profile to create and configure subcategory code in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.50.200.100.420.100` Create subcategory code — Prerequisite: open the cached Subcategory codes page and perform one profile-supported objective: Create subcategory code. Do not infer continuation beyond captured controls.
- `55.50.200.100.420.200` View subcategory code — Prerequisite: open the cached Subcategory codes page and perform one profile-supported objective: View subcategory code. Do not infer continuation beyond captured controls.
- `55.50.200.100.420.300` Delete subcategory code — Prerequisite: open the cached Subcategory codes page and perform one profile-supported objective: Delete subcategory code. Do not infer continuation beyond captured controls.

#### Maintain cash advance account in Dynamics 365 Finance (55.50.200.100.430)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > General > Cash advance accounts
- Menu item: TrvExchsetup
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Cash advance accounts form profile to maintain cash advance account in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.50.200.100.430.100` Update cash advance account — Prerequisite: open the cached Cash advance accounts page and perform one profile-supported objective: Update cash advance account. Do not infer continuation beyond captured controls.
- `55.50.200.100.430.200` View cash advance account — Prerequisite: open the cached Cash advance accounts page and perform one profile-supported objective: View cash advance account. Do not infer continuation beyond captured controls.
- `55.50.200.100.430.300` Open in Microsoft Office — Prerequisite: open the cached Cash advance accounts page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Create and configure delegate in Dynamics 365 Finance (55.50.200.100.440)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > General > Delegates
- Menu item: TrvApprEmplSub
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Delegates form profile to create and configure delegate in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.50.200.100.440.100` Create delegate — Prerequisite: open the cached Delegates page and perform one profile-supported objective: Create delegate. Do not infer continuation beyond captured controls.
- `55.50.200.100.440.200` View delegate — Prerequisite: open the cached Delegates page and perform one profile-supported objective: View delegate. Do not infer continuation beyond captured controls.
- `55.50.200.100.440.300` Delete delegate — Prerequisite: open the cached Delegates page and perform one profile-supported objective: Delete delegate. Do not infer continuation beyond captured controls.

#### Create and configure payment method in Dynamics 365 Finance (55.50.200.100.450)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > General > Payment methods
- Menu item: TrvPaymethod
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Payment methods form profile to create and configure payment method in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.50.200.100.450.100` Create payment method — Prerequisite: open the cached Payment methods page and perform one profile-supported objective: Create payment method. Do not infer continuation beyond captured controls.
- `55.50.200.100.450.200` View payment method — Prerequisite: open the cached Payment methods page and perform one profile-supported objective: View payment method. Do not infer continuation beyond captured controls.
- `55.50.200.100.450.300` Delete payment method — Prerequisite: open the cached Payment methods page and perform one profile-supported objective: Delete payment method. Do not infer continuation beyond captured controls.

#### Create and configure merchant in Dynamics 365 Finance (55.50.200.100.460)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Optional setup > Merchants
- Menu item: TrvExpMerchant
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Merchants form profile to create and configure merchant in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.50.200.100.460.100` Create merchant — Prerequisite: open the cached Merchants page and perform one profile-supported objective: Create merchant. Do not infer continuation beyond captured controls.
- `55.50.200.100.460.200` View merchant — Prerequisite: open the cached Merchants page and perform one profile-supported objective: View merchant. Do not infer continuation beyond captured controls.
- `55.50.200.100.460.300` Delete merchant — Prerequisite: open the cached Merchants page and perform one profile-supported objective: Delete merchant. Do not infer continuation beyond captured controls.

#### Maintain travel location in Dynamics 365 Finance (55.50.200.100.470)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Optional setup > Travel locations
- Menu item: TrvDestinations
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Travel locations form profile to maintain travel location in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.50.200.100.470.100` Update travel location — Prerequisite: open the cached Travel locations page and perform one profile-supported objective: Update travel location. Do not infer continuation beyond captured controls.
- `55.50.200.100.470.200` View travel location — Prerequisite: open the cached Travel locations page and perform one profile-supported objective: View travel location. Do not infer continuation beyond captured controls.
- `55.50.200.100.470.300` Open in Microsoft Office — Prerequisite: open the cached Travel locations page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

### Use the mobile app to create and submit expense reports in Dynamics 365 Finance (55.50.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Expense management

The Dynamics 365 Finance mobile app enables employees to create and submit expense reports from their mobile devices. Users can capture receipts using their phone camera, enter expense details on the go, and submit reports for approval. The app streamlines the expense reporting process, supports policy enforcement, and integrates with backend workflows for review, approval, and payment. Mobile access increases convenience and compliance, especially for employees who travel frequently or work remotely.

### Submit expense reports in customer engagement apps (55.50.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Dynamics 365 Customer Engagement apps (such as Sales or Field Service) can be configured to allow employees to submit expense reports related to customer-facing activities. This functionality supports tracking expenses incurred during sales visits, service calls, or project work, ensuring accurate billing and reimbursement. Expense reports submitted through customer engagement apps can be routed to Dynamics 365 Finance for approval and payment, maintaining a seamless flow of financial data across business units.

### Import and archive credit card transactions automatically from an Azure storage location in Dynamics 365 Finance using Avantiico's AMCS Solution (55.50.200.301)

- Work item type: Scenario
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Pick up credit card transactions for one or many legal entities from an Azure file storage or blob location and archive that file using Avantiico's AMCS Solution.  These credit cards will be processed into the Credit card transactions form to be picked up on expense reports.  This can take a generic format or use the AMEX 1025 format.

### Import and archive credit card transactions automatically from a Sharepoint location in Dynamics 365 Finance using Avantiico's AMCS Solution (55.50.200.302)

- Work item type: Scenario
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Pick up credit card transactions for one or many legal entities from a Sharepoint location and archive that file using Avantiico's AMCS Solution.  This will create records in the Credit Card Transactions form to be picked up and processed as expense reports and can be in a generic or AMEX 1025 file format.

### Import and archive credit card transactions automatically from an SFTP location in Dynamics 365 Finance using Avantiico's AMCS Solution (55.50.200.303)

- Work item type: Scenario
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Pick up credit card transactions for one or many legal entities from an SFTP  location and archive that file using Avantiico's AMCS Solution.  This will create records in the Credit Card Transactions form to be picked up and processed as expense reports and can be in a generic or AMEX 1025 file format.

#### Create a credit card type in Dynamics 365 Finance (55.50.200.303.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Calculations and codes > Credit card types
- Menu item: &mi=Display:TrvCardTypes
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Open Credit card types, invoke New, and invoke Save using only cached profile-captured actions. During discovery, ask how New, Delete, and Save should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of New, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `55.50.200.303.100.100` Create a credit card type — Invoke only the captured New and Save controls and stop after Save.
