# Offboard talent (55.80.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft Purview
- APQC: 7.6 Redeploy and retire employees
- Functional area: Business process catalog > Hire to retire


## Conduct succession planning (55.80.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.6.3 Manage retirement
- Functional area: Business process catalog > Hire to retire

Succession planning in Dynamics 365 Finance & Operations enables organizations to identify key roles, assess talent pipelines, and prepare for future leadership transitions. The system supports tracking of critical positions, readiness assessments, and development plans, integrating with HR records and organizational hierarchies to ensure business continuity.

### Use skill mapping to analyze current employees against benchmarks in Dynamics 365 Human Resources (55.80.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

Skill mapping in Dynamics 365 Human Resources enables organizations to systematically assess the skills and competencies of their workforce against predefined benchmarks. This process involves cataloging employee skills, certifications, and experiences, then comparing these attributes to organizational standards or role requirements. The system provides dashboards and reports that highlight skill gaps, strengths, and development opportunities, supporting strategic workforce planning, targeted training initiatives, and succession planning. Skill mapping can be integrated with performance management and learning modules, ensuring that talent development aligns with business objectives and future needs.

#### Set up skills (Use skill mapping to analyze current employees against benchmarks in Dynamics 365 Human Resources) (55.80.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Setup > Competencies > Skills
- Menu item: HcmSkill
- Functional area: Functional areas > Human resources > Human resources > Succession planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-enter-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-map-skills; https://learn.microsoft.com/dynamics365/human-resources/hr-develop-skills

On the Skills page, perform the work that backs "Use skill mapping to analyze current employees against benchmarks in Dynamics 365 Human Resources".

Test cases:

- `55.80.010.100.100.200` View a Skills record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Integrate with a third party succession planning tool with Dynamics 365 Human Resources (55.80.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Succession planning

Integration with third-party succession planning tools allows organizations to leverage specialized platforms for identifying and developing future leaders. Dynamics 365 Human Resources can exchange employee data, organizational hierarchies, and performance metrics with external succession planning solutions. This integration supports seamless data flow, enabling succession planners to access up-to-date workforce information, model potential scenarios, and track readiness for key roles. The integration typically involves secure APIs, scheduled data syncs, and mapping of relevant data fields to ensure consistency and accuracy across systems.

### Use Microsoft Teams to conduct Talent Talks (55.80.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Succession planning

Microsoft Teams can be leveraged to facilitate Talent Talks, collaborative discussions focused on employee development, succession planning, and workforce strategy. Within Dynamics 365 Human Resources, Teams integration enables HR professionals and managers to schedule, document, and follow up on Talent Talks, linking meeting outcomes to employee records and development plans. Notes, action items, and decisions from Talent Talks can be captured and tracked in Dynamics 365, supporting transparent and actionable talent management processes.

## Conduct exit interviews (55.80.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.6.3 Manage retirement
- Functional area: Business process catalog > Hire to retire

Exit interviews in Dynamics 365 finance and operations apps allow organizations to capture feedback from departing employees, analyze trends, and identify opportunities for improvement. The system can automate interview scheduling, collect responses, and generate reports for HR review.

### Use Microsoft Forms to conduct exit interviews (55.80.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Task management

This scenario involves leveraging Microsoft Forms to facilitate exit interviews for departing employees. Typically, HR creates a standardized exit interview form using Microsoft Forms, which is distributed to employees as part of the offboarding workflow. Responses are collected electronically, enabling HR to analyze feedback, identify trends, and address organizational improvement opportunities. Integration with Dynamics 365 finance and operations apps may include storing summarized results or linking feedback to worker records for compliance and reporting purposes. The process is designed to be user-friendly, secure, and auditable, supporting HR best practices for continuous improvement and regulatory compliance.

### Use Viva Glint to conduct exit interviews (55.80.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Task management

This scenario utilizes Viva Glint, Microsoft’s employee experience and feedback platform, to conduct exit interviews. HR teams configure exit interview surveys in Viva Glint, which are sent to departing employees. Survey results are aggregated and analyzed within Viva Glint, providing actionable insights into employee experience and reasons for departure. In a typical Dynamics 365 finance and operations apps implementation, integration points may include linking summarized feedback to worker records, generating compliance reports, or triggering workflow actions based on feedback outcomes. The process supports data-driven HR decision-making and aligns with modern employee experience strategies.

### Integrate with a third-party exit interview tool with Dynamics 365 Human Resources (55.80.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Task management

This scenario describes integrating a third-party exit interview tool with Dynamics 365 Human Resources. The integration typically involves automated data exchange between the exit interview platform and Dynamics 365, enabling HR to capture feedback, link responses to employee records, and generate compliance or trend reports. The integration supports seamless offboarding workflows, ensuring that all exit interview data is securely stored and accessible for audit, analytics, and organizational improvement purposes. Dynamics 365 configurations may include custom entities, workflow triggers, and reporting dashboards tailored to exit interview processes.

## Plan worker retirement (55.80.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.6.3 Manage retirement
- Functional area: Business process catalog > Hire to retire

Planning worker retirement in Dynamics 365 finance and operations apps involves tracking retirement eligibility, managing retirement dates, and coordinating benefits and offboarding activities. The system supports automated workflows for notifications, benefits adjustments, and compliance reporting.

### Use Microsoft 365 tools to plan worker retirement (55.80.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Succession planning

This scenario leverages Microsoft 365 productivity tools (such as Outlook, Teams, and SharePoint) to facilitate the planning and management of worker retirement. HR teams and managers use these tools to communicate retirement timelines, share documentation, collaborate on retirement planning tasks, and ensure all necessary steps are completed for a smooth transition. Integration with Dynamics 365 finance and operations apps enables tracking of retirement milestones, updating worker status, and ensuring compliance with company policies. The process typically involves scheduling retirement meetings, sharing retirement resources, and coordinating with payroll and benefits teams to finalize retirement packages and offboarding activities.

### Use Viva insights and Learning to help plan for worker retirement (55.80.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Succession planning

This scenario involves using Microsoft Viva Insights and Learning to support retirement planning by providing data-driven insights into workforce trends, readiness, and learning needs. HR can analyze retirement eligibility, forecast workforce gaps, and recommend learning paths for succession planning. Viva Learning can deliver targeted training to managers and employees to prepare for retirement transitions, while Viva Insights helps monitor engagement and readiness. Integration with Dynamics 365 finance and operations apps allows for updating worker records and tracking retirement-related activities.

### Integrate with a third-party retirement planning tool with Dynamics 365 Human Resources (55.80.030.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Succession planning

This scenario describes integrating a third-party retirement planning tool with Dynamics 365 Human Resources to automate retirement planning, manage retirement benefits, and streamline offboarding. The integration typically enables data exchange for retirement eligibility, benefit calculations, and retirement event tracking. Dynamics 365 finance and operations apps would update worker records, trigger payroll adjustments, and ensure compliance with retirement policies, while the third-party tool manages the detailed planning and communication.

## Terminate workers (55.80.040.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Human Resources; Microsoft Purview
- APQC: 7.6.3 Manage retirement
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-onboard-terminate-employment

Terminating workers in Dynamics 365 finance and operations apps involves updating worker status to inactive, removing system access, and processing final payroll and benefits. The system supports automated workflows for approvals, asset collection, and compliance reporting, ensuring a smooth and secure offboarding process.

### Eliminate a position in Dynamics 365 in Dynamics 365 Human Resources (55.80.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

Eliminating a position in Dynamics 365 Finance involves deactivating or removing a job position from the organizational structure. This process typically includes updating the position record to reflect its closure, ensuring that no active workers are assigned, and adjusting related hierarchies and reporting lines. The system maintains historical data for audit and compliance purposes, and any workflows or approvals tied to the position are rerouted or terminated as appropriate. This scenario supports organizational restructuring, cost optimization, and compliance with internal policies.

#### Manage positions (Eliminate a position in Dynamics 365 in Dynamics 365 Human Resources) (55.80.040.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "Eliminate a position in Dynamics 365 in Dynamics 365 Human Resources".

Test cases:

- `55.80.040.100.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.100.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.100.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.100.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Perform a mass involuntary (lay off) of workers in Dynamics 365 Human Resources (55.80.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

A mass involuntary layoff in Dynamics 365 Human Resources involves terminating multiple worker records due to organizational restructuring, economic conditions, or other business needs. The process includes updating worker status to inactive, generating termination documentation, and triggering offboarding workflows such as asset collection and access revocation. Payroll journals are updated to reflect final payments, and compliance reports are generated for regulatory purposes.

#### Manage worker records (Perform a mass involuntary (lay off) of workers in Dynamics 365 Human Resources) (55.80.040.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Perform a mass involuntary (lay off) of workers in Dynamics 365 Human Resources".

Test cases:

- `55.80.040.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Perform a voluntary termination of a worker in Dynamics 365 Human Resources (55.80.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Voluntary termination in Dynamics 365 Human Resources involves updating a worker’s record to reflect resignation or retirement. The process includes documenting the reason for termination, updating status to inactive, and processing final payroll entries. Offboarding workflows may include asset return and access revocation, with compliance documentation maintained for audit purposes.

#### Manage worker records (Perform a voluntary termination of a worker in Dynamics 365 Human Resources) (55.80.040.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Perform a voluntary termination of a worker in Dynamics 365 Human Resources".

Test cases:

- `55.80.040.300.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.300.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.300.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.300.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Human resources > Task management > Offboarding setup (55.80.040.300.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Human resources > Task management > Offboarding setup
- Menu item: &mi=Display:HcmOffboardTaskConfiguration
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Read-only inspection of Human resources > Task management > Offboarding setup through &mi=Display:HcmOffboardTaskConfiguration. Offboarding task configuration only; never execute a worker termination. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.80.040.300.110.100` Read Human resources > Task management > Offboarding setup — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Verify exact HcmOffboardTaskConfiguration and Offboarding setup context. LibraryTaskGroups/TaskGroupGrid exposes GroupName and GroupDesc; LibraryTasks/LibraryTaskGrid exposes task, description, groups, assignment type/to, due offset, contact, link and checklist count. - 3. Templates/TemplateGrid exposes ProcessTemplateHeaderName and ProcessTemplateHeaderDescription. Do not equate opening a definition with applying a checklist to a worker. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `55.80.040.300.110.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-offboarding-setup version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Offboarding setup." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56352v0" microsoftId: "d6689987c56352v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c56352v0", "Human resources > Task management > Offboarding setup"] ---  # Human resources > Task management > Offboarding setup  ## Description  Offboarding setup defines the settings that govern Human resources behavior for the selected organization. Implementation teams use offboarding setup when establishing the module so defaults, controls, integrations, and processing choices follow the approved operating model.  Before configuration, identify the business owners for the affected policies and confirm prerequisite master data, security roles, related setup, and external services where applicable. Review the available setting groups as one design because choices can interact across transactions, automation, reporting, and exception handling. Document organization-specific decisions and avoid enabling options whose operational ownership or downstream impact is not understood.  Validate offboarding setup with representative Human resources scenarios that exercise the settings being enabled, including expected exceptions and any scheduled or integrated processing. Confirm that users receive the intended defaults and controls and that related records, documents, or reports remain consistent. Regression-test affected scenarios whenever the settings change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Human resources > Task management > Offboarding setup` Menu item: `&mi=Display:HcmOffboardTaskConfiguration`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Human Resources`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@taskName` | required for task | BusinessProcessLibraryTask_Name via LibraryTasks/NewTask. | | `@description` | optional string | Separate task/checklist Description, never original business-copy replacement. | | `@taskPolicy` | explicit typed object | AssignmentType Worker0/Manager1/Position2/Group3/Employee self service4; Integer DueDateOffsetDays start-date basis and IsOptional Boolean only as requested. | | `@taskReferences` | explicit existing references | AssociatedGroups RequiresLookup, MenuItem, readonly AssignedWorker/ContactPerson; no raw display strings. | | `@checklistName` | required for checklist | BusinessProcessTemplateHeader_Name via Templates/NewTemplate; ProcessType Offboarding3. | | `@checklistReferences` | explicit existing references / optional | Owner/Calendar actual wrappers; BusinessProcessCalendar_SysTL/Grid/SysGen_CalendarId+Name observed only in offboarding, not work calendar. | | `@membershipExpected` | comparison / requested context | Separate TemplateGrid/TemplateTaskGrid, no implicit Apply to checklists. |  ## Specific source boundaries  Offboarding3 and actual task/checklist headers only. No NewGroup editor or Instructions content input was exposed; no worker exit, checklist application or child commit. Task DueDateOffsetDays uses START date.  ### Exact context-scoped Read  Operation key: `source:d6689987c56352v0:read`  Expected result: A requested task/checklist definition is identifiable by name and its actual Offboarding process type; task assignments, start-date offsets and optionality are compared without initiating an employee exit or claiming checklist completion.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Verify exact HcmOffboardTaskConfiguration and Offboarding setup context. LibraryTaskGroups/TaskGroupGrid exposes GroupName and GroupDesc; LibraryTasks/LibraryTaskGrid exposes task, description, groups, assignment type/to, due offset, contact, link and checklist count. - 3. Templates/TemplateGrid exposes ProcessTemplateHeaderName and ProcessTemplateHeaderDescription. Do not equate opening a definition with applying a checklist to a worker. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c56352v0:createcandidate`  Expected result: A requested task/checklist definition is identifiable by name and its actual Offboarding process type; task assignments, start-date offsets and optionality are compared without initiating an employee exit or claiming checklist completion.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. LibraryTasks then NewTask opens HcmOnboardLibraryTaskEditorDialog. BusinessProcessLibraryTask_Name is required, Description is separate; AssociatedGroups is a RequiresLookup=true field and MenuItem is lookup-capable. - 3. AssignmentType options are Worker0, Manager1, Position2, Group3, Employee self service4; choose only caller policy and reinspect the dependent assignee control. AssignedWorker and ContactPerson wrappers are readonly lookup references, not raw name setters. DueDateOffsetDays is an Integer labelled +/- days, and IsOptional is a checkbox. - 4. The task editor contains TemplateGrid for Apply to checklists. Applying selected checklists and pressing Ok are distinct represented business writes; For inspection, actual Cancel leaves task/person/checklist selections unapplied. - 5. Templates then NewTemplate opens HcmOnboardProcessTemplateListPage/Checklist with required BusinessProcessTemplateHeader_Name and required ProcessType=Offboarding3, optional Description, lookup Owner and Calendar, and a separate TemplateTaskGrid. - 6. Calendar lookup actually opens BusinessProcessCalendar_SysTL/Grid/SysGen_CalendarId and SysGen_Name. It is not the HcmWorkCalendarTable from HRN12 and not evidence that any business calendar was selected.

### Perform an involuntary termination of a worker in Dynamics 365 Human Resources (55.80.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Involuntary termination in Dynamics 365 Human Resources involves updating a worker’s record due to dismissal, misconduct, or other non-voluntary reasons. The process includes documenting the reason, updating status to inactive, and processing final payroll entries. Offboarding workflows such as asset collection and access revocation are triggered, and compliance documentation is maintained.

#### Manage worker records (Perform an involuntary termination of a worker in Dynamics 365 Human Resources) (55.80.040.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Perform an involuntary termination of a worker in Dynamics 365 Human Resources".

Test cases:

- `55.80.040.400.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.400.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.400.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.400.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Request a worker termination in Manager Self-Service in Dynamics 365 Human Resources (55.80.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Requesting a worker termination in Manager Self-Service allows managers to initiate termination requests for their direct reports. The process includes submitting a termination request, routing it for HR approval, and updating the worker’s status upon approval. Final payroll entries are processed, and offboarding workflows are triggered as needed.

#### Manage worker records (Request a worker termination in Manager Self-Service in Dynamics 365 Human Resources) (55.80.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Request a worker termination in Manager Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.80.040.500.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.500.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.500.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.040.500.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Detect data theft by departing employees with Microsoft Purview Insider Risk Management (55.80.040.600)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/purview/insider-risk-management-policy-templates
https://learn.microsoft.com/purview/insider-risk-management

Security and HR teams use the data theft by departing users policy template in Microsoft Purview Insider Risk Management, with resignation and termination dates from the HR connector, to score risky activity such as mass downloads, printing, or copying data to personal cloud storage around an employee's exit. Users are pseudonymized by default, and investigators escalate confirmed cases for action.

## Furlough workers (55.80.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.6.3 Manage retirement
- Functional area: Business process catalog > Hire to retire

Furloughing workers in Dynamics 365 finance and operations apps involves updating worker status to inactive or furloughed, adjusting payroll and benefits, and managing system access. The system supports workflows for notifications, asset collection, and compliance, ensuring accurate tracking and reporting.

### Furlough a worker in Dynamics 365 Human Resources (55.80.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Furloughing a worker in Dynamics 365 Finance typically involves temporarily changing the employment status of an active worker to "furloughed." This process allows organizations to retain the worker’s record, benefits eligibility, and organizational relationships while suspending payroll and work assignments. The system supports tracking furlough start and end dates, maintaining compliance with labor regulations, and ensuring accurate reporting for workforce planning. Furloughed workers remain in the system as inactive but are not terminated, enabling easy reactivation when business needs change.

#### Manage worker records (Furlough a worker in Dynamics 365 Human Resources) (55.80.050.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Furlough a worker in Dynamics 365 Human Resources".

Test cases:

- `55.80.050.100.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.100.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.100.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.100.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Update or extend a furloughed worker in Dynamics 365 Human Resources (55.80.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Updating or extending a furloughed worker in Dynamics 365 finance and operations apps involves modifying the furlough period, adjusting the expected return date, or changing the worker’s status as business needs evolve. The system allows HR teams to track extensions, maintain compliance, and ensure that payroll and benefits are accurately reflected. These updates are typically managed through integration with the HR/payroll system of record, ensuring that Dynamics 365 reflects the most current worker status for financial and operational reporting.

#### Manage worker records (Update or extend a furloughed worker in Dynamics 365 Human Resources) (55.80.050.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Update or extend a furloughed worker in Dynamics 365 Human Resources".

Test cases:

- `55.80.050.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Transition a furloughed worker to a terminated worker in Dynamics 365 Human Resources (55.80.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

Transitioning a furloughed worker to a terminated worker in Dynamics 365 finance and operations apps involves updating the worker’s employment status from "furloughed" to "terminated." This process ensures that the worker is removed from active payroll and workflow approvals, and that all financial and compliance records are updated accordingly. The system supports tracking termination reasons, dates, and ensures that downstream processes (such as asset recovery and workflow reassignment) are triggered as needed.

#### Manage worker records (Transition a furloughed worker to a terminated worker in Dynamics 365 Human Resources) (55.80.050.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Transition a furloughed worker to a terminated worker in Dynamics 365 Human Resources".

Test cases:

- `55.80.050.300.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.300.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.300.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.80.050.300.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
