# Recruit and onboard talent (55.10.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 7.2 Recruit, source, and select employees
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-plan-recruit-workforce-overview

Planning and recruiting represent a foundational business process area that is upstream of most business processes across a business. It's important that you define department structures, and define and manage jobs and positions, so that you can assign workers to tasks. In addition, before you can record time and attendance, and pay employees, you must create and manage shifts, and define work calendars and schedules. You should plan and recruit your workforce early in the implementation, because the associated configurations are required to support day-to-day operations and business processes.

Input from various stakeholders is required to complete these steps. The list includes but isn't limited to the following roles:

- Finance is required to define the relevant financial dimensions.
- HR and Administrative stakeholders are required to define organizational details.
- IT Operations might be required to import data.


## Budget workforce (55.10.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- APQC: 7.2.1 Manage employee requisitions
- Functional area: Business process catalog > Hire to retire

### Use position forecasting to plan and manage budget for headcount in Dynamics 365 Finance (55.10.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Setup > Position forecasting > Forecast positions
- Menu item: HcmPositionForecastList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/position-forecasting

Position forecasting in Dynamics 365 Finance enables organizations to anticipate and manage workforce costs by projecting future headcount needs and associated expenses. This scenario leverages historical data, planned organizational changes, and strategic business objectives to model staffing requirements. Users can create forecasts for positions, analyze budget impacts, and adjust plans to align with financial goals. The system supports scenario planning, allowing HR and Finance teams to collaborate on workforce strategies, ensuring that hiring aligns with budgetary constraints and organizational growth plans.

#### Set up forecast positions (Use position forecasting to plan and manage budget for headcount in Dynamics 365 Finance) (55.10.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Setup > Position forecasting > Forecast positions
- Menu item: HcmPositionForecastList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/position-forecasting

On the Forecast positions page, perform the work that backs "Use position forecasting to plan and manage budget for headcount in Dynamics 365 Finance".

Test cases:

- `55.10.040.100.100.200` View a Forecast positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.040.100.100.300` Update a Forecast positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.040.100.100.400` Delete a Forecast positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the general ledger to budget for headcount in Dynamics 365 Finance (55.10.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Setup > Position forecasting > Forecast positions
- Menu item: HcmPositionForecastList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/position-forecasting

Budgeting for headcount via the general ledger in Dynamics 365 Finance allows organizations to allocate and monitor labor costs directly within their financial planning processes. This scenario involves setting up budget lines for salaries, wages, and related expenses, linking them to organizational units or projects. The system provides tools for tracking actual versus budgeted headcount costs, integrating payroll data, and supporting financial reporting and compliance. This approach ensures that workforce expenses are tightly controlled and visible within the broader context of organizational budgeting and forecasting.

#### Set up forecast positions (Use the general ledger to budget for headcount in Dynamics 365 Finance) (55.10.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Setup > Position forecasting > Forecast positions
- Menu item: HcmPositionForecastList
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/position-forecasting

On the Forecast positions page, perform the work that backs "Use the general ledger to budget for headcount in Dynamics 365 Finance".

Test cases:

- `55.10.040.200.100.200` View a Forecast positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.040.200.100.300` Update a Forecast positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.040.200.100.400` Delete a Forecast positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use manager requests to request new workers in Dynamics 365 Human Resources (55.10.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

The manager request process in Dynamics 365 Human Resources empowers managers to initiate requests for new positions or workers directly within the system. This scenario streamlines the requisition, approval, and onboarding workflow by allowing managers to submit requests, track approvals, and monitor the status of new hires. The process integrates with position control, budgeting, and onboarding modules, ensuring that all new worker requests align with organizational policies and budget constraints.

#### Manage worker records (Use manager requests to request new workers in Dynamics 365 Human Resources) (55.10.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Use manager requests to request new workers in Dynamics 365 Human Resources".

Test cases:

- `55.10.040.300.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.040.300.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.040.300.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.040.300.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## List open positions (55.10.045.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.2.1 Manage employee requisitions
- Functional area: Business process catalog > Hire to retire

Listing open positions in Dynamics 365 finance and operations apps allows organizations to maintain a catalog of vacancies, including job descriptions, requirements, and status. The system supports integration with recruitment modules, enabling HR to track open positions, manage approvals, and monitor progress toward filling roles. Positions can be linked to organizational structure and budget, providing a comprehensive view of workforce needs.

### List open positions on your website integrated with Dynamics 365 Human Resources (55.10.045.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario enables organizations to publish open job positions directly to their corporate website, leveraging integration with Dynamics 365 Human Resources. The integration ensures that job postings are synchronized in real time, reflecting current vacancies, job descriptions, and requirements as maintained in Dynamics 365. Applicants can view and apply for positions online, and their submissions are automatically routed back into Dynamics 365 for tracking and further processing. This streamlines recruitment, reduces manual entry, and ensures consistency between internal HR records and public-facing job listings.

#### Manage positions (List open positions on your website integrated with Dynamics 365 Human Resources) (55.10.045.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "List open positions on your website integrated with Dynamics 365 Human Resources".

Test cases:

- `55.10.045.100.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.100.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.100.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.100.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### List open positions on a job board integrated with Dynamics 365 Human Resources (55.10.045.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario allows organizations to publish open positions to external job boards (e.g., Indeed, Glassdoor) via integration with Dynamics 365 Human Resources. Job details maintained in Dynamics 365 are automatically pushed to selected job boards, ensuring broad visibility and efficient candidate sourcing. Applications received through job boards are fed back into Dynamics 365 for centralized tracking and workflow management, supporting streamlined recruitment and compliance.

#### Manage positions (List open positions on a job board integrated with Dynamics 365 Human Resources) (55.10.045.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "List open positions on a job board integrated with Dynamics 365 Human Resources".

Test cases:

- `55.10.045.200.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.200.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.200.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.200.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### List open positions on a SharePoint page integrated with Dynamics 365 Human Resources (55.10.045.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Recruiting

This scenario enables organizations to display open positions on an internal SharePoint site, integrated with Dynamics 365 Human Resources. HR teams can manage job postings in Dynamics 365, which are automatically surfaced on SharePoint for employee visibility and internal mobility. The integration supports real-time updates, centralized management, and streamlined internal application processes.

### List open positions with LinkedIn Recruiter (55.10.045.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting

This scenario allows organizations to publish open positions to LinkedIn Recruiter directly from Dynamics 365 Human Resources. Job postings are synchronized between Dynamics 365 and LinkedIn, enabling recruiters to manage candidate pipelines efficiently. Applications and candidate data flow back into Dynamics 365 for tracking, workflow, and compliance purposes.

#### Manage positions (List open positions with LinkedIn Recruiter) (55.10.045.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the All positions page, perform the work that backs "List open positions with LinkedIn Recruiter".

Test cases:

- `55.10.045.400.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.400.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.400.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.400.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually list open positions on job boards (55.10.045.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting

This scenario allows organizations to publish open positions to LinkedIn Recruiter directly from Dynamics 365 Human Resources. Job postings are synchronized between Dynamics 365 and LinkedIn, enabling recruiters to manage candidate pipelines efficiently. Applications and candidate data flow back into Dynamics 365 for tracking, workflow, and compliance purposes.

#### Manage positions (Manually list open positions on job boards) (55.10.045.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the All positions page, perform the work that backs "Manually list open positions on job boards".

Test cases:

- `55.10.045.500.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.500.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.500.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.045.500.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Recruit new talent (55.10.050.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Copilot Cowork
- APQC: 7.2.2 Recruit/Source candidates
- Functional area: Business process catalog > Hire to retire

Recruiting new talent in Dynamics 365 finance and operations apps involves managing the end-to-end recruitment process, from posting vacancies to tracking applicants and coordinating interviews. The system supports integration with applicant tracking systems, enabling seamless data flow between recruitment and HR modules. Dynamics 365 can automate workflows for approvals, candidate communications, and onboarding preparation.

### Recruit talent using Mass hiring projects in Dynamics 365 Human Resources (55.10.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

Mass hiring projects in Dynamics 365 Human Resources enable organizations to efficiently recruit large numbers of employees for specific roles or projects. The functionality supports bulk requisition creation, candidate management, and streamlined onboarding processes, allowing HR teams to manage high-volume recruitment campaigns with standardized workflows, automated communications, and integrated compliance checks. This scenario is designed to facilitate rapid workforce scaling, often required for seasonal, project-based, or expansion-driven hiring needs, ensuring consistency and auditability throughout the recruitment lifecycle.

#### Manage recruiting requests (Recruit talent using Mass hiring projects in Dynamics 365 Human Resources) (55.10.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the Recruiting requests page, perform the work that backs "Recruit talent using Mass hiring projects in Dynamics 365 Human Resources".

Test cases:

- `55.10.050.100.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Recruit talent using recruiting in Dynamics 365 Human Resources (55.10.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

Recruiting in Dynamics 365 Human Resources provides a comprehensive platform for managing the end-to-end recruitment process, from requisition creation to candidate selection and onboarding. The system supports job postings, candidate tracking, interview scheduling, offer management, and compliance documentation, all within a unified HR environment. Integration with other Dynamics 365 modules ensures seamless data flow and reporting, enabling organizations to optimize talent acquisition strategies and maintain regulatory compliance.

#### Manage recruiting requests (Recruit talent using recruiting in Dynamics 365 Human Resources) (55.10.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the Recruiting requests page, perform the work that backs "Recruit talent using recruiting in Dynamics 365 Human Resources".

Test cases:

- `55.10.050.200.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Recruit talent using the recruitment app in Dynamics 365 Human Resources (55.10.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

The recruitment app in Dynamics 365 Human Resources offers a specialized interface for managing recruitment campaigns, candidate pipelines, and onboarding activities. It enables HR professionals to create job requisitions, manage candidate pools, conduct interviews, and facilitate onboarding, all while maintaining compliance and data integrity. The app integrates with core HR and payroll modules, supporting a seamless transition from candidate to employee.

#### Manage recruiting requests (Recruit talent using the recruitment app in Dynamics 365 Human Resources) (55.10.050.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the Recruiting requests page, perform the work that backs "Recruit talent using the recruitment app in Dynamics 365 Human Resources".

Test cases:

- `55.10.050.300.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Recruit talent from a request to recruit from Manager self-service in Dynamics 365 Human Resources (55.10.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

Manager self-service in Dynamics 365 Human Resources empowers managers to initiate recruitment requests directly from their dashboards. This scenario streamlines the requisition process, allowing managers to specify job requirements, trigger approval workflows, and monitor recruitment progress. The system ensures transparency, accountability, and compliance throughout the recruitment lifecycle, integrating with HR and payroll modules for seamless onboarding.

#### Manage recruiting requests (Recruit talent from a request to recruit from Manager self-service in Dynamics 365 Human Resources) (55.10.050.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the Recruiting requests page, perform the work that backs "Recruit talent from a request to recruit from Manager self-service in Dynamics 365 Human Resources".

Test cases:

- `55.10.050.400.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Recruit talent using an integration with a third-party applicant tracking system (55.10.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

Integration with a third-party applicant tracking system (ATS) in Dynamics 365 Human Resources enables organizations to leverage specialized recruiting platforms while maintaining a unified HR record. The integration facilitates the transfer of candidate and employee data, ensuring that worker records, job positions, and onboarding information are accurately reflected in Dynamics 365. This scenario supports compliance, reporting, and payroll processing by synchronizing data between the ATS and Dynamics 365.

#### Manage recruiting requests (Recruit talent using an integration with a third-party applicant tracking system) (55.10.050.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the Recruiting requests page, perform the work that backs "Recruit talent using an integration with a third-party applicant tracking system".

Test cases:

- `55.10.050.500.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Design an interview loop with HR & Onboarding for Cowork (55.10.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Recruiting
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Recruiters and hiring managers use Copilot Cowork with the HR & Onboarding for Cowork plugin to define the competencies for a role and level, assign an interview panel, and build the interview plan. The plan gives each interviewer a focus area, and the hiring team reviews it before interviews are scheduled.

## Hire for open positions (55.10.060.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Human Resources; Copilot Cowork
- APQC: 7.2.4 Manage new hire/re-hire
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-onboard-hire-employees

Hiring for open positions in Dynamics 365 finance and operations apps supports the transition from candidate selection to employee onboarding. The system enables HR to create worker records, assign positions, and initiate onboarding workflows. Integration with payroll and compliance modules ensures new hires are properly set up for compensation and regulatory requirements.

### Convert applicants to employees in Dynamics 365 Human Resources (55.10.060.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

This scenario involves transitioning individuals who have applied for open positions into active employees within Dynamics 365 Human Resources. The process typically includes verifying applicant credentials, completing compliance checks (such as background and drug screening), collecting onboarding documentation, and updating the applicant’s status to employee. The system assigns an employee ID, links the individual to a job and position, and provisions them for downstream systems such as payroll and time tracking. This process ensures that all necessary data is captured for HR, payroll, and organizational reporting.

#### Manage recruiting requests (Convert applicants to employees in Dynamics 365 Human Resources) (55.10.060.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

On the Recruiting requests page, perform the work that backs "Convert applicants to employees in Dynamics 365 Human Resources".

Test cases:

- `55.10.060.100.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Convert candidates to employees in Dynamics 365 Human Resources (55.10.060.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

This scenario refers to the process of converting candidates—those who have been selected for a position—into employees within Dynamics 365 Human Resources. It includes finalizing job offers, collecting necessary documentation, and updating the candidate’s status to employee. The system ensures that all relevant data (job, position, start date, compliance checks) is captured and the employee is provisioned for payroll and other downstream systems.

#### Manage recruiting requests (Convert candidates to employees in Dynamics 365 Human Resources) (55.10.060.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

On the Recruiting requests page, perform the work that backs "Convert candidates to employees in Dynamics 365 Human Resources".

Test cases:

- `55.10.060.200.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Hire contractors manually in Dynamics 365 Human Resources (55.10.060.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

This scenario involves manually entering contractor information into Dynamics 365 Human Resources. Contractors may be engaged for temporary or specialized work and require basic HR records for workflow approvals, expense reimbursement, and payroll processing. The system captures essential contractor data, assigns roles, and provisions access as needed for financial and operational processes.

#### Manage recruiting requests (Hire contractors manually in Dynamics 365 Human Resources) (55.10.060.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

On the Recruiting requests page, perform the work that backs "Hire contractors manually in Dynamics 365 Human Resources".

Test cases:

- `55.10.060.300.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Import employees from another system in Dynamics 365 Human Resources (55.10.060.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario covers the import of employee records from external HR or payroll systems into Dynamics 365 Human Resources. It ensures that all necessary worker data (personal details, job, position, status) is accurately transferred and mapped for use in HR, payroll, and financial processes. The system supports data validation, mapping, and integration to maintain data integrity across platforms.

#### Manage worker records (Import employees from another system in Dynamics 365 Human Resources) (55.10.060.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Import employees from another system in Dynamics 365 Human Resources".

Test cases:

- `55.10.060.400.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.060.400.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.060.400.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.060.400.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually create employees in Dynamics 365 Human Resources (55.10.060.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario allows for the manual creation of employee records within Dynamics 365 Human Resources. It is typically used for exceptions or special cases where automated integration is not feasible. The process involves entering essential worker data, assigning job and position, and provisioning the employee for payroll and workflow approvals.

#### Manage worker records (Manually create employees in Dynamics 365 Human Resources) (55.10.060.500.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Manually create employees in Dynamics 365 Human Resources".

Test cases:

- `55.10.060.500.010.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.060.500.010.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.060.500.010.300` Update a Workers (Active, All legal entities) record
- `55.10.060.500.010.400` Delete a Workers (Active, All legal entities) record

#### Manage employees´ LATAM tax and legal attributes (55.10.060.500.100)

- Work item type: System process
- Status: 40 - Published
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: $mi=HcmWorkerListPage_Employees
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing employee tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

Test cases:

- `55.10.060.500.100.100` Add an employee´s LATAM tax and legal attributes — Managing employee tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `55.10.060.500.100.200` Edit an employee´s LATAM tax and legal attributes — Managing employee tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

### Hire part-time workers in Dynamics 365 Human Resources (55.10.060.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

This scenario involves onboarding part-time workers into Dynamics 365 Human Resources. The system captures essential data (personal details, job, position, work schedule), provisions the worker for payroll and workflow approvals, and ensures compliance with organizational policies. Part-time workers are managed alongside full-time employees for payroll and reporting purposes.

#### Manage recruiting requests (Hire part-time workers in Dynamics 365 Human Resources) (55.10.060.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Organization chart

On the Recruiting requests page, perform the work that backs "Hire part-time workers in Dynamics 365 Human Resources".

Test cases:

- `55.10.060.600.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Assemble an offer package with HR & Onboarding for Cowork (55.10.060.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Recruiters use Copilot Cowork with the HR & Onboarding for Cowork plugin to build an offer package from the approved requisition and compensation guidance. Cowork drafts the offer details and supporting documents, which go through review and approval before the offer is extended to the candidate.

## Onboard new employees (55.10.070.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 7.3.1.3 Execute onboarding program
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-onboard-new-hires

Onboarding new employees in Dynamics 365 finance and operations apps involves creating worker records, assigning roles and positions, and initiating compliance and provisioning workflows. The system can automate notifications, checklist completion, and integration with IT and payroll systems to ensure a smooth onboarding experience.

### Use onboarding checklists in Dynamics 365 Human Resources to onboard employees (55.10.070.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

Onboarding checklists in Dynamics 365 Human Resources provide a structured, repeatable framework for guiding new employees through the onboarding process. These checklists typically include tasks such as completing compliance documentation, setting up IT access, assigning equipment, and scheduling orientation activities. The system enables HR teams and managers to track progress, send automated reminders, and ensure all required steps are completed before the employee’s start date. Integration with core HR data ensures that onboarding tasks are tailored to the employee’s role, location, and department, supporting a consistent and compliant onboarding experience across the organization.

#### Set up onboarding checklists (Use onboarding checklists in Dynamics 365 Human Resources to onboard employees) (55.10.070.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

On the Checklist page, perform the work that backs "Use onboarding checklists in Dynamics 365 Human Resources to onboard employees".

Test cases:

- `55.10.070.100.100.100` Create a Checklist record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.100.100.200` View a Checklist record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.100.100.300` Update a Checklist record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.100.100.400` Delete a Checklist record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Human resources > Task management > Calendar (55.10.070.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Human resources > Task management > Calendar
- Menu item: &mi=Display:BusinessProcessCalendarList
- Functional area: Functional areas > Human resources > Human resources > Task management

Read-only inspection of Human resources > Task management > Calendar through &mi=Display:BusinessProcessCalendarList. Task-management calendar/group/template definition supporting onboarding; not the unrelated SCM scheduling calendar. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.10.070.100.110.100` Read Human resources > Task management > Calendar — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open `BusinessProcessCalendarList` from **Human resources > Task management > Calendar**. - 2. Resolve the parent grid uniquely by its **Calendar**, **Name**, **Start date** and **End date** columns, keeping it distinct from the Calendar days grid. Select the exact **Calendar** row matching `@calendar`; require one exact identity rather than an approximate Name. Do not fabricate a grid ID when the runtime exposes only the observed columns. - 3. Read **Name**, **Start date** and **End date** in the parent grid and compare them with the approved expectations. - 4. Open the **Calendar days** tab. - 5. Resolve the child grid under **Calendar days** by its **Date**, **Day of week** and **Working day** columns while retaining the selected parent. For each `@expectedDays` entry, require exactly one row for its **Date**, read **Day of week** and **Working day**, and compare the boolean including false. A same date in another calendar is not a match; duplicate dates or an ambiguous grid are reported rather than arbitrarily selected. - 6. Record missing dates, coverage differences or flag differences without selecting New, Add days, Delete or Revert. A nonworking date is excluded from a checklist's due-date calculation; a working date is included.

#### Maintain Human resources > Task management > Group assignment (55.10.070.100.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Human resources > Task management > Group assignment
- Menu item: &mi=Display:BusinessProcessGroupAssignment
- Functional area: Functional areas > Human resources > Human resources > Task management

Source-grounded definition maintenance through &mi=Display:BusinessProcessGroupAssignment. Child cases separately specify exact supported operations, inputs and control boundaries. Read remains read-only; separately authored Create/Update cases do not certify runtime persistence or business effects.

Test cases:

- `55.10.070.100.120.100` Read Human resources > Task management > Group assignment — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open `BusinessProcessGroupAssignment` and select the parent whose **Name** exactly equals `@groupName`. - 2. Read **Description** and compare it with `@description`. - 3. Open **Members**, resolve its grid uniquely by **Position**, **Title** and **Worker**, and keep it scoped to the selected `@groupName` header. Compare the complete displayed **Position** identity set with `@positionIds`, including missing and unexpected members; do not assume the first page is the full set. Read **Title** and **Worker** only as related displayed context, not independent membership keys. - 4. Report missing or unexpected positions. A group task can be completed by one responsible person; it is not evidence that every member completed the task.
- `55.10.070.100.120.110` Create Group assignment — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-group-assignment version: "2.0-profile-compiled" description: "Use when configuring, maintaining, or verifying Group assignment in Supply Chain Management." metadata: kind: "deliverable-skill" schemaVersion: "2.0-profile-compiled" microsoftId: "d6689987c56351v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Supply Chain Management"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c56351v0", "Human resources > Task management > Group assignment"] ---  # Human resources > Task management > Group assignment  ## Description  Group assignments define reusable groups of people and positions for business process templates. A group has a name and description and can include members by position, title, or worker, allowing a template to address an agreed audience without maintaining the same participant list independently in every process design.  Before configuration, determine whether membership should be based on stable positions and titles or on named workers, and agree a clear naming convention for the groups. Confirm the organizational records that will supply the members and assign an owner who will maintain membership as workers move or positions change. Avoid overlapping group names and unnecessary person-specific assignments where a position-based rule better reflects enduring responsibility.  Group assignments are intended to be selected in business process templates that allocate work or participation to a group. Validate a group by using it in a representative template and confirming that the expected members are resolved from the configured positions, titles, and workers. Review membership after reorganizations, position changes, transfers, or departures because stale assignments can direct process work to the wrong audience or omit required participants.  ## Execution contract  Menu path: `Human resources > Task management > Group assignment` Menu item: `&mi=Display:BusinessProcessGroupAssignment`  | Input | Type | Use | |---|---|---| | `@groupName` | nonempty string | Approved unique assignment-group name. | | `@description` | string | Approved group purpose. | | `@positionIds` | explicit array of unique position identifiers | Required membership intent; no selection by first lookup row or sample position. |  ## Prerequisites and safety  Use only the explicitly authorized environment, legal entity and operation scope at runtime. Source authoring does not authorize business changes. Preserve existing execution and publication gates. Resolve each reference uniquely before use; do not choose the first lookup row or invent a policy value. Required customer values must be supplied with their declared types. Preserve explicit zero, false and permitted null rather than converting them to missing or empty strings. Inspect validation messages and report an uncertain effect without replaying the action.  Do not treat Title or Worker display columns as proven independently editable membership modes. Adding members must remain within the separately authorized configuration scope.  ## Named procedures  ### Create Group assignment  Operation key: `profile:d6689987c56351v0:create`  Compatibility selector: `create-group-assignment`  Inputs: `@groupName` and `@description`; `@positionIds` describes the separately governed membership intent.  Expected result: The new group header is saved with the exact approved name and description. Saving the header alone does not establish member assignment.  - 1. Open `BusinessProcessGroupAssignment` from **Human resources > Task management > Group assignment**. - 2. Resolve the header grid uniquely by its **Name** and **Description** columns, not the Members grid's **Position**, **Title** and **Worker** columns. Check **Name** for the exact proposed `@groupName`. If it already exists, compare rather than duplicate or update it; require an unambiguous exact match. - 3. Select **New** (`SystemDefinedNewButton`). - 4. In the new header row, enter `@groupName` in **Name** and `@description` in **Description**. Bind each field within that header row; do not assign either input to the Members grid or assume that a Title/Worker display value is a member-selection field. - 5. Select **Save** (`SystemDefinedSaveButton`) and inspect any validation message. - 6. Reopen the same page, locate the exact **Name** and compare both header values. Do not infer member persistence from this header comparison.  ### View Group assignment  Verification ID: `vg:c8f2db06e53ccfcd6fb57ee4c602859a7384a475d9ba351c232ec03992f3760a`  Inputs: Exact `@groupName` and approved `@positionIds`.  Expected result: Visible Position members are compared separately from header creation; neither task assignment nor task completion is executed.  - 1. Open `BusinessProcessGroupAssignment` and select the parent whose **Name** exactly equals `@groupName`. - 2. Read **Description** and compare it with `@description`. - 3. Open **Members**, resolve its grid uniquely by **Position**, **Title** and **Worker**, and keep it scoped to the selected `@groupName` header. Compare the complete displayed **Position** identity set with `@positionIds`, including missing and unexpected members; do not assume the first page is the full set. Read **Title** and **Worker** only as related displayed context, not independent membership keys. - 4. Report missing or unexpected positions. A group task can be completed by one responsible person; it is not evidence that every member completed the task.  ## Runtime guidance  - Route: UI-only unless a separately reviewed typed entity contract is added.

#### Inspect Organization administration > Setup > Business process > My business process templates (55.10.070.100.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Business process > My business process templates
- Menu item: &mi=Display:BusinessProcessGenericMyTemplates
- Functional area: Functional areas > Human resources > Human resources > Task management

Read-only inspection of Organization administration > Setup > Business process > My business process templates through &mi=Display:BusinessProcessGenericMyTemplates. Task-management calendar/group/template definition supporting onboarding; not the unrelated SCM scheduling calendar. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.10.070.100.130.100` Read Organization administration > Setup > Business process > My business process templates — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:BusinessProcessGenericMyTemplates` in the explicit authorized context; do not substitute a sibling shared-form menu. - 2. Open BusinessProcessGenericMyTemplates/My business process templates, preserving user-scoped accepted context rather than borrowing global/HR template maintenance. - 3. Identify caller's template in ProcessTemplateHeaderGrid/BusinessProcessTemplateHeader_Name_Grid and compare _Description_Grid. Owner BusinessProcessTemplateHeader_ProcessOwner and Calendar _Calendar are explicitly readonly lookup-capable ReferenceGroups with Link-only children. - 4. Read DetailsTabPage/TemplateTaskGrid Task_Name,Description,DueDateOffsetDays,AssignedWorker,ContactPerson,IsOptional,MenuItem with exact BusinessProcessTemplateTask_ prefix. Due-date offset is from TARGET date (+/-days), not start date. Task link column has no filterable flag. - 5. Return selected template's owner/calendar/task observations only; no worker query or task/process execution, child marks, menu-link invocation or membership writes. - 6. Compare only explicitly requested values on the same uniquely identified context; report wrong menu, ambiguous/nonvisible key or unresolved parent/reference scope precisely. Leave configuration unchanged and do not invoke the retained action intent.

### Manually onboard employees in Dynamics 365 Human Resources (55.10.070.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

Manual onboarding in Dynamics 365 Human Resources allows HR staff to directly enter new employee data, assign positions, and activate worker records. This process supports organizations that require flexibility in onboarding workflows, enabling HR to handle exceptions, update records, and ensure compliance with company policies. Manual onboarding typically involves entering personal details, job assignments, and employment status, and may include triggering approval workflows for access provisioning and payroll setup.

#### Set up onboarding checklists (Manually onboard employees in Dynamics 365 Human Resources) (55.10.070.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

On the Checklist page, perform the work that backs "Manually onboard employees in Dynamics 365 Human Resources".

Test cases:

- `55.10.070.200.100.100` Create a Checklist record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.200.100.200` View a Checklist record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.200.100.300` Update a Checklist record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.200.100.400` Delete a Checklist record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a basic screening-type definition in Dynamics 365 Human Resources (55.10.070.200.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Setup > Screening types
- Menu item: HcmScreeningType
- Functional area: Functional areas > Human resources > Human resources > Task management

Maintain the named reference definition and explicitly requested non-key settings, separate from worker records, onboarding execution, personal assignments or employment transactions. A requested supported basic screening definition is observable under its immutable key with the exact requested description/frequency; conditional recurrence gaps remain explicit.

Test cases:

- `55.10.070.200.200.100` Read basic screening-type definition — A requested supported basic screening definition is observable under its immutable key with the exact requested description/frequency; conditional recurrence gaps remain explicit. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.10.070.200.200.200` Create basic screening-type definition — A requested supported basic screening definition is observable under its immutable key with the exact requested description/frequency; conditional recurrence gaps remain explicit. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.
- `55.10.070.200.200.300` Update basic screening-type definition — A requested supported basic screening definition is observable under its immutable key with the exact requested description/frequency; conditional recurrence gaps remain explicit. Use only the requested supported core definition operation; optional child/localization/recurrence branches require their own evidence.

### Use Microsoft Planner to onboard new employees (55.10.070.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

Microsoft Planner can be integrated with Dynamics 365 Human Resources to coordinate onboarding tasks across teams. HR and managers can create onboarding plans, assign tasks, set deadlines, and monitor progress in a collaborative environment. Planner’s integration with Dynamics 365 enables visibility into onboarding status, supports cross-functional coordination, and ensures that all necessary steps are completed for each new hire.

#### Set up onboarding checklists (Use Microsoft Planner to onboard new employees) (55.10.070.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

On the Checklist page, perform the work that backs "Use Microsoft Planner to onboard new employees".

Test cases:

- `55.10.070.300.100.100` Create a Checklist record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.300.100.200` View a Checklist record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.300.100.300` Update a Checklist record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.070.300.100.400` Delete a Checklist record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Plan a new hire's onboarding with HR & Onboarding for Cowork (55.10.070.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Task management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Hiring managers use Copilot Cowork with the HR & Onboarding for Cowork plugin to build an onboarding plan with a pre-start checklist, a first-week schedule, and 90-day milestones, including plans for new leaders. Cowork can schedule introductory meetings after the manager approves them.

## Onboard new contractors (55.10.080.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.3.1.3 Execute onboarding program
- Functional area: Business process catalog > Hire to retire

Onboarding new contractors in Dynamics 365 finance and operations apps involves creating contractor records, assigning roles, and managing compliance requirements. The system supports integration with payroll and financial modules, enabling organizations to track contractor status, payments, and project assignments.

### Use onboarding checklists in Dynamics 365 Human Resources to onboard contractors (55.10.080.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

#### Set up onboarding checklists (Use onboarding checklists in Dynamics 365 Human Resources to onboard contractors) (55.10.080.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

On the Checklist page, perform the work that backs "Use onboarding checklists in Dynamics 365 Human Resources to onboard contractors".

Test cases:

- `55.10.080.100.100.100` Create a Checklist record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.100.100.200` View a Checklist record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.100.100.300` Update a Checklist record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.100.100.400` Delete a Checklist record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually onboard contractors in Dynamics 365 Human Resources (55.10.080.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

#### Set up onboarding checklists (Manually onboard contractors in Dynamics 365 Human Resources) (55.10.080.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

On the Checklist page, perform the work that backs "Manually onboard contractors in Dynamics 365 Human Resources".

Test cases:

- `55.10.080.200.100.100` Create a Checklist record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.200.100.200` View a Checklist record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.200.100.300` Update a Checklist record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.200.100.400` Delete a Checklist record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Microsoft Planner to onboard new contractors (55.10.080.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

#### Set up onboarding checklists (Use Microsoft Planner to onboard new contractors) (55.10.080.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Menu path: Human resources > Setup > Checklists > Onboarding checklists
- Menu item: HcmOnboardProcessTemplateListPage
- Functional area: Functional areas > Human resources > Human resources > Task management

On the Checklist page, perform the work that backs "Use Microsoft Planner to onboard new contractors".

Test cases:

- `55.10.080.300.100.100` Create a Checklist record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.300.100.200` View a Checklist record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.300.100.300` Update a Checklist record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.10.080.300.100.400` Delete a Checklist record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
