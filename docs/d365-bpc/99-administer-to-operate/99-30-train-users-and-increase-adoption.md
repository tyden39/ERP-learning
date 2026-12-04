# Train users and increase adoption (99.30.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Copilot Cowork; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/administer-to-operate-train-users-increase-adoption-overview


## Develop training strategy (99.30.001.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/implementation-guide/training-strategy

Recommended practices:
- Have training objectives that are SMART (specific, measurable, achievable, realistic, and timely).
- Make them relevant to your organization's goal of user adoption, and make them fit the organization's overall change management goals.
- Have a process for incrementally updating the training plan as necessary to reflect scope, changes, risks, and dependencies, to ensure adoption and engagement.
- Consider what to include as far as system processes and business processes, so that the training provides the best possible foundation to system users.
- Ensure that the training schedule accounts for key project milestones, resource requirements and availability, dates, and tasks, and that it's aligned with the overall project plan.
- Consider several types of content, the time to create it, and the effort to deliver and maintain it.
- Cover how you store the content, and the skill set of the authors and trainers.
- Ensure that trainers and super users are trained well in advance of system user training. Ideally, this training should occur before user acceptance testing (UAT).
- Ensure that the training plan appropriately addresses accessibility.
- Identify a process to provide for continuous training in alignment with Microsoft updates and changes to the solution, and also with changes in roles and responsibilities.

## Identify training needs (99.30.010.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

Recommended practices:  * Have training objectives that are SMART (specific, measurable, achievable, realistic, and timely).  * Make them relevant to your organization's goal of user adoption, and make them fit the organization's overall change management goals.  * Have a process for incrementally updating the training plan as necessary to reflect scope, changes, risks, and dependencies, to ensure adoption and engagement.  * Consider what to include as far as system processes and business processes, so that the training provides the best possible foundation to system users.  * Ensure that the training schedule accounts for key project milestones, resource requirements and availability, dates, and tasks, and that it's aligned with the overall project plan.  * Consider several types of content, the time to create it, and the effort to deliver and maintain it.  * Cover how you store the content, and the skill set of the authors and trainers.  * Ensure that trainers and super users are trained well in advance of system user training. Ideally, this training should occur before user acceptance testing (UAT).  * Ensure that the training plan appropriately addresses accessibility.  * Identify a process to provide for continuous training in alignment with Microsoft updates and changes to the solution, and also with changes in roles and responsibilities.

### Identify training needs for finance and operations apps (99.30.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training

## Develop training materials (99.30.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Create user documentation (99.30.020.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training

### Create task recordings (99.30.020.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Human resources > Human resources > Training

### Create online help documentation (99.30.020.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training

#### Inspect Human resources > User defined links > Configure links (99.30.020.300.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Human resources > User defined links > Configure links
- Menu item: &mi=Display:UserDefinedLinkSetup
- Functional area: Functional areas > Human resources > Human resources > Training

