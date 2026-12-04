# Manage compensation and benefits (55.70.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Copilot Cowork
- APQC: 7.5 Reward and retain employees
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-manage-employee-benefits-payroll

In today's competitive business landscape, attracting, retaining, and developing a top-performing workforce is essential for organizational success. Effective management of worker compensation, benefits, and payroll is a critical component of this strategy. It ensures that employees are compensated fairly and receive the benefits they deserve while also streamlining administrative processes and reducing costs. Dynamics 365 provides a comprehensive set of tools to streamline and enhance various aspects of worker compensation, benefits, and payroll management, from creating customized compensation plans including employee's performance rating and managing benefit enrollments to processing payroll accurately and efficiently.

Managing worker compensation, benefits, and payroll processes serves two crucial purposes in any organization. Firstly, they ensure the accurate and timely payment of employee wages, benefits, and compensation, maintaining employee satisfaction and reducing financial risks. Secondly, they help organizations comply with labor laws and regulations, minimize legal liabilities, and promote a transparent and compliant workplace culture. Dynamics 365 implementations streamline and enhance these processes, providing a centralized platform for managing employee compensation, benefits, and payroll data securely and efficiently.


## Define compensation policies (55.70.010.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Human Resources; Copilot Cowork
- APQC: 7.5.4 Administer payroll
- Functional area: Business process catalog > Hire to retire

### Allocate compensation budget across the organization in Dynamics 365 Human Resources (55.70.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

In Dynamics 365 Finance & Operations, allocating a compensation budget across the organization involves distributing available funds for employee compensation according to business units, departments, or other organizational structures. This process typically leverages budgeting modules to set limits, track allocations, and ensure alignment with strategic compensation plans. The system supports modeling scenarios, applying rules for budget distribution, and integrating with HR data to ensure budgets reflect workforce needs and organizational priorities. The process is designed to provide transparency, control, and auditability over compensation spending, supporting both annual planning and ad hoc adjustments.

#### Set up fixed compensation plans (Allocate compensation budget across the organization in Dynamics 365 Human Resources) (55.70.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Allocate compensation budget across the organization in Dynamics 365 Human Resources".

Test cases:

- `55.70.010.100.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Establish budgets for compensation in Dynamics 365 Human Resources (55.70.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

Establishing budgets for compensation in Dynamics 365 Finance & Operations involves setting up financial plans that define the total amount available for employee compensation over a given period. This process includes configuring budget structures, entering budget amounts, and linking budgets to organizational hierarchies. The system enables tracking against actuals, supports approval workflows, and provides reporting tools to monitor budget utilization. Integration with HR modules ensures that compensation budgets are aligned with workforce planning and organizational goals, facilitating proactive management and compliance with financial controls.

#### Set up fixed compensation plans (Establish budgets for compensation in Dynamics 365 Human Resources) (55.70.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Establish budgets for compensation in Dynamics 365 Human Resources".

Test cases:

- `55.70.010.200.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Maintain fixed compensation in Dynamics 365 Human Resources (55.70.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

Maintaining fixed compensation in Dynamics 365 Finance & Operations refers to managing employee salary and other non-variable pay components. The system allows HR administrators to define salary structures, assign fixed compensation plans to employees, and track changes over time. It supports approval workflows for salary adjustments, integrates with payroll processing, and provides audit trails for compliance. Fixed compensation data can be used for reporting, budgeting, and analytics, ensuring that salary management aligns with organizational policies and regulatory requirements.

#### Set up fixed compensation plans (Maintain fixed compensation in Dynamics 365 Human Resources) (55.70.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Maintain fixed compensation in Dynamics 365 Human Resources".

Test cases:

- `55.70.010.300.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Maintain variable compensation in Dynamics 365 Human Resources (55.70.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

Maintaining variable compensation in Dynamics 365 Finance & Operations involves managing pay components such as bonuses, incentives, and commissions that fluctuate based on performance or other criteria. The system enables HR teams to define variable compensation plans, set eligibility rules, calculate payouts, and process approvals. Integration with performance management modules allows for automated calculation and distribution of variable pay, while reporting tools provide visibility into compensation trends and compliance. The process ensures that variable compensation is managed consistently and transparently across the organization.

#### Set up fixed compensation plans (Maintain variable compensation in Dynamics 365 Human Resources) (55.70.010.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Maintain variable compensation in Dynamics 365 Human Resources".

Test cases:

- `55.70.010.400.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Build compensation bands with HR & Onboarding for Cowork (55.70.010.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Compensation analysts use Copilot Cowork with the HR & Onboarding for Cowork plugin to build percentile pay bands for a role from approved market data and internal pay data. Cowork presents the bands with supporting analysis, which the compensation team reviews before updating pay structures.

## Define benefit offerings (55.70.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.5.2 Manage and administer benefits
- Functional area: Business process catalog > Hire to retire

Dynamics 365 finance and operations apps supports the definition of benefit offerings, including health, retirement, and other employee benefits. The system enables HR to configure benefit plans, eligibility rules, and enrollment periods, integrating with payroll and compliance modules.

### Define benefits in Dynamics 365 Human Resources (55.70.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

Defining benefits in Dynamics 365 Human Resources (Dynamics 365 HR) involves configuring and managing the various employee benefit plans offered by an organization. This includes health insurance, retirement plans, life insurance, and other voluntary or mandatory benefits. The process typically encompasses creating benefit types, specifying plan details, setting up coverage options, and associating benefits with eligible jobs or positions. Dynamics 365 HR provides tools to automate enrollment, track participation, and manage changes to benefit offerings over time. The system supports compliance with regulatory requirements and enables reporting on benefit utilization and costs, ensuring organizations can efficiently administer and communicate their benefits programs to employees.

#### Manage benefits (Define benefits in Dynamics 365 Human Resources) (55.70.020.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Define benefits in Dynamics 365 Human Resources".

Test cases:

- `55.70.020.100.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure period in Dynamics 365 Human Resources (55.70.020.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Benefits management
- Products: Human Resources
- Menu path: Benefits management > Setup > Periods
- Menu item: BenefitPeriod
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Use the captured Periods setup surface to configure setup data for Define benefits in Dynamics 365 Human Resources.

Test cases:

- `55.70.020.100.310.100` Create period — Validate create period using the profiled setup surface.
- `55.70.020.100.310.200` Duplicate period — Validate duplicate period using the profiled setup surface.
- `55.70.020.100.310.300` Attached plans — Validate attached plans using the profiled setup surface.
- `55.70.020.100.310.400` Attach plans (Batch) — Validate attach plans (batch) using the profiled setup surface.
- `55.70.020.100.310.500` Delete period — Validate delete period using the profiled setup surface.

#### Maintain benefit bundles in Dynamics 365 Finance (55.70.020.100.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Benefits management
- Products: Finance
- Menu path: Benefits management > Setup > Bundles
- Menu item: BenefitBundled
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Use the cached Bundles surface to maintain benefit bundles in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.70.020.100.510.100` View benefit bundle — Perform the profile-supported objective "View benefit bundle" on the cached Bundles surface. Do not infer continuation beyond captured controls.
- `55.70.020.100.510.200` Attached plans for benefit bundle — Perform the profile-supported objective "Attached plans for benefit bundle" on the cached Bundles surface. Do not infer continuation beyond captured controls.

#### Maintain plans attached to a benefit bundle in Dynamics 365 Finance (55.70.020.100.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Benefits management
- Products: Finance
- Menu path: Benefits management > Setup > Bundles
- Menu item: BenefitBundled
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Use the cached Bundles surface to maintain plans attached to a benefit bundle in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.70.020.100.520.100` View benefit bundle — Perform the profile-supported objective "View benefit bundle" on the cached Bundles surface. Do not infer continuation beyond captured controls.
- `55.70.020.100.520.200` Attached plans for benefit bundle — Perform the profile-supported objective "Attached plans for benefit bundle" on the cached Bundles surface. Do not infer continuation beyond captured controls.

#### Maintain benefit coverage options in Dynamics 365 Finance (55.70.020.100.530)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Benefits management
- Products: Finance
- Menu path: Benefits management > Setup > Coverage options
- Menu item: BenefitCoverageOption
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Use the cached Coverage options surface to maintain benefit coverage options in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.70.020.100.530.100` View coverage option — Perform the profile-supported objective "View coverage option" on the cached Coverage options surface. Do not infer continuation beyond captured controls.

#### Configure personal contact eligibility for a coverage option in Dynamics 365 Finance (55.70.020.100.540)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Benefits management
- Products: Finance
- Menu path: Benefits management > Setup > Coverage options
- Menu item: BenefitCoverageOption
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Use the cached Coverage options surface to configure personal contact eligibility for a coverage option in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.70.020.100.540.100` View coverage option — Perform the profile-supported objective "View coverage option" on the cached Coverage options surface. Do not infer continuation beyond captured controls.

#### Configure coverage-option self service in Dynamics 365 Finance (55.70.020.100.550)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Benefits management
- Products: Finance
- Menu path: Benefits management > Setup > Coverage options
- Menu item: BenefitCoverageOption
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Use the cached Coverage options surface to configure coverage-option self service in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.70.020.100.550.100` View coverage option — Perform the profile-supported objective "View coverage option" on the cached Coverage options surface. Do not infer continuation beyond captured controls.

#### Create and configure an ACA coverage group in Dynamics 365 Human Resources (55.70.020.100.600)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Benefits > Setup > Affordable Care coverage group
- Menu item: HcmACACoverageGroup
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Maintain the caller/compliance-approved US benefit coverage-group definition and effective version. Assignments, legal determinations and regulatory reporting remain separate.

Test cases:

- `55.70.020.100.600.100` View ACA coverage-group version — Read only the exact approved group/version and requested compliance setup fields in the authorized US context.
- `55.70.020.100.600.200` Create basic ACA coverage-group version — Create the explicitly approved group/version header and classifications only. Amount-dependent enablement and worker assignment have separate source dispositions.

#### Create and configure a contribution calculation rate table in Dynamics 365 Human Resources (55.70.020.100.610)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Human resources > Benefits > Setup > Contribution calculation rates
- Menu item: PayrollBenefitCalculationRateSetup
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Maintain the retirement-benefit rate-table header and explicit tier mode. Rate-line amounts, contribution methods, thresholds and payroll application remain separately qualified.

Test cases:

- `55.70.020.100.610.100` View contribution rate-table definition — Read the exact requested table/header and only actual configured Rates output for that parent.
- `55.70.020.100.610.200` Create basic contribution rate-table header — Create only the approved name/copy and explicit tier mode. Child line/rate policy is not silently included.

#### Create and configure a disposable-income definition in Dynamics 365 Human Resources (55.70.020.100.620)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Payroll > Setup > Benefits > Disposable income definition
- Menu item: PayrollDisposableIncome
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Maintain the caller/jurisdiction-approved benefit/payroll deduction definition header. Earnings and benefit reduction memberships are distinct configuration tasks; garnishment calculation remains separate.

Test cases:

- `55.70.020.100.620.100` View disposable-income definition — Read the exact requested reusable definition header, not a worker's computed disposable income.
- `55.70.020.100.620.200` Create basic disposable-income definition — Create only the explicitly approved definition identity/copy. Jurisdictional decisions and membership changes are separate.

#### Maintain earnings reductions for disposable income in Dynamics 365 Human Resources (55.70.020.100.630)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Payroll > Setup > Benefits > Disposable income definition
- Menu item: PayrollDisposableIncome
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Maintain the distinct captured earnings reductions membership surface under its exact reusable parent. Supported Read does not add/remove membership or calculate worker income.

Test cases:

- `55.70.020.100.630.100` View disposable-income earnings reductions — Read only actual configured earnings reductions under the exact selected disposable-income definition.

#### Maintain benefit reductions for disposable income in Dynamics 365 Human Resources (55.70.020.100.640)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Payroll > Setup > Benefits > Disposable income definition
- Menu item: PayrollDisposableIncome
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Maintain the distinct captured benefit reductions membership surface under its exact reusable parent. Supported Read does not add/remove membership or calculate worker income.

Test cases:

- `55.70.020.100.640.100` View disposable-income benefit reductions — Read only actual configured benefit reductions under the exact selected disposable-income definition.

### Define benefits eligibility rules/criteria in Dynamics 365 Human Resources (55.70.020.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

Defining benefits eligibility rules in Dynamics 365 Human Resources involves establishing criteria that determine which employees qualify for specific benefit plans. Eligibility rules may be based on factors such as job type, employment status, tenure, location, or other organizational policies. Dynamics 365 HR allows administrators to create and manage these rules, automate eligibility assessments, and ensure that only qualified employees are offered appropriate benefits. The system supports complex eligibility logic, including waiting periods, coverage tiers, and dependent eligibility, and integrates with employee records to maintain up-to-date eligibility status. This functionality helps organizations comply with legal requirements and internal policies, streamlining benefit administration and reducing manual errors.

#### Manage benefits (Define benefits eligibility rules/criteria in Dynamics 365 Human Resources) (55.70.020.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Define benefits eligibility rules/criteria in Dynamics 365 Human Resources".

Test cases:

- `55.70.020.200.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Human resources > Benefits > Eligibility > Benefit eligibility policy rule types (55.70.020.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Human resources > Benefits > Eligibility > Benefit eligibility policy rule types
- Menu item: &mi=Display:HcmBenefitEligibilityPolicyRuleType
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Read-only inspection of Human resources > Benefits > Eligibility > Benefit eligibility policy rule types through &mi=Display:HcmBenefitEligibilityPolicyRuleType. Benefit eligibility rule and employment-type definitions. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.70.020.200.110.100` Read Human resources > Benefits > Eligibility > Benefit eligibility policy rule types — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Open exact HcmBenefitEligibilityPolicyRuleType, assert caption Benefit eligibility policy rule types and actual SysPolicySourceDocumentRuleType. Filter Grid using SysPolicyTypeSourceDocumentQuery_Name and compare SysPolicySourceDocumentRuleType_Description, QueryName and SourceDocument. - 3. Keep benefit-route context even though the form class is reusable; do not alias procurement/audit/other policy menus to this Skill merely because they share a form. - 4. Return actual matching values and scope or explicit missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, Apply, activation or generation.
- `55.70.020.200.110.110` Prepare: Named New and scoped entry qualification — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-benefit-eligibility-policy-rule-types version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Benefit eligibility policy rule types." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56241v0" microsoftId: "d6689987c56241v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c56241v0", "Human resources > Benefits > Eligibility > Benefit eligibility policy rule types"] ---  # Human resources > Benefits > Eligibility > Benefit eligibility policy rule types  ## Description  Benefit eligibility policy rule types defines reusable Human resources values or rules that users select when completing related setup and business processes. Organizations configure benefit eligibility policy rule types when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate benefit eligibility policy rule types by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Human resources scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  The named context-scoped source below supplies detailed supported operations. Existing execution/readiness authority remains unchanged; optional or unresolved branches stay qualified separately.  ## Execution contract  Menu path: `Human resources > Benefits > Eligibility > Benefit eligibility policy rule types` Menu item: `&mi=Display:HcmBenefitEligibilityPolicyRuleType`  ## Grounded source scope  Bind explicit caller-approved `@company`, the named operation, complete target identity and only its requested inputs. Preserve omission, intentional blank, false and zero distinctly. Accepted catalog Description and current richer/fallback business narrative are different retained values; neither is overwritten. Configuration/localization/feature gates below remain required context. This source does not assign a new owning BPC process, activate an API/runtime route, or claim a complete canonical chain.  Read uses the exact menu, actual form/context and freshly resolved unique row. Preserve legal-entity/effective-version/parent discriminators; report missing, ambiguous or different identities instead of selecting the first row or creating a replacement. For native grid selection give an explicit marking choice; filtering clears marks. Child/membership reads stay in the selected exact parent's scope.  HasLookup is not editability. Use only the actual named lookup, exact caller-approved existing identity AND its actual descriptive columns, fresh row resolution and real selection/parent application. Where actual CloseSelectButton exists use it; otherwise use only the currently visible selection or documented first-column/parent application. Closing cancels and applies nothing. Null requiredness/editability is unknown, not false/true. Readonly ReferenceGroup wrappers and their child Inputs are not raw reference setters.  A positive real New header is distinct from an empty navigation grid. Sparse/null entry remains a precise branch hold, not a successful field entry or universal Create prohibition. Optional children/selected-record Update/Delete/amount domains/policy activation do not erase basic definition source. Do not silently drop requested fields, change references, use another transport or default policy to bypass an unresolved requested branch.  Only a separately authorized, fully grounded named definition write may use its actual commit control. Calendar uses its actual Create command, not generic Save. Other supported basic headers use actual enabled SystemDefinedSaveButton, then SystemDefinedRefreshButton and an independent exact-identity reopen comparing every requested value and omitted-field before-image. Preserve/stop on warnings, errors and uncertain effects; never infer persistence from row count, close, an empty grid or a warning response. No write permission or execution follows from source authorship. Read/inspection never uses Save, Apply, external navigation, child commit, activation or generation.  ## Retained target gates  - Products MS BPC: `Human Resources` - Configuration keys MS BPC: `HRMAdministration`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit target | Caller-approved company; observed CCUS is not a default or a company-switch instruction. | | `@ruleType` | string | Required SysPolicyTypeSourceDocumentQuery_Name; nullable New entry remains qualified. | | `@description` | string / optional | Definition copy or Read comparison. | | `@queryName` | existing listed AOT reference | BENEFIT context HcmBenefitEligibilityExpressionSetup; QueryName lookup, not SQL or premium query. | | `@documentTypeExpected` | comparison only | Readonly SourceDocument, not an input setter. |  ## Specific definition boundaries  BENEFIT caption/menu/query identity must agree. SysPolicySourceDocumentRuleType reuse does not alias this to premium policy. SourceDocument readonly; QueryName listed AOT metadata only. Sparse entry and selected-record mutation remain qualified.  ### Exact context-scoped Read  Operation key: `source:d6689987c56241v0:read`  Expected result: Inspect or prepare benefit policy rule-type metadata, not an instantiated eligibility rule, policy activation, benefit enrollment or worker eligibility evaluation.  - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Open exact HcmBenefitEligibilityPolicyRuleType, assert caption Benefit eligibility policy rule types and actual SysPolicySourceDocumentRuleType. Filter Grid using SysPolicyTypeSourceDocumentQuery_Name and compare SysPolicySourceDocumentRuleType_Description, QueryName and SourceDocument. - 3. Keep benefit-route context even though the form class is reusable; do not alias procurement/audit/other policy menus to this Skill merely because they share a form. - 4. Return actual matching values and scope or explicit missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, Apply, activation or generation.  ### Named New and scoped entry qualification  Operation key: `source:d6689987c56241v0:createcandidate`  Expected result: Inspect or prepare benefit policy rule-type metadata, not an instantiated eligibility rule, policy activation, benefit enrollment or worker eligibility evaluation.  - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Actual New returned an empty Grid. Exact rule-name control SysPolicyTypeSourceDocumentQuery_Name is required but IsEditable=null; preserve named New source and a precise nullable-entry/editability qualification. - 3. QueryName has HasLookup=true. Its actual SysPolicySourceDocumentRuleType__QueryName_SysTCL Grid exposes displayQueryTitle and SysGen_QueryName; current row is Benefit eligibility/HcmBenefitEligibilityExpressionSetup. - 4. Resolve only an approved existing listed AOT query through that actual lookup in a future authorized row context; do not enter arbitrary SQL, invent another query or create AOT artifacts. Closing this lookup cancels; it does not select or apply a query. - 5. SourceDocument is readonly. Read/compare its actual derived document type; never raw-set it.

#### Inspect Human resources > Setup > Employment types (55.70.020.200.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Human resources > Setup > Employment types
- Menu item: &mi=Display:BenefitEmploymentTypes
- Functional area: Functional areas > Human resources > Human resources > Benefits management

Read-only inspection of Human resources > Setup > Employment types through &mi=Display:BenefitEmploymentTypes. Benefit eligibility rule and employment-type definitions. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.70.020.200.120.100` Read Human resources > Setup > Employment types — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Open exact BenefitEmploymentTypes and assert BenefitEmploymentType. Filter Grid by Grid_EmploymentTypeId and compare Grid_Description for the requested unique definition. - 3. Return actual matching values and scope or explicit missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, Apply, activation or generation.
- `55.70.020.200.120.110` Prepare: Named New and scoped entry qualification — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-employment-types version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Employment types in Human Resources." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56332v0" microsoftId: "d6689987c56332v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Human Resources"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c56332v0", "Human resources > Setup > Employment types"] ---  # Human resources > Setup > Employment types  ## Description  Employment types defines reusable Human resources values or rules that users select when completing related setup and business processes. Organizations configure employment types when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate employment types by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Human resources scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  The named context-scoped source below supplies detailed supported operations. Existing execution/readiness authority remains unchanged; optional or unresolved branches stay qualified separately.  ## Execution contract  Menu path: `Human resources > Setup > Employment types` Menu item: `&mi=Display:BenefitEmploymentTypes`  ## Grounded source scope  Bind explicit caller-approved `@company`, the named operation, complete target identity and only its requested inputs. Preserve omission, intentional blank, false and zero distinctly. Accepted catalog Description and current richer/fallback business narrative are different retained values; neither is overwritten. Configuration/localization/feature gates below remain required context. This source does not assign a new owning BPC process, activate an API/runtime route, or claim a complete canonical chain.  Read uses the exact menu, actual form/context and freshly resolved unique row. Preserve legal-entity/effective-version/parent discriminators; report missing, ambiguous or different identities instead of selecting the first row or creating a replacement. For native grid selection give an explicit marking choice; filtering clears marks. Child/membership reads stay in the selected exact parent's scope.  HasLookup is not editability. Use only the actual named lookup, exact caller-approved existing identity AND its actual descriptive columns, fresh row resolution and real selection/parent application. Where actual CloseSelectButton exists use it; otherwise use only the currently visible selection or documented first-column/parent application. Closing cancels and applies nothing. Null requiredness/editability is unknown, not false/true. Readonly ReferenceGroup wrappers and their child Inputs are not raw reference setters.  A positive real New header is distinct from an empty navigation grid. Sparse/null entry remains a precise branch hold, not a successful field entry or universal Create prohibition. Optional children/selected-record Update/Delete/amount domains/policy activation do not erase basic definition source. Do not silently drop requested fields, change references, use another transport or default policy to bypass an unresolved requested branch.  Only a separately authorized, fully grounded named definition write may use its actual commit control. Calendar uses its actual Create command, not generic Save. Other supported basic headers use actual enabled SystemDefinedSaveButton, then SystemDefinedRefreshButton and an independent exact-identity reopen comparing every requested value and omitted-field before-image. Preserve/stop on warnings, errors and uncertain effects; never infer persistence from row count, close, an empty grid or a warning response. No write permission or execution follows from source authorship. Read/inspection never uses Save, Apply, external navigation, child commit, activation or generation.  ## Retained target gates  - Products MS BPC: `Human Resources`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit target | Caller-approved company; observed CCUS is not a default or a company-switch instruction. | | `@employmentType` | string | Required Grid_EmploymentTypeId; sparse/null entry, no invented lookup. | | `@description` | string / optional | Definition copy or Grid_Description comparison. |  ## Specific definition boundaries  Required definition key/null editability and empty New grid/HasNextPage do not prove a record or a universal Create ban. No employee association or invented key lookup.  ### Exact context-scoped Read  Operation key: `source:d6689987c56332v0:read`  Expected result: Reusable benefit employment-type definition, not an employee employment record, eligibility decision or automatic benefits assignment.  - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Open exact BenefitEmploymentTypes and assert BenefitEmploymentType. Filter Grid by Grid_EmploymentTypeId and compare Grid_Description for the requested unique definition. - 3. Return actual matching values and scope or explicit missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, Apply, activation or generation.  ### Named New and scoped entry qualification  Operation key: `source:d6689987c56332v0:createcandidate`  Expected result: Reusable benefit employment-type definition, not an employee employment record, eligibility decision or automatic benefits assignment.  - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Positive New exists/invoked. Exact Grid_EmploymentTypeId is required, help The identification of the employment, IsEditable=null. - 3. New returned no row despite HasNextPage=true. Retain the named key/description and precise entry-context hold; do not interpret pagination as a saved record or invent an Employment-type lookup.

## Manage benefits enrollment (55.70.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.5.2 Manage and administer benefits
- Functional area: Business process catalog > Hire to retire

Dynamics 365 finance and operations apps enables organizations to manage benefits enrollment, allowing employees to select benefit plans, update coverage, and track enrollment status. The system supports automated workflows, eligibility checks, and integration with payroll for deductions.

### Manually assign benefits in Dynamics 365 Human Resources (55.70.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

This scenario typically allows HR administrators to manually assign benefit plans to employees within Dynamics 365 Human Resources. Administrators can select eligible employees, choose benefit plans, set coverage levels, and define effective dates. The process supports exceptions, corrections, and special cases where automated enrollment is not applicable. It ensures accurate tracking of employee benefits and compliance with company policies.

#### Manage benefits (Manually assign benefits in Dynamics 365 Human Resources) (55.70.040.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Manually assign benefits in Dynamics 365 Human Resources".

Test cases:

- `55.70.040.100.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Employee Self-Service to select benefit options for new hires in Dynamics 365 Human Resources (55.70.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

Employee Self-Service enables new hires to log into Dynamics 365 Human Resources and select their benefit options during onboarding. The system guides employees through available plans, coverage levels, and dependent enrollment, providing real-time eligibility and cost calculations. Selections are routed for approval and integrated with payroll for deductions.

#### Manage benefits (Use Employee Self-Service to select benefit options for new hires in Dynamics 365 Human Resources) (55.70.040.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Use Employee Self-Service to select benefit options for new hires in Dynamics 365 Human Resources".

Test cases:

- `55.70.040.200.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Open enrollment to select benefit option in Dynamics 365 Human Resources (55.70.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

Open enrollment in Dynamics 365 Human Resources allows employees to review and select benefit options during the annual enrollment period. The system manages eligibility, plan changes, dependent updates, and cost calculations, and routes selections for approval and payroll integration.

#### Manage benefits (Use Open enrollment to select benefit option in Dynamics 365 Human Resources) (55.70.040.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Use Open enrollment to select benefit option in Dynamics 365 Human Resources".

Test cases:

- `55.70.040.300.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Send benefit enrollment details to benefit providers from Dynamics 365 Human Resources (55.70.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

This scenario automates the transmission of benefit enrollment data from Dynamics 365 Human Resources to external benefit providers. The system generates files or API calls with employee selections, coverage levels, and dependent information, ensuring timely and accurate updates to provider systems.

#### Manage benefits (Send benefit enrollment details to benefit providers from Dynamics 365 Human Resources) (55.70.040.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Send benefit enrollment details to benefit providers from Dynamics 365 Human Resources".

Test cases:

- `55.70.040.400.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Send benefit enrollment details to payroll for deductions from Dynamics 365 Human Resources (55.70.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

Dynamics 365 Human Resources typically sends benefit enrollment and deduction details to payroll, ensuring accurate withholding and reporting. The integration supports automated updates, retroactive changes, and compliance with payroll policies.

#### Manage benefits (Send benefit enrollment details to payroll for deductions from Dynamics 365 Human Resources) (55.70.040.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Send benefit enrollment details to payroll for deductions from Dynamics 365 Human Resources".

Test cases:

- `55.70.040.500.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update benefits manually in Dynamics 365 Human Resources (55.70.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

This scenario allows HR staff to manually update employee benefit records in Dynamics 365 Human Resources, including changes to coverage, dependents, or plan options. The system tracks changes, ensures compliance, and updates payroll as needed.

#### Manage benefits (Update benefits manually in Dynamics 365 Human Resources) (55.70.040.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Update benefits manually in Dynamics 365 Human Resources".

Test cases:

- `55.70.040.600.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Validate and approve employee benefits in Dynamics 365 Human Resources (55.70.040.700)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

Dynamics 365 Human Resources supports validation and approval workflows for employee benefit selections, ensuring eligibility, compliance, and proper documentation before benefits are activated.

#### Manage benefits (Validate and approve employee benefits in Dynamics 365 Human Resources) (55.70.040.700.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "Validate and approve employee benefits in Dynamics 365 Human Resources".

Test cases:

- `55.70.040.700.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### View or print employee benefits statement in Dynamics 365 Human Resources (55.70.040.800)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

Employees and HR staff can view or print detailed benefits statements in Dynamics 365 Human Resources, summarizing coverage, costs, and dependent information for each employee.

#### Manage benefits (View or print employee benefits statement in Dynamics 365 Human Resources) (55.70.040.800.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Benefits
- Menu item: HcmBenefitList
- Functional area: Functional areas > Human resources > Human resources > Benefits management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-benefit-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-administrative-fees; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-enrollment-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-garnishment-tax-levy-set-up-tasks; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-payroll-data-updates; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-worker-position-payroll-tasks; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-create; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-define-eligibility-rules; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-deliver-employee-benefits-program; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-eligibility-process; https://learn.microsoft.com/dynamics365/human-resources/hr-benefits-expiration-dates

On the Benefits page, perform the work that backs "View or print employee benefits statement in Dynamics 365 Human Resources".

Test cases:

- `55.70.040.800.100.200` View a Benefits record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Reimburse workers for expenses (55.70.045.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Copilot Cowork
- Functional area: Business process catalog > Hire to retire

Initial review in progress.

Document link : 55.70.045 Reimburse Workers for expenses.docx [https://microsoft.sharepoint.com/:w:/t/BusinessApplicationsContentHub/ETL0oQROO_hBi2yPV5fKM7EB4xB87P9vlR7E92J5ZUbinA?e=uO1OLv]

### Pay employee expenses using accounts payable in Dynamics 365 Finance (55.70.045.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

#### Set up fixed compensation plans (Pay employee expenses using accounts payable in Dynamics 365 Finance) (55.70.045.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay employee expenses using accounts payable in Dynamics 365 Finance".

Test cases:

- `55.70.045.100.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pay employee expenses using payroll integration in Dynamics 365 Human Resources (55.70.045.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario allows organizations to process employee expense reimbursements directly through payroll, leveraging integration between Dynamics 365 Human Resources and payroll systems. Employees submit expenses, which are approved and included in payroll runs, ensuring timely and accurate reimbursement alongside regular wages. The system supports mapping expense types to payroll codes, maintains compliance with tax and labor regulations, and provides reporting for both HR and Finance teams.

#### Set up fixed compensation plans (Pay employee expenses using payroll integration in Dynamics 365 Human Resources) (55.70.045.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay employee expenses using payroll integration in Dynamics 365 Human Resources".

Test cases:

- `55.70.045.200.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pay employee credit cards on their behalf using Dynamics 365 Finance (55.70.045.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario supports organizations in managing corporate credit card programs for employees. Dynamics 365 Finance enables the import and reconciliation of credit card transactions, assignment of expenses to employees, and payment of credit card balances on behalf of employees. The system supports automated matching of receipts, policy enforcement, and integration with expense management workflows.

#### Set up fixed compensation plans (Pay employee credit cards on their behalf using Dynamics 365 Finance) (55.70.045.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay employee credit cards on their behalf using Dynamics 365 Finance".

Test cases:

- `55.70.045.300.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Process Employee Cash Advances in Dynamics 365 Finance (55.70.045.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

This scenario enables organizations to issue cash advances to employees for anticipated business expenses. Dynamics 365 Finance supports the request, approval, disbursement, and reconciliation of cash advances, ensuring compliance with company policy and accurate accounting. Employees submit expense reports to reconcile advances, and any unspent funds are returned or deducted from future payments.

#### Manage worker records (Process Employee Cash Advances in Dynamics 365 Finance) (55.70.045.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Process Employee Cash Advances in Dynamics 365 Finance".

Test cases:

- `55.70.045.400.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.70.045.400.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.70.045.400.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.70.045.400.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Itemize and reconcile expense receipts with Finance for Cowork (55.70.045.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Employees and expense administrators use Copilot Cowork with the Finance for Cowork plugin to read receipts, itemize and categorize each charge against expense policy, and reconcile totals. Cowork prepares the expense entry for review and approval.

### Process employee expenses using Expense Agent in Dynamics 365 Business Central (55.70.045.600)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/dynamics365/business-central/expense-management/expense-agent

Employees submit receipts through the Expense Agent web app or a shared mailbox, and the Expense Agent in Dynamics 365 Business Central extracts the details, categorizes and itemizes expenses, and groups them into monthly expense reports. Employees review the reports before submitting them for approval and posting.

## Pay employees (55.70.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- APQC: 9.5.2 Manage pay
- Functional area: Business process catalog > Hire to retire

Dynamics 365 finance and operations apps supports payroll processing by integrating with HR modules to calculate pay, generate payroll journals, and process payments. The system enables organizations to manage payroll schedules, deductions, and compliance reporting, integrating with financial modules for accounting and reconciliation.

### Pay employees using a third party integration to a payroll system with Dynamics 365 Human Resources APIs (55.70.050.010)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario involves leveraging Dynamics 365 Human Resources APIs to integrate with a third-party payroll system. Employee data, compensation details, and payroll-relevant transactions are managed in Dynamics 365 HR, but actual payroll processing (calculations, payments, tax filings) is handled by the external payroll provider. The integration ensures that worker records, pay rates, and payroll journals are synchronized between Dynamics 365 and the payroll system, supporting seamless payroll operations and compliance reporting. Typically, this setup is used when organizations want to maintain HR master data and workflows in Dynamics 365 but outsource payroll execution to a specialized provider.

#### Set up fixed compensation plans (Pay employees using a third party integration to a payroll system with Dynamics 365 Human Resources APIs) (55.70.050.010.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay employees using a third party integration to a payroll system with Dynamics 365 Human Resources APIs".

Test cases:

- `55.70.050.010.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pay contractors using accounts payable in Dynamics 365 Finance (55.70.050.040)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario covers the payment of contractors through the Accounts Payable (AP) module in Dynamics 365 Finance. Contractors are set up as vendors, and their invoices are processed and paid via standard AP workflows. This approach is common for organizations that engage contractors or temporary workers who are not on payroll but require payment for services rendered. The AP process includes invoice receipt, approval, payment processing (ACH, check, wire), and financial posting.

#### Set up fixed compensation plans (Pay contractors using accounts payable in Dynamics 365 Finance) (55.70.050.040.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay contractors using accounts payable in Dynamics 365 Finance".

Test cases:

- `55.70.050.040.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pay contractor using an integration with Dynamics 365 Human Resources (55.70.050.050)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario involves paying contractors through an integration between Dynamics 365 Human Resources and payroll or AP systems. Contractors may be managed as workers in Dynamics 365 HR for compliance, onboarding, or workflow purposes, but payment is executed via integrated payroll or AP modules. This setup supports organizations that require contractors to access internal systems or participate in workflows, necessitating a worker record in Dynamics 365 HR.

#### Set up fixed compensation plans (Pay contractor using an integration with Dynamics 365 Human Resources) (55.70.050.050.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay contractor using an integration with Dynamics 365 Human Resources".

Test cases:

- `55.70.050.050.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pay worker commissions using accounts payable in Dynamics 365 Finance (55.70.050.060)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

his scenario supports the payment of worker commissions through the AP module in Dynamics 365 Finance. Workers eligible for commissions are set up as vendors, and commission payments are processed via AP, separate from regular payroll. This approach is used when commission payments are not handled by the payroll system or require special processing, such as ACH or wire transfers.

#### Set up fixed compensation plans (Pay worker commissions using accounts payable in Dynamics 365 Finance) (55.70.050.060.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay worker commissions using accounts payable in Dynamics 365 Finance".

Test cases:

- `55.70.050.060.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pay worker commissions using payroll integration with Dynamics 365 Human Resources (55.70.050.070)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario involves processing worker commissions through payroll integration with Dynamics 365 Human Resources. Commission data is managed in Dynamics 365 HR and transmitted to the payroll system for calculation and payment. The integration ensures that commission payments are included in payroll runs and reflected in payroll journals imported into Dynamics 365 Finance for financial posting and reporting.

#### Set up fixed compensation plans (Pay worker commissions using payroll integration with Dynamics 365 Human Resources) (55.70.050.070.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Pay worker commissions using payroll integration with Dynamics 365 Human Resources".

Test cases:

- `55.70.050.070.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Record life events (55.70.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.7.4 Manage human resource information systems HRIS
- Functional area: Business process catalog > Hire to retire

Recording life events in Dynamics 365 finance and operations apps allows HR to track changes such as marriage, birth, or other qualifying events that impact benefits and compensation. The system supports automated workflows for updating records, adjusting benefits, and ensuring compliance.

### Manage life events that add eligibility in Dynamics 365 Human Resources (55.70.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

This scenario covers the process of recording and managing employee life events (such as marriage, birth/adoption, or other qualifying events) that result in new or expanded eligibility for benefits, compensation, or payroll adjustments. In a typical Dynamics 365 finance and operations apps implementation, the system would allow HR users to capture these events, trigger eligibility rules, update benefit enrollments, and adjust payroll deductions or compensation accordingly. The process ensures compliance with regulatory requirements and provides employees with timely access to new benefits or compensation options.

#### Manage benefit life events (Manage life events that add eligibility in Dynamics 365 Human Resources) (55.70.060.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

On the Active life events page, perform the work that backs "Manage life events that add eligibility in Dynamics 365 Human Resources".

Test cases:

- `55.70.060.100.100.200` View a Active life events record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manage life events that happen in the future in Dynamics 365 Human Resources (55.70.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

This scenario involves capturing and scheduling future-dated life events (such as planned marriage, upcoming dependent changes, or anticipated leaves) that will impact employee benefits, compensation, or payroll at a future date. Dynamics 365 finance and operations apps would typically allow HR to enter these events in advance, automatically apply changes when the event date arrives, and ensure all downstream processes (benefits, payroll, compliance) are updated accordingly.

#### Manage benefit life events (Manage life events that happen in the future in Dynamics 365 Human Resources) (55.70.060.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

On the Active life events page, perform the work that backs "Manage life events that happen in the future in Dynamics 365 Human Resources".

Test cases:

- `55.70.060.200.100.200` View a Active life events record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manage life events that remove eligibility in Dynamics 365 Human Resources (55.70.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

This scenario addresses the process of recording life events (such as divorce, dependent aging out, or other disqualifying events) that result in the loss of eligibility for certain benefits or compensation. In a standard Dynamics 365 finance and operations apps deployment, HR would document these events, trigger eligibility recalculations, update benefit enrollments, and adjust payroll deductions or compensation as needed to ensure compliance and accuracy.

#### Manage benefit life events (Manage life events that remove eligibility in Dynamics 365 Human Resources) (55.70.060.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

On the Active life events page, perform the work that backs "Manage life events that remove eligibility in Dynamics 365 Human Resources".

Test cases:

- `55.70.060.300.100.200` View a Active life events record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Process life events in Dynamics 365 Human Resources (55.70.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

This scenario encompasses the end-to-end processing of employee life events—whether adding or removing eligibility, or otherwise impacting benefits, compensation, or payroll. In a typical Dynamics 365 finance and operations apps implementation, this would involve capturing the event, applying business rules, updating records, and ensuring all downstream systems and processes are synchronized.

#### Manage benefit life events (Process life events in Dynamics 365 Human Resources) (55.70.060.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Benefits > Enrollment > Active life events
- Menu item: BenefitWorkspaceActiveLifeEvent
- Functional area: Functional areas > Human resources > Human resources > Benefits management

On the Active life events page, perform the work that backs "Process life events in Dynamics 365 Human Resources".

Test cases:

- `55.70.060.400.100.200` View a Active life events record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Manage compensation changes (55.70.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.5.2 Manage and administer benefits
- Functional area: Business process catalog > Hire to retire

Dynamics 365 finance and operations apps enables organizations to manage compensation changes, including salary adjustments, bonuses, and promotions. The system supports approval workflows, audit trails, and integration with payroll and financial modules to ensure accurate processing.

### Manually adjust compensation for one worker in Dynamics 365 Human Resources (55.70.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario enables HR or payroll administrators to manually update an individual worker’s compensation details directly within Dynamics 365 Human Resources. Typical use cases include salary adjustments, merit increases, or corrections due to errors. The process involves selecting the worker record, entering new compensation values, and applying changes, which are then reflected in payroll calculations and reporting.

#### Set up fixed compensation plans (Manually adjust compensation for one worker in Dynamics 365 Human Resources) (55.70.070.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Manually adjust compensation for one worker in Dynamics 365 Human Resources".

Test cases:

- `55.70.070.100.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform mass compensation increase in Dynamics 365 Human Resources (55.70.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario allows HR teams to apply bulk compensation changes (e.g., annual merit increases, cost-of-living adjustments) across groups of employees. Administrators select eligible workers, define adjustment parameters, and process the changes, which update compensation records and payroll calculations.

#### Set up fixed compensation plans (Perform mass compensation increase in Dynamics 365 Human Resources) (55.70.070.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Perform mass compensation increase in Dynamics 365 Human Resources".

Test cases:

- `55.70.070.200.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use pay for performance to manage compensation in Dynamics 365 Human Resources (55.70.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario supports performance-based compensation management, linking employee performance reviews to salary adjustments, bonuses, or incentives. HR can configure performance plans, evaluate results, and apply compensation changes accordingly.

#### Set up fixed compensation plans (Use pay for performance to manage compensation in Dynamics 365 Human Resources) (55.70.070.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Use pay for performance to manage compensation in Dynamics 365 Human Resources".

Test cases:

- `55.70.070.300.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update compensation with a position transfer in Dynamics 365 Human Resources (55.70.070.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario enables HR to update a worker’s compensation when they transfer to a new position. The system recalculates compensation based on the new role, grade, or location, ensuring payroll accuracy.

#### Manage positions (Update compensation with a position transfer in Dynamics 365 Human Resources) (55.70.070.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "Update compensation with a position transfer in Dynamics 365 Human Resources".

Test cases:

- `55.70.070.400.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.70.070.400.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.70.070.400.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.70.070.400.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Process compensation plan in Dynamics 365 Human Resources (55.70.070.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario involves creating, managing, and processing compensation plans (e.g., salary structures, incentive programs) within Dynamics 365. HR can define plan rules, assign workers, and automate compensation calculations.

#### Set up fixed compensation plans (Process compensation plan in Dynamics 365 Human Resources) (55.70.070.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Process compensation plan in Dynamics 365 Human Resources".

Test cases:

- `55.70.070.500.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update compensation with a promotions in Dynamics 365 Human Resources (55.70.070.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario allows HR to update a worker’s compensation following a promotion. The system applies new compensation rates based on the promoted role and updates payroll records accordingly.

#### Set up fixed compensation plans (Update compensation with a promotions in Dynamics 365 Human Resources) (55.70.070.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Update compensation with a promotions in Dynamics 365 Human Resources".

Test cases:

- `55.70.070.600.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Request compensation changes in Manager Self-Service in Dynamics 365 Human Resources (55.70.070.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

This scenario enables managers to request compensation changes for their team members via self-service portals. Requests are routed for approval and, once approved, update compensation records and payroll.

#### Set up fixed compensation plans (Request compensation changes in Manager Self-Service in Dynamics 365 Human Resources) (55.70.070.900.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Human resources > Compensation
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Request compensation changes in Manager Self-Service in Dynamics 365 Human Resources".

Test cases:

- `55.70.070.900.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
