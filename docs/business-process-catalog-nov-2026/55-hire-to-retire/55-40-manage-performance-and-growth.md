# Manage performance and growth (55.40.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot; Microsoft Copilot Studio
- APQC: 7.3 Manage employee onboarding, training, and development
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-performance-growth

Managing employee performance and growth is integral to the success of any organization, serving as a cornerstone for fostering a motivated and skilled workforce. In today's dynamic business landscape, Dynamics 365 plays a pivotal role in streamlining this process.

Specifically, Dynamics 365 Human Resources and Customer Voice synergize to provide a comprehensive solution. Dynamics 365 Human Resources facilitates the definition of performance and review processes, competency requirements, career paths, and learning plans. Meanwhile, Customer Voice helps in gathering valuable feedback, contributing to a holistic view of employee performance. This integration empowers organizations to align their workforce strategies with real-time insights, ensuring a more effective approach to employee development.

When you use Dynamics 365 Human Resources together with Dynamics 365 Project Operations, Supply Chain Management, or Field Service, you can manage the skills required to perform work including project work, production work, or field work. When you use Dynamics 365 Human Resources together with Dynamics 365 Commerce, you can manage the shifts and training for the frontline workforce in a brick and mortar or call center stores. Adding in Dynamics 365 Guides provides augmented reality to help train and upskill employees while using Dynamics 365 Remote Assist can be used to assist field workers in their work to monitor or upskill. While Dynamics 365 Customer Service includes features and ability to integrate with telephony system to monitor calls and monitor the customer service that is being delivered to customers.

Now, delving into the intricacies of managing employee performance and growth, a series of interconnected business processes come into play. These processes encompass defining performance and review procedures including the goal setting process and documenting employee performance. Skill management is broken up into several business process areas including establishing required competencies for roles, maintaining a repository of skills and competencies, analyzing gaps between skills required for the jobs to be done and the skills of the workforce.

The employee growth process including learning, and succession planning containing process areas such managing course offerings, creating learning plans, assigning courses, recording employee progress of assigned learning, and analyzing/reporting on employee learning. These processes also include outlining employee career paths and formulating succession plans. This comprehensive list of processes is supported within Dynamics 365 and help organizations not only automating but also optimizing the entire employee management lifecycle, promoting efficiency and strategic decision-making for organizations aiming to cultivate a high-performance culture.

The features and functionality for managing employee performance and growth aren't mandatory to run Dynamics 365 Human Resources; any of the features can be added at any time. Some downstream features such as skills competencies may be required for downstream scheduling processes, for example, in Dynamics 365 Field Service, Project Operations, and Supply Chain Management. In these cases, the skill definition and management processes should be planned earlier in the project to define the flow of data for the downstream processes.


## Promote employees (55.40.005.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.3.2.3 Manage employee performance
- Functional area: Business process catalog > Hire to retire

### Manually promote employees in Dynamics 365 Human Resources (55.40.005.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario enables HR professionals or managers to manually initiate and process employee promotions within Dynamics 365 Human Resources. The process typically involves identifying eligible employees, updating their job titles, compensation, and reporting structures, and ensuring all relevant records reflect the new status. The system supports audit trails, approval workflows, and integration with compensation and benefits modules, ensuring that promotions are accurately reflected in both organizational charts and payroll systems. Manual promotions are often used for ad hoc or exception-based career advancements, where automated rules do not apply.

#### Manage worker records (Manually promote employees in Dynamics 365 Human Resources) (55.40.005.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Manually promote employees in Dynamics 365 Human Resources".

Test cases:

- `55.40.005.100.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.005.100.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.005.100.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.005.100.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Automatically promote employees using compensation processes in Dynamics 365 Human Resources (55.40.005.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Compensation processes
- Menu item: HRMCompProcess
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-define-process

This scenario leverages automated compensation rules and eligibility criteria within Dynamics 365 Human Resources to process employee promotions. The system can be configured to trigger promotions based on predefined milestones, performance ratings, or compensation bands. Automated workflows ensure that eligible employees are identified, approvals are routed, and all relevant records—such as job, position, and pay—are updated seamlessly. This reduces manual effort, ensures consistency, and supports compliance with internal policies.

#### Set up compensation processes (Automatically promote employees using compensation processes in Dynamics 365 Human Resources) (55.40.005.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Compensation processes
- Menu item: HRMCompProcess
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-define-process

On the Compensation processes page, perform the work that backs "Automatically promote employees using compensation processes in Dynamics 365 Human Resources".

Test cases:

- `55.40.005.200.100.200` View a Compensation processes record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Request an employee promotion through manager self-service in Dynamics 365 Human Resources (55.40.005.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

This scenario allows managers to initiate promotion requests for their direct reports through a self-service portal in Dynamics 365 Human Resources. The process typically includes submitting a promotion request, attaching supporting documentation, and routing the request through configurable approval workflows. Upon approval, the system updates the employee’s job, position, and compensation details, ensuring alignment with organizational policies and audit requirements.

#### Manage HR cases (Request an employee promotion through manager self-service in Dynamics 365 Human Resources) (55.40.005.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Request an employee promotion through manager self-service in Dynamics 365 Human Resources".

Test cases:

- `55.40.005.300.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Define employee career paths (55.40.030.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 7.3.3.2 Develop employee career plans and career paths
- Functional area: Business process catalog > Hire to retire

Defining employee career paths in Dynamics 365 finance and operations apps allows organizations to map progression opportunities, link positions to competencies, and support succession planning. The system can track career development plans, training requirements, and readiness for advancement.

### Manually created career paths using Microsoft Word (55.40.030.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Succession planning

This scenario enables HR professionals or managers to manually initiate and process employee promotions within Dynamics 365 Human Resources. The process typically involves identifying eligible employees, updating their job titles, compensation, and reporting structures, and ensuring all relevant records reflect the new status. The system supports audit trails, approval workflows, and integration with compensation and benefits modules, ensuring that promotions are accurately reflected in both organizational charts and payroll systems. Manual promotions are often used for ad hoc or exception-based career advancements, where automated rules do not apply.

### Use Copilot to create career paths (55.40.030.300)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://support.microsoft.com/word/copilot/draft-and-add-content-with-copilot-in-word

This scenario leverages automated compensation rules and eligibility criteria within Dynamics 365 Human Resources to process employee promotions. The system can be configured to trigger promotions based on predefined milestones, performance ratings, or compensation bands. Automated workflows ensure that eligible employees are identified, approvals are routed, and all relevant records—such as job, position, and pay—are updated seamlessly. This reduces manual effort, ensures consistency, and supports compliance with internal policies.

### Create detailed job skills and levels in Dynamics 365 Human Resources to manage career paths (55.40.030.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario allows managers to initiate promotion requests for their direct reports through a self-service portal in Dynamics 365 Human Resources. The process typically includes submitting a promotion request, attaching supporting documentation, and routing the request through configurable approval workflows. Upon approval, the system updates the employee’s job, position, and compensation details, ensuring alignment with organizational policies and audit requirements.

#### Manage jobs (Create detailed job skills and levels in Dynamics 365 Human Resources to manage career paths) (55.40.030.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the Job page, perform the work that backs "Create detailed job skills and levels in Dynamics 365 Human Resources to manage career paths".

Test cases:

- `55.40.030.400.100.100` Create a Job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.030.400.100.200` View a Job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.030.400.100.300` Update a Job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.030.400.100.400` Delete a Job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Track skills and competencies (55.40.055.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Microsoft 365 Copilot
- APQC: 7.3.4.2 Define employee competencies and skills
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-performance-growth

Dynamics 365 Human Resources enables organizations to track and manage skills and competencies by maintaining a centralized repository of employee capabilities, certifications, and education. It supports skill-gap analysis, competency mapping, and career development planning, allowing HR teams to compare job requirements with workforce skills, identify gaps, and assign targeted learning plans. Integrated analytics and course management tools help monitor progress and align employee development with organizational goals

### Integrate skills and competency information from an external LMS with Dynamics 365 Human Resources (55.40.055.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

This scenario enables organizations to synchronize skills and competency data from an external Learning Management System (LMS) into Dynamics 365 Human Resources. The integration ensures that employee profiles in Dynamics 365 are enriched with up-to-date training, certifications, and skill assessments, supporting workforce planning, compliance, and talent management. The process typically involves automated data flows, mapping LMS attributes to Dynamics 365 HR entities, and periodic updates to maintain data accuracy.

#### Set up skills (Integrate skills and competency information from an external LMS with Dynamics 365 Human Resources) (55.40.055.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Integrate skills and competency information from an external LMS with Dynamics 365 Human Resources".

Test cases:

- `55.40.055.100.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually create and manage online courses in Dynamics 365 Human Resources (55.40.055.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario allows HR administrators to manually create, assign, and manage online training courses within Dynamics 365 Human Resources. Employees can enroll in courses, track completion, and update their skill profiles. The system supports course catalogs, scheduling, and reporting on training progress and compliance.

#### Manage courses (Manually create and manage online courses in Dynamics 365 Human Resources) (55.40.055.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Manually create and manage online courses in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.200.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.200.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.200.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.200.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually create instructor-led training courses in Dynamics 365 Human Resources (55.40.055.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario enables organizations to set up and manage instructor-led training sessions within Dynamics 365 Human Resources. HR can schedule sessions, assign instructors, enroll participants, and track attendance and outcomes, supporting compliance and professional development.

#### Manage courses (Manually create instructor-led training courses in Dynamics 365 Human Resources) (55.40.055.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Manually create instructor-led training courses in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.300.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.300.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.300.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.300.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect HRMCourseLocation configuration (55.40.055.300.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: HRMCourseLocation
- Functional area: Functional areas > Human resources > Human resources > Training

Instructor-led course locations, vendors and location contacts. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `55.40.055.300.110.100` Inspect course-location identity and vendor reference — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use hrmCourseLocationId and explicit company context; picture records link by location.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["HRMCourseRoom", "HRMCourseInstructor", "HRMCourseHotel", "RemoveImage"]
- `55.40.055.300.110.110` Inspect course-location contact and picture configuration — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use hrmCourseLocationId and explicit company context; picture records link by location.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["HRMCourseRoom", "HRMCourseInstructor", "HRMCourseHotel", "RemoveImage"]

### Define and rate skills manually in Dynamics 365 Human Resources (55.40.055.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

This scenario allows HR teams to manually define skill sets and rate employee competencies within Dynamics 365 Human Resources. Skills can be linked to job roles, and ratings can be updated based on assessments, supporting talent management and succession planning.

#### Set up skills (Define and rate skills manually in Dynamics 365 Human Resources) (55.40.055.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Define and rate skills manually in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.400.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define and rate skills on a performance review in Dynamics 365 Human Resources (55.40.055.410)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

This scenario supports the inclusion of skill ratings as part of employee performance reviews in Dynamics 365 Human Resources. Managers can assess and document employee competencies during review cycles, informing development plans and promotions.

#### Set up skills (Define and rate skills on a performance review in Dynamics 365 Human Resources) (55.40.055.410.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Define and rate skills on a performance review in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.410.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Maintain skills in Employee Self-Service in Dynamics 365 Human Resources (55.40.055.420)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

This scenario enables employees to update and maintain their skill profiles via Employee Self-Service in Dynamics 365 Human Resources. Employees can add new skills, update certifications, and track their development progress.

#### Set up skills (Maintain skills in Employee Self-Service in Dynamics 365 Human Resources) (55.40.055.420.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Maintain skills in Employee Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.420.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Maintain skills for your employees in Manager Self-Service in Dynamics 365 Human Resources (55.40.055.430)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

This scenario allows managers to update and maintain employee skill profiles via Manager Self-Service in Dynamics 365 Human Resources. Managers can add skills, update ratings, and support employee development.

#### Set up skills (Maintain skills for your employees in Manager Self-Service in Dynamics 365 Human Resources) (55.40.055.430.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Maintain skills for your employees in Manager Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.430.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define and rate skills in Dynamics 365 Project Operations (55.40.055.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario enables organizations to define and rate skills within Dynamics 365 Project Operations, supporting resource allocation, project staffing, and competency tracking for project teams.

### Define production resource capabilities in Dynamics 365 Supply Chain Management (55.40.055.510)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario allows organizations to define production resource capabilities (skills, certifications, equipment) within Dynamics 365 Supply Chain Management, supporting manufacturing planning and resource allocation.

### Manually maintain worker certifications in Dynamics 365 Human Resources (55.40.055.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Certificate types
- Menu item: HcmCertificateType
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario enables HR teams to manually record and update worker certifications in Dynamics 365 Human Resources, supporting compliance, safety, and professional development tracking.

#### Set up certificate types (Manually maintain worker certifications in Dynamics 365 Human Resources) (55.40.055.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Certificate types
- Menu item: HcmCertificateType
- Functional area: Functional areas > Human resources > Human resources > Training

On the Certificate types page, perform the work that backs "Manually maintain worker certifications in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.600.100.200` View a Certificate types record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Maintain certifications from Employee Self-Service in Dynamics 365 Human Resources (55.40.055.610)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Certificate types
- Menu item: HcmCertificateType
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario allows employees to update and maintain their certifications via Employee Self-Service in Dynamics 365 Human Resources, supporting compliance and career development.

#### Set up certificate types (Maintain certifications from Employee Self-Service in Dynamics 365 Human Resources) (55.40.055.610.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Certificate types
- Menu item: HcmCertificateType
- Functional area: Functional areas > Human resources > Human resources > Training

On the Certificate types page, perform the work that backs "Maintain certifications from Employee Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.610.100.200` View a Certificate types record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Integrate skills between Dynamics 365 Human Resources and Project Operations (55.40.055.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario supports the integration of skills and competency data between Dynamics 365 Human Resources and Project Operations, enabling seamless resource allocation and project staffing based on employee capabilities.

### Record test results manually in Dynamics 365 Human Resources (55.40.055.800)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario enables HR teams to manually record employee test results (e.g., assessments, certifications) in Dynamics 365 Human Resources, supporting compliance and development tracking.

### Maintain test results from Employee Self-Service in Dynamics 365 Human Resources (55.40.055.810)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario allows employees to update and maintain their test results via Employee Self-Service in Dynamics 365 Human Resources.

#### Manage worker records (Maintain test results from Employee Self-Service in Dynamics 365 Human Resources) (55.40.055.810.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Maintain test results from Employee Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.810.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.810.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.810.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.810.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Track education details manually in Dynamics 365 Human Resources (55.40.055.900)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Training

This scenario enables HR teams to manually record and update employee education details in Dynamics 365 Human Resources, supporting talent management and compliance.

### Maintain education details from Employee Self-Service in Dynamics 365 Human Resources (55.40.055.910)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario allows employees to update and maintain their education details via Employee Self-Service in Dynamics 365 Human Resources.

#### Manage worker records (Maintain education details from Employee Self-Service in Dynamics 365 Human Resources) (55.40.055.910.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Maintain education details from Employee Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.40.055.910.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.910.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.910.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.055.910.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Find people by skill and analyze skills using People Skills in Microsoft 365 Copilot (55.40.055.920)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/microsoft-365/copilot/people-skills-overview

Employees and leaders use People Skills in Microsoft 365 Copilot to find colleagues with specific skills and view skill profiles on the profile card. Leaders and analysts use the skills landscape report in Copilot Analytics to see top skills, their distribution, and gaps across groups when planning development.

## Set employee growth goals (55.40.070.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.3.2.1 Define employee performance objectives
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-performance-growth

In Dynamics 365 Human Resources, you can set up Employee Growth Goals on the Performance Goals page. Each goal includes a name, description, start and end dates, and optional categories for organization. You can add detailed topics, comments, measurable targets, and mark stretch goals. Attach supporting documents, link performance journals, and create reusable templates for future goals. Goals help track progress across periods and reviews, but they’re not mandatory for performance evaluations.

### Define general employee goals in Dynamics 365 Human Resources (55.40.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Goals
- Menu item: HcmGoal
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-create-goal

This scenario typically enables organizations to set, track, and manage general employee goals within Dynamics 365 Human Resources. Employees and managers can collaboratively define objectives aligned with organizational strategy, monitor progress, and update goal status throughout the performance cycle. The system supports goal templates, cascading goals, and integration with performance reviews, providing visibility and accountability for individual and team development. Goal achievement can be linked to compensation, recognition, and succession planning, fostering a culture of continuous improvement and engagement.

#### Manage goals (Define general employee goals in Dynamics 365 Human Resources) (55.40.070.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Goals
- Menu item: HcmGoal
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-create-goal

On the Goals page, perform the work that backs "Define general employee goals in Dynamics 365 Human Resources".

Test cases:

- `55.40.070.100.100.100` Create a Goals record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.070.100.100.200` View a Goals record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.070.100.100.300` Update a Goals record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.070.100.100.400` Delete a Goals record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define sales targets in Dynamics 365 Supply Chain Management (55.40.070.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Human resources > Performance

This scenario allows organizations to establish, monitor, and analyze sales targets within Dynamics 365 Supply Chain Management. Sales managers can set targets by product, region, or sales team, track actuals versus goals, and generate performance dashboards. The system supports integration with forecasting, inventory, and order management, enabling proactive adjustments to sales strategies and resource allocation. Automated alerts and analytics help drive accountability and optimize sales outcomes across the organization.

### Define sales targets in Dynamics 365 Sales (55.40.070.210)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Human resources > Human resources > Performance

### Define sales targets in Dynamics 365 Human Resources (55.40.070.220)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Performance

This scenario would typically involve setting individual or team sales targets within Dynamics 365 Human Resources, linking them to employee performance plans and compensation structures. Managers can assign targets, monitor progress, and incorporate results into performance reviews and incentive calculations. The system facilitates transparency and alignment between sales objectives and employee development, supporting data-driven decision-making and recognition programs.

### Use Viva Goals to manage goals (55.40.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Performance

This scenario leverages Microsoft Viva Goals to define, track, and align employee and organizational objectives. Viva Goals integrates with Dynamics 365 and other Microsoft platforms to provide a unified experience for goal management, progress tracking, and performance analytics. Employees and managers can collaborate on goal setting, monitor achievement, and link outcomes to business results, fostering transparency and engagement. Viva Goals supports OKRs (Objectives and Key Results), cascading goals, and real-time updates, enhancing strategic alignment and accountability.

## Perform a skill gap analysis (55.40.075.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.3.3 Manage employee career development
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-performance-growth

In Dynamics 365 Human Resources You can create a skill profile analysis to view a list of a person's competencies. You can create a skill gap analysis to compare a person’s skills and the skills required for a job. Skill-mapping searches return results for criteria you enter by looking through the following information: Skills, Education, Certificates, Positions and Project experience

### Perform a skill gap analysis in Dynamics 365 Human Resources (55.40.075.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

#### Set up skills (Perform a skill gap analysis in Dynamics 365 Human Resources) (55.40.075.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Perform a skill gap analysis in Dynamics 365 Human Resources".

Test cases:

- `55.40.075.100.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Human resources > Recruitment > Skill analysis > Department (55.40.075.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Human resources > Recruitment > Skill analysis > Department
- Menu item: &mi=Display:HcmSkillChartDepartment_Recruitment
- Functional area: Functional areas > Human resources > Human resources > Training

Read-only inspection of Human resources > Recruitment > Skill analysis > Department through &mi=Display:HcmSkillChartDepartment_Recruitment. Read skill-gap analysis parameters only, without invoking the analysis. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.40.075.100.110.100` Read Human resources > Recruitment > Skill analysis > Department — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open the catalog menu item `&mi=Display:HcmSkillChartDepartment_Recruitment`. Check that the resolved dialog is `HcmSkillChartDepartment` rather than treating the recruitment suffix as a separate setup table. - 2. Read the **Skill type** lookup and compare its displayed selection with `@skillType`; do not change another user's analysis scope. - 3. Read **As of date** and compare it with `@asOfDate`. - 4. Review the **Filter** entry point against `@filterIntent`. Record the current visible filter scope; do not infer uncaptured filter fields. - 5. Select **Cancel**. Do not select **OK** in this review procedure.

#### Inspect Human resources > Recruitment > Skill analysis > Person (55.40.075.100.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Human resources > Recruitment > Skill analysis > Person
- Menu item: &mi=Display:HcmSkillChartPerson_Recruitment
- Functional area: Functional areas > Human resources > Human resources > Training

Read-only inspection of Human resources > Recruitment > Skill analysis > Person through &mi=Display:HcmSkillChartPerson_Recruitment. Read skill-gap analysis parameters only, without invoking the analysis. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.40.075.100.120.100` Read Human resources > Recruitment > Skill analysis > Person — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open the catalog menu item `&mi=Display:HcmSkillChartPerson_Recruitment`. Check that the resolved dialog is `HcmSkillChartPerson` rather than treating the recruitment suffix as a separate setup table. - 2. Read the **Skill type** lookup and compare its displayed selection with `@skillType`; do not change another user's analysis scope. - 3. Read **As of date** and compare it with `@asOfDate`. - 4. Review the **Filter** entry point against `@filterIntent`. Record the current visible filter scope; do not infer uncaptured filter fields. - 5. Select **Cancel**. Do not select **OK** in this review procedure.

## Asses worker performance (55.40.080.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 7.3.3 Manage employee career development
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-performance-growth

In Dynamics 365 Human Resource, performance reviews (called discussions) provide a flexible way to assess employee performance through one-on-one meetings or detailed reviews. Reviews can include goals, comments, performance journal activities, and competency ratings. You can use templates for consistency, capture measurable results, and store snapshots for historical tracking. This process supports continuous feedback, development planning, and formal evaluations aligned with organizational standard

### Use performance reviews in Dynamics 365 Human Resources (55.40.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

Performance reviews in Dynamics 365 Human Resources allow organizations to systematically evaluate employee performance against predefined goals and competencies. The process typically includes scheduling review cycles, capturing feedback from managers and employees, documenting achievements and areas for improvement, and tracking progress over time. The system supports automated workflows for review initiation, reminders, approvals, and reporting, ensuring transparency and consistency across the organization. Integration with compensation and development modules enables alignment of performance outcomes with rewards and career growth opportunities.

#### Manage performance journals (Use performance reviews in Dynamics 365 Human Resources) (55.40.080.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

On the Performance journal page, perform the work that backs "Use performance reviews in Dynamics 365 Human Resources".

Test cases:

- `55.40.080.100.100.100` Create a Performance journal record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.100.100.200` View a Performance journal record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.100.100.300` Update a Performance journal record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.100.100.400` Delete a Performance journal record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Conduct a self-assessment in Dynamics 365 Human Resources (55.40.080.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-closed-ended-question; https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-open-ended-question

Self-assessment functionality in Dynamics 365 Human Resources empowers employees to reflect on their own performance, skills, and development needs. Employees can complete structured questionnaires, rate themselves against competencies, and submit feedback for manager review. The system supports configurable templates, automated reminders, and secure storage of assessment data, facilitating a collaborative approach to performance management and personal growth.

#### Design questionnaire questions (Conduct a self-assessment in Dynamics 365 Human Resources) (55.40.080.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-closed-ended-question; https://learn.microsoft.com/dynamics365/human-resources/hr-learning-create-open-ended-question

On the Questions page, perform the work that backs "Conduct a self-assessment in Dynamics 365 Human Resources".

Test cases:

- `55.40.080.200.100.100` Create a Questions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.200.100.200` View a Questions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.200.100.300` Update a Questions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.200.100.400` Delete a Questions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Conduct a self-assessment using Microsoft Forms (55.40.080.210)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Performance

Organizations may use Microsoft Forms to facilitate self-assessments, allowing employees to complete surveys or questionnaires outside of the core HR system. Results can be collected, analyzed, and optionally integrated with HR platforms for further review and action. In a Dynamics 365 context, integration with Microsoft Forms can enable data capture for reporting or workflow triggers.

#### Design questionnaire questions (Conduct a self-assessment using Microsoft Forms) (55.40.080.210.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Other
- Menu path: Organization administration > Questionnaires > Design > Questions
- Menu item: KMQuestion
- Functional area: Functional areas > Human resources > Human resources > Performance

On the Questions page, perform the work that backs "Conduct a self-assessment using Microsoft Forms".

Test cases:

- `55.40.080.210.100.100` Create a Questions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.210.100.200` View a Questions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.210.100.300` Update a Questions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.210.100.400` Delete a Questions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Conduct a self-assessment using Viva Glint (55.40.080.220)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Performance

Viva Glint provides advanced employee engagement and feedback tools, including self-assessment surveys and pulse checks. Integration with Dynamics 365 can enable organizations to correlate engagement data with HR records, performance outcomes, and organizational metrics.

### Define a probation period for new workers in Dynamics 365 Human Resources (55.40.080.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Defining probation periods in Dynamics 365 Human Resources allows organizations to set conditional employment terms for new hires. The system tracks probation start and end dates, monitors progress, and triggers reviews or status changes based on outcomes. Automated alerts and workflows ensure timely evaluation and documentation.

#### Manage worker records (Define a probation period for new workers in Dynamics 365 Human Resources) (55.40.080.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Define a probation period for new workers in Dynamics 365 Human Resources".

Test cases:

- `55.40.080.300.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.300.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.300.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.300.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Evaluate a worker at the end of a probation period in Dynamics 365 Human Resources (55.40.080.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

At the end of a probation period, Dynamics 365 Human Resources supports formal evaluation processes, including manager reviews, documentation of outcomes, and automated status updates. The system can trigger changes in employment status, compensation, or benefits based on evaluation results.

#### Manage worker records (Evaluate a worker at the end of a probation period in Dynamics 365 Human Resources) (55.40.080.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Evaluate a worker at the end of a probation period in Dynamics 365 Human Resources".

Test cases:

- `55.40.080.400.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.400.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.400.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.400.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Review an employee in Dynamics 365 Human Resources (55.40.080.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

Employee reviews in Dynamics 365 Human Resources provide a structured process for managers to assess performance, provide feedback, and set development goals. The system supports configurable review templates, automated workflows, and integration with compensation and development modules.

#### Manage performance journals (Review an employee in Dynamics 365 Human Resources) (55.40.080.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

On the Performance journal page, perform the work that backs "Review an employee in Dynamics 365 Human Resources".

Test cases:

- `55.40.080.500.100.100` Create a Performance journal record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.500.100.200` View a Performance journal record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.500.100.300` Update a Performance journal record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.500.100.400` Delete a Performance journal record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Put an employee on a performance plan in Dynamics 365 Human Resources (55.40.080.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

Performance plans in Dynamics 365 Human Resources allow organizations to formally address performance issues, set improvement goals, and monitor progress. The system supports documentation, automated reminders, and integration with review and disciplinary processes.

#### Manage performance journals (Put an employee on a performance plan in Dynamics 365 Human Resources) (55.40.080.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

On the Performance journal page, perform the work that backs "Put an employee on a performance plan in Dynamics 365 Human Resources".

Test cases:

- `55.40.080.600.100.100` Create a Performance journal record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.600.100.200` View a Performance journal record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.600.100.300` Update a Performance journal record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.080.600.100.400` Delete a Performance journal record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Draft evidence-based performance reviews with HR & Onboarding for Cowork (55.40.080.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Managers use Copilot Cowork with the HR & Onboarding for Cowork plugin to gather specific examples from work documents, messages, and goals and draft performance review text. The guidance replaces vague impressions with concrete examples, and managers edit and approve the review before submitting it.

## Define learning paths (55.40.090.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft Copilot Studio
- APQC: 7.3.3 Manage employee career development
- Functional area: Business process catalog > Hire to retire

In Dynamics 365 Human Resources, "learning paths" refer to either the course-based training programs (virtual or in-person) that HR professionals can create and manage. HR professionals can create, assign, and manage participants for these courses, which can include setting up registration deadlines and participant limits.

### Integrate with an LMS for course creation and learning paths with Dynamics 365 Human Resources (55.40.090.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

Integrating Dynamics 365 Human Resources with a Learning Management System (LMS) enables organizations to automate the creation, assignment, and tracking of courses and learning paths for employees. This integration allows HR teams to leverage external or third-party LMS platforms to deliver tailored training content, monitor employee progress, and ensure compliance with required certifications. The integration supports seamless data exchange, including course completions, certifications, and learning history, which can be used for performance management, succession planning, and workforce development. Typically, this scenario involves configuring APIs or connectors to synchronize employee data, course catalogs, and completion records between Dynamics 365 and the LMS, providing a unified view of learning activities within the HR system.

#### Manage courses (Integrate with an LMS for course creation and learning paths with Dynamics 365 Human Resources) (55.40.090.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Integrate with an LMS for course creation and learning paths with Dynamics 365 Human Resources".

Test cases:

- `55.40.090.100.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.090.100.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.090.100.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.090.100.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually create and assign courses in Dynamics 365 Human Resources (55.40.090.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

Manually creating and assigning courses in Dynamics 365 Human Resources allows HR administrators to define training programs, schedule sessions, and assign learning activities directly within the Dynamics 365 platform. This scenario supports organizations that prefer to manage their learning catalog internally, without external LMS integration. HR teams can track course attendance, completion, and employee progress, linking learning outcomes to performance reviews and career development plans. Manual course management in Dynamics 365 finance and operations apps is suitable for organizations with straightforward training needs or those in the early stages of digital learning transformation.

#### Manage courses (Manually create and assign courses in Dynamics 365 Human Resources) (55.40.090.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Manually create and assign courses in Dynamics 365 Human Resources".

Test cases:

- `55.40.090.200.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.090.200.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.090.200.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.090.200.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain classroom groups in Dynamics 365 Human Resources (55.40.090.200.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Courses > Setup > Classroom groups
- Menu item: &mi=Display:HRMCourseRoomGroup
- Functional area: Functional areas > Human resources > Human resources > Training

Learning administrators create and maintain classroom-group identifiers and descriptions in Dynamics 365 Human Resources when preparing optional reference setup for manual course planning. Use stable group identifiers and meaningful descriptions so administrators can recognize the intended room population, checking existing groups before adding another category. Confirm the legal entity and record identity before changing a description or removing a group, and retain groups that remain referenced by classrooms rather than deleting related rooms as a workaround. Questions to ask include how learning administrators recognize the intended room population and who resolves descriptions that no longer reflect that purpose; listen for indicators such as similar group names, unclear ownership of room categories, or descriptions that no longer match current facilities.

Test cases:

- `55.40.090.200.200.100` View a classroom group — - Read access to classroom groups in the requested legal entity. - An explicitly supplied classroom-group identifier and, only when comparison is requested, an expected description. - Begin at the Dynamics 365 home page in the supplied company. - Review only; no creation, edits, renaming or deletion.
- `55.40.090.200.200.200` Create a classroom group — - Explicit company, approved unused group identifier and optional description. - Permission to create this reference record; no existing-group replacement. - Begin at the Dynamics 365 home page. - Description must fit the declared 60-character type; validate identifier limits in target metadata rather than inventing a length.
- `55.40.090.200.200.300` Update a classroom-group description — - Explicit company, one existing group and an authorized replacement description. - Description change only; the stable group identifier is not renamed. - Begin at the Dynamics 365 home page. - Stop if target security/context does not permit editing; do not override permissions.
- `55.40.090.200.200.400` Delete an unreferenced classroom group — - Explicit company, exact existing group and approval to delete that record. - Group must not be required by classroom references; do not delete/reassign related rooms under this operation. - Begin at the Dynamics 365 home page. - Product dependency/security failures stop deletion; no cascade or generic confirmation label is assumed.
- `55.40.090.200.200.500` Reject a duplicate classroom-group creation request — - Explicit company and an identifier that already belongs to one exact existing group. - Read access to establish that identity. - Begin at the Dynamics 365 home page. - This tests the authored duplicate-request guard, not a deliberate duplicate write or a captured database error.

### Use Viva Learn to create learning paths (55.40.090.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Training

Using Viva Learn to create learning paths integrates Microsoft’s employee experience platform with Dynamics 365 Human Resources, enabling organizations to curate personalized learning journeys for employees. Viva Learn aggregates content from various sources, including LinkedIn Learning, Microsoft Learn, and third-party providers, and presents it within the flow of work. When connected to Dynamics 365 HR, learning paths can be aligned with organizational goals, compliance requirements, and individual development plans, with progress tracked and reported in the HR system.

### Recommend learning paths with a learning agent in Copilot Studio (55.40.090.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://adoption.microsoft.com/scenario-library/human-resources/
https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio

Learning and development teams build an agent in Copilot Studio that gathers and summarizes training content and recommends learning based on an employee's role, skills, and goals. Employees ask the agent for suggestions in Microsoft Teams or Microsoft 365 Copilot and receive a personalized learning path.

## Train employees (55.40.110.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.3.4 Develop and train employees
- Functional area: Business process catalog > Hire to retire

Training employees in Dynamics 365 finance and operations apps involves scheduling courses, tracking attendance, and managing certifications. The system can automate training workflows, generate compliance reports, and integrate with HR and payroll modules.

### Integrate to training courses and progress with an LMS and Dynamics 365 Human Resources (55.40.110.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

In a typical Dynamics 365 finance and operations apps implementation, integrating to training courses and tracking progress via a Learning Management System (LMS) and Dynamics 365 Human Resources enables organizations to centrally manage employee development. The LMS integration allows for assignment, completion tracking, and reporting on training activities, while Dynamics 365 Human Resources maintains employee records, training histories, and compliance requirements. This scenario supports automated workflows for course enrollment, reminders, and progress updates, ensuring that employee learning is aligned with organizational goals and regulatory standards. The integration facilitates seamless data exchange, enabling managers to monitor workforce skills and certifications directly within Dynamics 365, and supports strategic workforce planning by linking training outcomes to performance and growth metrics.

#### Manage courses (Integrate to training courses and progress with an LMS and Dynamics 365 Human Resources) (55.40.110.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Integrate to training courses and progress with an LMS and Dynamics 365 Human Resources".

Test cases:

- `55.40.110.100.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.110.100.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.110.100.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.110.100.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually track training course and progress with Dynamics 365 Human Resources (55.40.110.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

In a standard Dynamics 365 finance and operations apps deployment, organizations may opt to manually track employee training courses and progress within Dynamics 365 Human Resources. This involves recording course enrollments, completions, and certifications directly in the employee record. Manual tracking supports compliance and audit requirements, and enables managers to review individual and team development activities. The process typically includes workflow steps for course assignment, completion verification, and periodic reporting, with data stored in Dynamics 365 for easy access and analysis. Manual tracking is suitable for organizations without an integrated LMS, providing a straightforward way to manage training records and support performance management initiatives.

#### Manage courses (Manually track training course and progress with Dynamics 365 Human Resources) (55.40.110.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Training > Courses
- Menu item: HRMCourseListPage
- Functional area: Functional areas > Human resources > Human resources > Training

On the Courses page, perform the work that backs "Manually track training course and progress with Dynamics 365 Human Resources".

Test cases:

- `55.40.110.200.100.100` Create a Courses record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.110.200.100.200` View a Courses record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.110.200.100.300` Update a Courses record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.110.200.100.400` Delete a Courses record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Viva Learn for training employees (55.40.110.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Training

Viva Learn, part of Microsoft Viva, integrates with Dynamics 365 Human Resources to provide a modern, personalized learning experience for employees. It enables organizations to curate, assign, and track learning content from various sources, including LinkedIn Learning and internal resources. Viva Learn supports automated workflows for course recommendations, progress tracking, and reporting, and can link learning outcomes to employee profiles in Dynamics 365. This scenario enhances employee engagement and development by making learning accessible within the flow of work, and supports compliance and career growth initiatives through centralized management and analytics.

## Transfer workers (55.40.200.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Human Resources; Microsoft 365 Copilot
- APQC: 7.3.4 Develop and train employees
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-onboard-transfer-employees

Transferring workers in Dynamics 365 finance and operations apps involves updating worker records to reflect new positions, departments, or locations. The system supports workflow-driven approvals, automatic updates to payroll and benefits, and integration with organizational hierarchy.

### Transfer an employee to a new department in Dynamics 365 Human Resources (55.40.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Departments > Departments
- Menu item: OMDepartment
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/organizations-organizational-hierarchies; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/plan-organizational-hierarchy; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/create-operating-unit; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-add-department-hierarchy; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-departments; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-value-stream

Transferring an employee to a new department in Dynamics 365 finance and operations apps involves updating the worker's organizational assignment, ensuring their reporting structure, workflow approvals, and access rights reflect the new department. This process typically triggers updates to the employee's position, job, and department attributes, and may impact payroll, expense approvals, and security roles. The transfer is managed through HR workflows, ensuring compliance and auditability.

#### Set up departments (Transfer an employee to a new department in Dynamics 365 Human Resources) (55.40.200.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Departments > Departments
- Menu item: OMDepartment
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/organizations-organizational-hierarchies; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/plan-organizational-hierarchy; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/create-operating-unit; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-add-department-hierarchy; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-departments; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-value-stream

On the Operating unit page, perform the work that backs "Transfer an employee to a new department in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.100.100.100` Create a Operating unit record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.100.100.200` View a Operating unit record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.100.100.300` Update a Operating unit record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Transfer an employee to a new legal entity in Dynamics 365 Human Resources (55.40.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario involves moving an employee from one legal entity to another within Dynamics 365, updating their employment record, payroll assignment, and organizational structure. The process ensures compliance with legal, tax, and reporting requirements, and may trigger changes in benefits, compensation, and workflow approvals.

#### Manage worker records (Transfer an employee to a new legal entity in Dynamics 365 Human Resources) (55.40.200.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Transfer an employee to a new legal entity in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Transfer an employee to a new location in Dynamics 365 Human Resources (55.40.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Transferring an employee to a new location updates their work site, which may affect payroll, expense management, and workflow approvals. The process ensures accurate reporting and compliance with location-specific policies.

#### Manage worker records (Transfer an employee to a new location in Dynamics 365 Human Resources) (55.40.200.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Transfer an employee to a new location in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.300.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.300.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.300.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.300.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Transfer an employee to a new position in Dynamics 365 Human Resources (55.40.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario updates the employee's position within the organization, impacting their job role, compensation, and workflow approvals. Dynamics 365 finance and operations apps tracks position assignments for reporting and compliance.

#### Manage positions (Transfer an employee to a new position in Dynamics 365 Human Resources) (55.40.200.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "Transfer an employee to a new position in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.400.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.400.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.400.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.400.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage an employees personal address change in Dynamics 365 Human Resources (55.40.200.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Managing an employee's address change ensures that personal data is up-to-date for payroll, benefits, and compliance. Dynamics 365 finance and operations apps typically allows HR to update and track address changes.

#### Manage worker records (Manage an employees personal address change in Dynamics 365 Human Resources) (55.40.200.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Manage an employees personal address change in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.500.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.500.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.500.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.500.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage hybrid employees in Dynamics 365 Human Resources (55.40.200.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Hybrid employee management involves tracking workers who operate in multiple locations or roles. Dynamics 365 finance and operations apps supports flexible assignments and reporting for hybrid work arrangements.

#### Manage worker records (Manage hybrid employees in Dynamics 365 Human Resources) (55.40.200.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Manage hybrid employees in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.600.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.600.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.600.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.600.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Move an employee to a new office in Dynamics 365 Human Resources (55.40.200.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Moving an employee to a new office updates their work location, impacting workflow approvals, expense management, and compliance.

#### Manage worker records (Move an employee to a new office in Dynamics 365 Human Resources) (55.40.200.700.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Move an employee to a new office in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.700.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.700.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.700.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.700.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Initiate a request to transfer a worker from Manager self-service in Dynamics 365 Human Resources (55.40.200.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Manager self-service allows managers to initiate transfer requests for employees, triggering HR workflows and approvals in Dynamics 365 finance and operations apps.

#### Manage worker records (Initiate a request to transfer a worker from Manager self-service in Dynamics 365 Human Resources) (55.40.200.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Initiate a request to transfer a worker from Manager self-service in Dynamics 365 Human Resources".

Test cases:

- `55.40.200.800.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.800.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.800.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.200.800.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage internal job transitions with Microsoft 365 Copilot (55.40.200.900)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://adoption.microsoft.com/scenario-library/human-resources/

HR partners and managers use Microsoft 365 Copilot to prepare transition plans, handover documents, and announcements when employees change roles. Copilot drafts the content in Word and Outlook from existing role information and meeting notes, which managers review before sharing.

## Recognize employees (55.40.300.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft Copilot Studio
- APQC: 7.3.4 Develop and train employees
- Functional area: Business process catalog > Hire to retire

Recognizing employees in Dynamics 365 finance and operations apps enables organizations to record awards, achievements, and acknowledgments. The system can automate recognition workflows, link to compensation changes, and support reporting for engagement programs.

### Use the Kudos Power App to recognize employees (55.40.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Power Apps
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

The Kudos Power App enables organizations to foster a culture of recognition by allowing employees and managers to send digital kudos for achievements, milestones, or exemplary performance. Integrated with Dynamics 365 finance and operations apps, this app typically supports tracking recognition events, linking them to employee profiles, and surfacing recognition data for reporting and analytics. The solution can automate notifications, aggregate recognition metrics, and feed into performance management modules, supporting both peer-to-peer and manager-to-employee recognition.

#### Manage worker records (Use the Kudos Power App to recognize employees) (55.40.300.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Power Apps
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

On the Workers (Active, All legal entities) page, perform the work that backs "Use the Kudos Power App to recognize employees".

Test cases:

- `55.40.300.100.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.300.100.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.300.100.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.300.100.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manually track employee recognition in Dynamics 365 Human Resources (55.40.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Manual tracking of employee recognition in Dynamics 365 Human Resources allows HR teams to record recognition events, awards, or commendations directly within the employee record. This process typically involves entering details of the recognition, attaching supporting documentation, and optionally linking recognition to performance reviews or compensation adjustments. The system can generate reports on recognition trends and support compliance with internal recognition policies.

#### Manage worker records (Manually track employee recognition in Dynamics 365 Human Resources) (55.40.300.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Manually track employee recognition in Dynamics 365 Human Resources".

Test cases:

- `55.40.300.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.300.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.300.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.40.300.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use SharePoint to recognize employees (55.40.300.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

Using SharePoint for employee recognition involves leveraging SharePoint sites or lists to document and share recognition events, such as awards, kudos, or commendations. This can include workflows for submitting recognition, approvals, and publishing recognition stories or badges. Integration with Dynamics 365 finance and operations apps is possible for reporting or linking recognition data to HR records, but typically, SharePoint acts as a standalone platform for collaboration and communication.

### Run awards and recognition with a Copilot Studio agent (55.40.300.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://adoption.microsoft.com/scenario-library/human-resources/
https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio

HR teams build an agent in Copilot Studio that employees use to recognize peers and submit award nominations. The agent collects nominations and helps program administrators manage recognition programs, which encourages consistent recognition across the organization.