Read-only inspection of Human resources > User defined links > Configure links through &mi=Display:UserDefinedLinkSetup. User-defined contextual links/help definitions, not a workplace-hazard process inferred from a consumer edge. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.30.020.300.100.100` Read Human resources > User defined links > Configure links — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Open UserDefinedLinkSetup, navigate SetupGrid by NavigationGrid_Name and NavigationGrid_SurfaceForm, and select only the requested unique link/context. - 3. Compare actual New/header field names only when present: link/display name/group/surface/target system/enabled and DeepLinkDetail current-company/target-company/target-menu fields. Internet address is a displayed Link, not a plain URL setter. - 4. Return actual matching values and scope or explicit missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, Apply, activation or generation.
- `99.30.020.300.100.110` Prepare: Reference-bound definition entry — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-configure-links version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Configure links in Human Resources." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c56354v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Human Resources aliases: - d6689987c56354v0 ---  # Human resources > User defined links > Configure links  ## Description  Configure links defines reusable Human resources values or rules that users select when completing related setup and business processes. Organizations configure configure links when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate configure links by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Human resources scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Human resources > User defined links > Configure links` Menu item: `&mi=Display:UserDefinedLinkSetup`  ## Grounded source scope  Bind explicit caller-approved `@company`, the named operation, complete target identity and only its requested inputs. Preserve omission, intentional blank, false and zero distinctly. Accepted catalog Description and current richer/fallback business narrative are different retained values; neither is overwritten. Configuration/localization/feature gates below remain required context. This source does not assign a new owning BPC process, activate an API/runtime route, or claim a complete canonical chain.  Read uses the exact menu, actual form/context and freshly resolved unique row. Preserve legal-entity/effective-version/parent discriminators; report missing, ambiguous or different identities instead of selecting the first row or creating a replacement. For native grid selection give an explicit marking choice; filtering clears marks. Child/membership reads stay in the selected exact parent's scope.  HasLookup is not editability. Use only the actual named lookup, exact caller-approved existing identity AND its actual descriptive columns, fresh row resolution and real selection/parent application. Where actual CloseSelectButton exists use it; otherwise use only the currently visible selection or documented first-column/parent application. Closing cancels and applies nothing. Null requiredness/editability is unknown, not false/true. Readonly ReferenceGroup wrappers and their child Inputs are not raw reference setters.  A positive real New header is distinct from an empty navigation grid. Sparse/null entry remains a precise branch hold, not a successful field entry or universal Create prohibition. Optional children/selected-record Update/Delete/amount domains/policy activation do not erase basic definition source. Do not silently drop requested fields, change references, use another transport or default policy to bypass an unresolved requested branch.  Only a separately authorized, fully grounded named definition write may use its actual commit control. Calendar uses its actual Create command, not generic Save. Other supported basic headers use actual enabled SystemDefinedSaveButton, then SystemDefinedRefreshButton and an independent exact-identity reopen comparing every requested value and omitted-field before-image. Preserve/stop on warnings, errors and uncertain effects; never infer persistence from row count, close, an empty grid or a warning response. No write permission or execution follows from source authorship. Read/inspection never uses Save, Apply, external navigation, child commit, activation or generation.  ## Retained target gates  - Products MS BPC: `Human Resources`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit target | Caller-approved company; observed CCUS is not a default or a company-switch instruction. | | `@link` | string | Required UserDefinedLink_Name; scope also includes actual surface/context discriminators. | | `@displayName` | string | Required UserDefinedLink_DisplayName. | | `@linkReferences` | explicit existing-reference object | Required GroupName/BaseName/SurfaceForm through actual lookups; surface limited to listed EssWorkspace/HcmJob/HcmPosition/HcmWorker/HcmWorkerV2. | | `@targetMenu` | exact AOT menu-name string | Required UserDefinedLink_MenuItem, not arbitrary SQL or a URL setter. | | `@linkPolicy` | explicit object | Separate IsEnabled and UseUserCurrentCompany Booleans plus requested actual target-company reference; no inferred clearing/dependency, no target navigation. |  ## Specific definition boundaries  Required group/target-system/surface references are not arbitrary strings. Lookup captions/grid names/CloseSelectButton differ. Internet address Link is not a URL input and opening it is outside this definition. No SSO/connectivity/target authorization proof.  ### Exact context-scoped Read  Operation key: `source:d6689987c56354v0:read`  Expected result: A uniquely scoped link-definition inspection or qualified setup draft; not SSO setup, external target connectivity, authorization validation or opening an external site.  - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Open UserDefinedLinkSetup, navigate SetupGrid by NavigationGrid_Name and NavigationGrid_SurfaceForm, and select only the requested unique link/context. - 3. Compare actual New/header field names only when present: link/display name/group/surface/target system/enabled and DeepLinkDetail current-company/target-company/target-menu fields. Internet address is a displayed Link, not a plain URL setter. - 4. Return actual matching values and scope or explicit missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, Apply, activation or generation.  ### Reference-bound definition entry  Operation key: `source:d6689987c56354v0:createdefinitioncandidate`  Expected result: A uniquely scoped link-definition inspection or qualified setup draft; not SSO setup, external target connectivity, authorization validation or opening an external site.  - 1. Bind only this named operation's explicit inputs, exact accepted menu/context and caller company; obey the definition/readonly/reference/warning boundaries above. No automatic policy, owner or business execution. - 2. Actual New exposes required UserDefinedLink_Name, UserDefinedLink_DisplayName, UserDefinedLink_GroupName, UserDefinedLink_SurfaceForm, UserDefinedLink_BaseName and UserDefinedLink_MenuItem. Preserve required references rather than inventing a simple arbitrary-URL definition. - 3. BaseName lookup is UserDefinedLinkBaseUri_SysTL/Grid/Sel with SysGen_Address; empty now. GroupName lookup is SysLookupPicklist caption Select a group, gridList/List_column_1 with CloseSelectButton; empty now. Do not raw-assign either lookup field or invent target-system/group records. - 4. SurfaceForm lookup is SysLookupPicklist caption Surface link on form, List/List_column_1 with actual values EssWorkspace,HcmJob,HcmPosition,HcmWorker,HcmWorkerV2 and CloseSelectButton. Choose only the caller-approved listed surface through that lookup, not an arbitrary AOT form. - 5. DeepLinkDetail contains UserDefineLink_UseUserCurrentCompany checkbox, UserDefineLink_Company Input/HasLookup=true and required UserDefinedLink_MenuItem Input with AOT-menu-name help. UserDefinedLink_IsEnabled is a separate checkbox. - 6. Use caller-approved target/menu/company/mode/enabled decisions only after resolving required references. Future named Save/Refresh/exact-link comparisons do not open the target URL or demonstrate successful navigation.

## Plan training delivery (99.30.030.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Determine training environments (99.30.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training

## Conduct training (99.30.040.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Copilot Cowork
- Functional area: Business process catalog > Administer to operate

### Conduct end user training (99.30.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training

### Run scenario-based adoption sessions for Copilot Cowork (99.30.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/training/paths/delegate-work-with-copilot-cowork/
https://learn.microsoft.com/copilot/cowork/get-started

Adoption leads select a target persona and a small set of everyday scenarios, then run hands-on sessions in which users delegate real work to Copilot Cowork and review the results before anything is sent. Feedback from the sessions shows which scenarios deliver value and should be scaled across the organization.

## Provide ongoing support (99.30.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Provide ongoing training support for finance and operations apps (99.30.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training

## Measure adoption and success (99.30.060.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Copilot Cowork; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate

### Measure adoption and success for finance and operations apps (99.30.060.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training

### Monitor usage of Copilot Cowork in the Microsoft 365 admin center (99.30.060.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/microsoft-365/admin/activity-reports/cowork-usage-report

Administrators use the Copilot Cowork usage dashboard in the Microsoft 365 admin center to track active users, total and scheduled tasks, and retention over time. The dashboard also shows grace-period status for usage-based billing and pending access requests, and the data can be exported for further adoption analysis.

### Review readiness for Microsoft 365 Copilot in the Microsoft 365 admin center (99.30.060.300)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/microsoft-365/admin/activity-reports/microsoft-365-copilot-readiness

Administrators review the Copilot readiness report in the Microsoft 365 admin center to see which users have prerequisite licenses, which devices use an eligible update channel, and which unlicensed users are suggested candidates for Copilot. The results support a data-driven license assignment plan and rollout of Microsoft 365 Copilot.

### Manage access to the Copilot Dashboard for Microsoft 365 Copilot in Viva Insights (99.30.060.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/viva/insights/advanced/admin/manage-settings-copilot-dashboard

AI administrators control who can open the Microsoft Copilot Dashboard by turning the Viva Insights web app on or off for the tenant, groups, or individual users and by managing auto-enablement for the tenant. Users who already have access can delegate it to others so the right leaders see adoption and impact insights.

### Configure Copilot Analytics settings for Microsoft 365 Copilot in Viva Insights (99.30.060.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/viva/insights/advanced/admin/manage-settings-copilot-dashboard

Administrators configure Copilot Analytics settings in Viva Insights so that the Copilot Dashboard reports accurate, privacy-protected insights. They upload organizational attributes and aggregated survey results, set the minimum group size for group-level metrics, and maintain an exclusion list that hides selected users from aggregated insights.

### Configure feedback collection for Microsoft 365 Copilot in the Microsoft 365 Apps admin center (99.30.060.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/privacy/microsoft-365/feedback/feedback-manage

Administrators use Cloud Policy in the Microsoft 365 Apps admin center to control whether users can submit feedback, respond to surveys, include screenshots and log files, and be contacted for follow-up about Microsoft 365 Copilot. Policies can target specific Microsoft Entra groups, and submitted feedback can be reviewed in the Microsoft 365 admin center.

### Record Copilot interactions for Dynamics 365 Customer Service in the Copilot Service admin center (99.30.060.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Human resources > Human resources > Training
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-copilot-features

Administrators turn on the setting in the Copilot Service admin center that records transcripts of customer service representatives' interactions with Copilot in Dynamics 365 Customer Service. The recorded data shows how representatives use Copilot and can be downloaded to analyze the knowledge Copilot draws on and build usage reports.

## Refine the training program (99.30.070.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Refine the training program for finance and operations apps (99.30.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Human resources > Human resources > Training
