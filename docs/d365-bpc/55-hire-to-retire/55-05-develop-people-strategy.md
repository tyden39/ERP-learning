# Develop people strategy (55.05.000.000)

End-to-end process: **Hire to retire** (55.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- APQC: 7.1 Develop and manage human resources planning, policies, and strategies
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-plan-recruit-workforce-overview


## Define organizational structure (55.05.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.1.1 Develop human resources strategy
- Functional area: Business process catalog > Hire to retire

Defining the organizational structure in Dynamics 365 Finance & Operations involves establishing the hierarchy of legal entities, operating units, departments, and positions. This structure underpins all HR, financial, and operational processes, enabling organizations to manage reporting relationships, approval workflows, and resource allocation. The system supports flexible modeling of business units, allowing for clear delineation of responsibilities, reporting lines, and integration with other modules such as payroll, expense management, and security roles.

### Create positions in Dynamics 365 Human Resources (55.05.010.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario involves establishing new positions within the organization using Dynamics 365 Human Resources. Positions are defined with attributes such as job title, department, reporting relationships, and employment type. The process ensures that each role is clearly documented, facilitating workforce planning, recruitment, and assignment of workers. Positions serve as the foundational element for linking employees to organizational structure, compensation, and workflow approvals.

#### Manage positions (Create positions in Dynamics 365 Human Resources) (55.05.010.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "Create positions in Dynamics 365 Human Resources".

Test cases:

- `55.05.010.100.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.100.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.100.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.100.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Retail and Commerce > Employees > All positions (55.05.010.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `55.05.010.100.110.100` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-all-positions version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying All positions." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56366v0" microsoftId: "d6689987c56366v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c56366v0", "Retail and Commerce > Employees > All positions"] ---  # Retail and Commerce > Employees > All positions  ## Description  All positions defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure all positions when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate all positions by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  Detailed typed-source alternatives below supplement the preserved business scope. Existing metadata gates and any separately grounded UI procedures remain unchanged; entity fields are not UI controls or transport permission.  ## Execution contract  Menu path: `Retail and Commerce > Employees > All positions` Menu item: `&mi=Display:HcmPositionList_1`  ## Typed entity source alternative  Exact discovered entity set `PositionsV2` / AOT `HcmPositionV2Entity`. Accepted catalog menu `&mi=Display:HcmPositionList_1` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Commerce`  This root is global. Its complete key is `PositionId`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `PositionId` / `@PositionId` | Type="String"; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=25 | complete primary key | | `Description` / `@Description` | Type="String"; MaxLength=60 | explicit requested assignment/comparison | | `JobId` / `@JobId` | Type="String"; IsRequired=true; MaxLength=100 | explicit requested assignment/comparison | | `PositionTypeId` / `@PositionTypeId` | Type="String"; MaxLength=20 | explicit requested assignment/comparison | | `DepartmentNumber` / `@DepartmentNumber` | Type="String"; MaxLength=30 | explicit requested assignment/comparison | | `TitleId` / `@TitleId` | Type="String"; MaxLength=65 | explicit requested assignment/comparison | | `DetailEffective` / `@DetailEffective` | Type="DateTime" | explicit requested assignment/comparison | | `DetailExpiration` / `@DetailExpiration` | Type="DateTime" | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56366v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `PositionId`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `PositionsV2` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `PositionId`, `Description`, `JobId`, `PositionTypeId`, `DepartmentNumber`, `TitleId`, `DetailEffective`, `DetailExpiration` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read one exact global PositionId String<=25; currentCompany does not add a dataAreaId key. Retail HcmPositionList_1 menu context/filter is not proved identical to all PositionsV2 records. - 2. PositionId is readonly-update/editable-create but IsRequired was NOT returned for it; do not assume manual allocation is mandatory, omission generates a number or generation/reservation is safe. - 3. JobId is explicitly required String<=100 and has HcmJobEntity JobId->JobId relationship ZeroMore. Description<=60, PositionTypeId<=20, DepartmentNumber<=30, TitleId<=65; never replace the string references with invented internal Long0 values. - 4. Preserve exact metadata relationships: department OperatingUnitNumber, position-type ID and title ID; WorkCalendar requires BOTH Schedule->CalendarId and ScheduleLegalEntity->DataAreaId. Default dimensions additionally join PaidByLegalEntity and PositionId despite the position root being global. - 5. Do not select worker names/personnel assignments or change Worker, employment, benefit enrollment, salary, earnings generation, payroll schedules or financial dimensions as part of a basic position-definition source.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56366v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `PositionId`, `Description`, `JobId`, `PositionTypeId`, `DepartmentNumber`, `TitleId`, `DetailEffective`, `DetailExpiration`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Position identity allocation, effective/expiration-date business rules, actual referenced definitions, Retail menu filtering and public writer/primary definition ownership remain unresolved.  Use the fresh exact identity/key/company/projection contract and field validation in case 55.05.010.100.110.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `55.05.010.100.110.110` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-all-positions version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying All positions." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56366v0" microsoftId: "d6689987c56366v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c56366v0", "Retail and Commerce > Employees > All positions"] ---  # Retail and Commerce > Employees > All positions  ## Description  All positions defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure all positions when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate all positions by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  Detailed typed-source alternatives below supplement the preserved business scope. Existing metadata gates and any separately grounded UI procedures remain unchanged; entity fields are not UI controls or transport permission.  ## Execution contract  Menu path: `Retail and Commerce > Employees > All positions` Menu item: `&mi=Display:HcmPositionList_1`  ## Typed entity source alternative  Exact discovered entity set `PositionsV2` / AOT `HcmPositionV2Entity`. Accepted catalog menu `&mi=Display:HcmPositionList_1` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Commerce`  This root is global. Its complete key is `PositionId`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `PositionId` / `@PositionId` | Type="String"; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=25 | complete primary key | | `Description` / `@Description` | Type="String"; MaxLength=60 | explicit requested assignment/comparison | | `JobId` / `@JobId` | Type="String"; IsRequired=true; MaxLength=100 | explicit requested assignment/comparison | | `PositionTypeId` / `@PositionTypeId` | Type="String"; MaxLength=20 | explicit requested assignment/comparison | | `DepartmentNumber` / `@DepartmentNumber` | Type="String"; MaxLength=30 | explicit requested assignment/comparison | | `TitleId` / `@TitleId` | Type="String"; MaxLength=65 | explicit requested assignment/comparison | | `DetailEffective` / `@DetailEffective` | Type="DateTime" | explicit requested assignment/comparison | | `DetailExpiration` / `@DetailExpiration` | Type="DateTime" | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56366v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `PositionId`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `PositionsV2` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `PositionId`, `Description`, `JobId`, `PositionTypeId`, `DepartmentNumber`, `TitleId`, `DetailEffective`, `DetailExpiration` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read one exact global PositionId String<=25; currentCompany does not add a dataAreaId key. Retail HcmPositionList_1 menu context/filter is not proved identical to all PositionsV2 records. - 2. PositionId is readonly-update/editable-create but IsRequired was NOT returned for it; do not assume manual allocation is mandatory, omission generates a number or generation/reservation is safe. - 3. JobId is explicitly required String<=100 and has HcmJobEntity JobId->JobId relationship ZeroMore. Description<=60, PositionTypeId<=20, DepartmentNumber<=30, TitleId<=65; never replace the string references with invented internal Long0 values. - 4. Preserve exact metadata relationships: department OperatingUnitNumber, position-type ID and title ID; WorkCalendar requires BOTH Schedule->CalendarId and ScheduleLegalEntity->DataAreaId. Default dimensions additionally join PaidByLegalEntity and PositionId despite the position root being global. - 5. Do not select worker names/personnel assignments or change Worker, employment, benefit enrollment, salary, earnings generation, payroll schedules or financial dimensions as part of a basic position-definition source.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56366v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `PositionId`, `Description`, `JobId`, `PositionTypeId`, `DepartmentNumber`, `TitleId`, `DetailEffective`, `DetailExpiration`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Position identity allocation, effective/expiration-date business rules, actual referenced definitions, Retail menu filtering and public writer/primary definition ownership remain unresolved.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "PositionsV2", "entityName": "PositionV2", "aotName": "HcmPositionV2Entity", "rootTableIsGlobal": true, "rootTableIdIsNotBusinessIdentity": 16292, "observedCompany": "CCUS", "requiredFields": [ "JobId" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "PositionId" ], "keyTypes": { "PositionId": { "Type": "String", "Label": "Position", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 25 } }, "exactIdentityBindings": { "companyIdParameterFromInput": null, "nonCompanyPredicates": [ { "field": "PositionId", "input": "@PositionId", "constraintSource": "fieldContract.fields.PositionId.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "PositionId", "Description", "JobId", "PositionTypeId", "DepartmentNumber", "TitleId", "DetailEffective", "DetailExpiration" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.PositionId AS [PositionId], e.Description AS [Description], e.JobId AS [JobId], e.PositionTypeId AS [PositionTypeId], e.DepartmentNumber AS [DepartmentNumber], e.TitleId AS [TitleId], e.DetailEffective AS [DetailEffective], e.DetailExpiration AS [DetailExpiration] FROM PositionsV2 e WHERE e.PositionId = @PositionId", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Global identity: no synthetic dataAreaId key; captured CCUS is metadata-session context only.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit PositionId and required JobId; independently verified job reference.", "Requested date-effective/detail fields and exact date intervals; preserve assignment/payroll/worker scope.", "Independently resolved Long references if requested; code and Long fields are not interchangeable.", "Native HR/payroll authority and reviewed current write transport/effective-dating contract. Preparation is not Create/Update." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "JobId" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "PositionId" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

### Define the department structure in Dynamics 365 Human Resources (55.05.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Departments > Departments
- Menu item: OMDepartment
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/organizations-organizational-hierarchies; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/plan-organizational-hierarchy; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/create-operating-unit; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-add-department-hierarchy; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-departments; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-value-stream

Defining the department structure in Dynamics 365 involves creating and organizing departments to reflect the company’s operational hierarchy. Departments are linked to positions and workers, supporting reporting, budgeting, and workflow routing. This structure enables clear delineation of responsibilities and facilitates organizational analysis.

#### Set up departments (Define the department structure in Dynamics 365 Human Resources) (55.05.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Departments > Departments
- Menu item: OMDepartment
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/organizations-organizational-hierarchies; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/plan-organizational-hierarchy; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/create-operating-unit; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-add-department-hierarchy; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-departments; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-value-stream

On the Operating unit page, perform the work that backs "Define the department structure in Dynamics 365 Human Resources".

Test cases:

- `55.05.010.200.100.100` Create a Operating unit record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.200.100.200` View a Operating unit record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.200.100.300` Update a Operating unit record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define reporting hierarchy in Dynamics 365 Human Resources (55.05.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario establishes the reporting relationships between positions and workers, forming the organizational hierarchy. The hierarchy supports workflow approvals, managerial oversight, and reporting structures within Dynamics 365. It is essential for routing expense approvals, time-off requests, and other HR-related workflows.

#### Manage positions (Define reporting hierarchy in Dynamics 365 Human Resources) (55.05.010.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "Define reporting hierarchy in Dynamics 365 Human Resources".

Test cases:

- `55.05.010.300.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.300.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.300.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.300.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Human resources > Positions > All positions (55.05.010.300.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Human resources > Positions > All positions
- Menu item: &mi=Display:HcmPositionList_All
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Read-only inspection of Human resources > Positions > All positions through &mi=Display:HcmPositionList_All. Position organizational relationships, not position types. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.05.010.300.110.100` Read Human resources > Positions > All positions — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open `HcmPositionList` from **Human resources > Positions > All positions**. - 2. Locate the row whose **Position** control `HcmPosition_1_PositionId` equals `@positionId`. Require one exact displayed match; a similar description is not an identity match. - 3. Read **Description** (`HcmPositionDetail_1_Description`), **Department** (`HcmPositionDetail_1_Department`) and **Job** (`HcmPositionDetail_1_Job`); compare each supplied expectation. - 4. Read **Title** (`HcmPositionDetail_1_Title`) and **Reports to position** (`HcmPositionHierarchyLine_ParentPositionCopy1`), keeping job classification separate from the reporting relationship. - 5. Read **Worker** (`HcmPositionWorkerAssignment_1_Worker`); distinguish an intentionally unassigned position from a failed lookup. - 6. Record the displayed comparisons and select **Back** (`SystemDefinedCloseButton`) without selecting New, Copy position, Mass update or Transfer worker.

#### Create and configure position type in Dynamics 365 Finance (55.05.010.300.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Human resources
- Products: Finance
- Menu path: Human resources > Positions > Position types
- Menu item: HcmPositionType
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the captured Position types surface to create and configure position type in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.05.010.300.410.100` Create position type — Prerequisite: open the cached Position types page and perform one profile-supported objective: Create position type. Do not infer continuation beyond captured controls.  Require explicit @positionType, @descriptionOfThePositionType and @classificationOfThePositionType. Resolve exact HcmPositionType_TypeId; never choose the first row or enum option. An existing exact row with all three values equal skips New through Save and proceeds to independent comparison. A different existing meaning is a conflict, not overwrite authority. Only an absent code follows Create. Stop on validation or uncertain commit without replay.
- `55.05.010.300.410.200` View position type — Prerequisite: open the cached Position types page and perform one profile-supported objective: View position type. Do not infer continuation beyond captured controls.  Require explicit @positionType, @descriptionOfThePositionType and @classificationOfThePositionType. Resolve exact HcmPositionType_TypeId; never choose the first row or enum option. An existing exact row with all three values equal skips New through Save and proceeds to independent comparison. A different existing meaning is a conflict, not overwrite authority. Only an absent code follows Create. Stop on validation or uncertain commit without replay.
- `55.05.010.300.410.300` Delete position type — Prerequisite: open the cached Position types page and perform one profile-supported objective: Delete position type. Do not infer continuation beyond captured controls.

### Make changes to the reporting hierarchy in Dynamics 365 Human Resources (55.05.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

This scenario covers updates to the reporting hierarchy, such as reassigning managers or restructuring teams. Changes are reflected in workflow routing and organizational reporting, ensuring that approvals and oversight remain accurate.

#### Manage positions (Make changes to the reporting hierarchy in Dynamics 365 Human Resources) (55.05.010.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "Make changes to the reporting hierarchy in Dynamics 365 Human Resources".

Test cases:

- `55.05.010.400.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.400.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.400.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.400.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage changes to positions with position actions in Dynamics 365 Human Resources (55.05.010.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

Position actions include updates such as promotions, transfers, or status changes. These actions ensure that position data remains current and supports accurate reporting and workflow routing.

#### Manage positions (Manage changes to positions with position actions in Dynamics 365 Human Resources) (55.05.010.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Positions > Positions
- Menu item: HcmPositionList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-earnings-generation-process; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/localizations/usa/noam-usa-generate-earnings; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/hr/tasks/hire-candidate-through-recruiting; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-expire-job-title; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-modify-reporting-relationships-position; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-personnel-management-workspace; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-set-up-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-recruit-whats-new; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the All positions page, perform the work that backs "Manage changes to positions with position actions in Dynamics 365 Human Resources".

Test cases:

- `55.05.010.500.100.100` Create a All positions record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.500.100.200` View a All positions record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.500.100.300` Update a All positions record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.500.100.400` Delete a All positions record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Update department structure (company reorganization) in Dynamics 365 Human Resources (55.05.010.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Departments > Departments
- Menu item: OMDepartment
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/organizations-organizational-hierarchies; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/plan-organizational-hierarchy; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/create-operating-unit; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-add-department-hierarchy; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-departments; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-value-stream

This scenario involves updating department structures to reflect reorganizations, mergers, or other changes. Updates ensure that reporting, budgeting, and workflow routing remain accurate.

#### Set up departments (Update department structure (company reorganization) in Dynamics 365 Human Resources) (55.05.010.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Departments > Departments
- Menu item: OMDepartment
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/organizations-organizational-hierarchies; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/plan-organizational-hierarchy; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/create-operating-unit; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-add-department-hierarchy; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-departments; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-value-stream

On the Operating unit page, perform the work that backs "Update department structure (company reorganization) in Dynamics 365 Human Resources".

Test cases:

- `55.05.010.600.100.100` Create a Operating unit record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.600.100.200` View a Operating unit record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.010.600.100.300` Update a Operating unit record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Create and manage project teams in Dynamics 365 Human Resources (55.05.010.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Project teams are created to support specific initiatives or projects. Teams are composed of workers assigned to roles, supporting collaboration and project management within Dynamics 365.

### Create and manage service resource pools in Dynamics 365 Human Resources (55.05.010.800)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Service resource pools group workers with similar skills or roles for assignment to projects or tasks. Pools support resource planning and allocation.

## Define operating hours and schedule (55.05.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 7.1.1 Develop human resources strategy
- Functional area: Business process catalog > Hire to retire

Defining operating hours and schedules in Dynamics 365 finance and operations apps allows organizations to set standard working times, shifts, and calendars for departments and positions. This configuration supports time tracking, payroll calculations, and resource planning. The system enables assignment of schedules to workers and positions, facilitating compliance with labor regulations and efficient workforce management.

### Create and manage shifts in Dynamics 365 Human Resources (55.05.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Payroll > Labor planning

In base Dynamics 365 finance and operations apps, creating and managing shifts in Dynamics 365 Human Resources enables organizations to define work schedules, assign employees to specific shifts, and ensure coverage across operational periods. This functionality supports compliance with labor regulations, facilitates workforce planning, and integrates with time and attendance tracking. Shifts can be configured for various roles, locations, and business units, allowing for flexible scheduling and efficient resource allocation.

#### Create and configure a working time template in Dynamics 365 Finance (55.05.020.100.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Calendars > Working time templates
- Menu item: WorkTimeTable
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Use the cached Working time templates surface to create and configure a working time template in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.020.100.510.100` View working time template — Perform the profile-supported objective "View working time template" on the cached Working time templates surface. Do not infer continuation beyond captured controls.
- `55.05.020.100.510.200` Copy template working time template — Perform the profile-supported objective "Copy template working time template" on the cached Working time templates surface. Do not infer continuation beyond captured controls.
- `55.05.020.100.510.300` Copy day working time template — Perform the profile-supported objective "Copy day working time template" on the cached Working time templates surface. Do not infer continuation beyond captured controls.

#### Manage copy template for a working time template in Dynamics 365 Finance (55.05.020.100.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Calendars > Working time templates
- Menu item: WorkTimeTable
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Use the cached Working time templates surface to manage copy template for a working time template in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.020.100.520.100` Copy template for working time template — Perform the profile-supported objective "Copy template for working time template" on the cached Working time templates surface. Do not infer continuation beyond captured controls.

#### Manage copy day for a working time template in Dynamics 365 Finance (55.05.020.100.530)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Calendars > Working time templates
- Menu item: WorkTimeTable
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Use the cached Working time templates surface to manage copy day for a working time template in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.020.100.530.100` Copy day for working time template — Perform the profile-supported objective "Copy day for working time template" on the cached Working time templates surface. Do not infer continuation beyond captured controls.

### Create and manage shifts in Dynamics 365 Commerce (55.05.020.110)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Human resources > Payroll > Labor planning

In Dynamics 365 Commerce, shift management allows retail and service organizations to schedule staff for specific store locations and operational hours. The system supports shift creation, assignment, and tracking, ensuring optimal coverage and compliance with labor standards. Integration with POS and time tracking systems enables seamless management of workforce schedules and payroll calculations.

#### Inspect Retail and Commerce > Employees > Time and attendance > Leave and absence types (55.05.020.110.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Employees > Time and attendance > Leave and absence types
- Menu item: &mi=Display:RetailLeaveType
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Read-only inspection of Retail and Commerce > Employees > Time and attendance > Leave and absence types through &mi=Display:RetailLeaveType. Retail leave type scheduling definition, not an assortment/catalog consumer. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `55.05.020.110.100.100` Read Retail and Commerce > Employees > Time and attendance > Leave and absence types — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open RetailLeaveType in caller company. Use Grid and LeaveType_Type to identify the requested type, then compare LeaveType_Description, LeaveType_EarningCode and LeaveType_Category. - 3. Category options are None0, Scheduled1, Unscheduled2. Observed None in empty/unkeyed buffers is not the caller's approved leave policy. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `55.05.020.110.100.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-retail-and-commerce-employees-time-and-attendance-leave-and-absence-types version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Leave and absence types." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56083v0" microsoftId: "d6689987c56083v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c56083v0", "Retail and Commerce > Employees > Time and attendance > Leave and absence types"] ---  # Retail and Commerce > Employees > Time and attendance > Leave and absence types  ## Description  Leave and absence types defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure leave and absence types when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate leave and absence types by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Retail and Commerce > Employees > Time and attendance > Leave and absence types` Menu item: `&mi=Display:RetailLeaveType`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Commerce` - Configuration keys MS BPC: `Retail`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@leaveType` | required string | LeaveType_Type exact selector/key; no unkeyed row identity. | | `@description` | optional string | LeaveType_Description; accepted blank and preserved historical fallback body are distinct. | | `@category` | explicit enum / optional | LeaveType_Category None0/Scheduled1/Unscheduled2, not an observed None default. | | `@earningCodeExpected` | existing reference / comparison | Readonly LeaveType_EarningCode; PayrollEarningCode_SysTL/Grid/SysGen_EarningCode+Description. No borrowed HcmLeaveType Hours rule. |  ## Specific source boundaries  RetailLeaveType -> LeaveType is the exact accepted Commerce surface, not HcmLeaveType or CE. Preserve empty New/null-entry and readonly earning reference qualification; do not borrow the legacy Hours help as a Retail rule.  ### Exact context-scoped Read  Operation key: `source:d6689987c56083v0:read`  Expected result: Report the exact type definition, business description, category and resolved earning-code reference distinctly from worker absence registration, leave balances and payroll execution.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open RetailLeaveType in caller company. Use Grid and LeaveType_Type to identify the requested type, then compare LeaveType_Description, LeaveType_EarningCode and LeaveType_Category. - 3. Category options are None0, Scheduled1, Unscheduled2. Observed None in empty/unkeyed buffers is not the caller's approved leave policy. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c56083v0:createcandidate`  Expected result: Report the exact type definition, business description, category and resolved earning-code reference distinctly from worker absence registration, leave balances and payroll execution.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. SystemDefinedNewButton was invoked. LeaveType_Type is required; LeaveType_Description is a separate input and LeaveType_Category is a real combobox. New showed two unkeyed Category=None rows; do not identify either as a saved named type. - 3. If the caller requires a pay linkage, LeaveType_EarningCode is a readonly ReferenceGroup with HasLookup=true; actual open yields PayrollEarningCode_SysTL/Grid/SysGen_EarningCode and SysGen_Description. Use a resolved lookup path, not its child display input or a raw foreign-key setter.

### Create and manage shifts in the Shifts Microsoft Teams app (55.05.020.120)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Human resources > Payroll > Labor planning

The Shifts app in Microsoft Teams provides a collaborative platform for managing employee schedules, shift swaps, and time-off requests. Integration with Dynamics 365 enables organizations to synchronize workforce data, streamline communication, and ensure accurate payroll processing based on scheduled hours.

### Define calendars in Dynamics 365 Supply Chain Management (55.05.020.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Defining calendars in Dynamics 365 Supply Chain Management allows organizations to set operational days, holidays, and working hours for production sites, warehouses, and resources. Calendars are used to plan production schedules, resource availability, and ensure accurate lead time calculations.

#### Create and configure calendar in Dynamics 365 Supply Chain Management (55.05.020.200.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Human resources
- Products: Supply Chain Management
- Menu path: Human resources > Task management > Calendar
- Menu item: BusinessProcessCalendarList
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Use the captured Calendar setup surface to configure setup data for Define calendars in Dynamics 365 Supply Chain Management.

Test cases:

- `55.05.020.200.310.100` Create calendar — Validate create calendar using the profiled setup surface.
- `55.05.020.200.310.200` Record info — Validate record info using the profiled setup surface.
- `55.05.020.200.310.300` Read mode — Validate read mode using the profiled setup surface.
- `55.05.020.200.310.400` Revert — Validate revert using the profiled setup surface.
- `55.05.020.200.310.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure period template in Dynamics 365 Supply Chain Management (55.05.020.200.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Calendars > Period templates
- Menu item: WorkPeriodTemplate
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Use the captured Period templates surface to create and configure period template in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.05.020.200.710.100` Create period template — Prerequisite: open the cached Period templates page and perform one profile-supported objective: Create period template. Do not infer continuation beyond captured controls.
- `55.05.020.200.710.200` Delete period template — Prerequisite: open the cached Period templates page and perform one profile-supported objective: Delete period template. Do not infer continuation beyond captured controls.

#### Create and configure calendar in Dynamics 365 Supply Chain Management (55.05.020.200.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Human resources
- Products: Supply Chain Management
- Menu path: Human resources > Task management > Calendar
- Menu item: BusinessProcessCalendarList
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Use the captured Calendar surface to create and configure calendar in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.05.020.200.720.100` Create calendar — Prerequisite: open the cached Calendar page and perform one profile-supported objective: Create calendar. Do not infer continuation beyond captured controls.
- `55.05.020.200.720.200` Add days — Prerequisite: open the cached Calendar page and perform one profile-supported objective: Add days. Do not infer continuation beyond captured controls.
- `55.05.020.200.720.300` Delete calendar — Prerequisite: open the cached Calendar page and perform one profile-supported objective: Delete calendar. Do not infer continuation beyond captured controls.

### Define holiday schedule in Dynamics 365 Human Resources (55.05.020.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Holiday schedules in Dynamics 365 Human Resources allow organizations to define company holidays, impacting payroll calculations, shift planning, and compliance with labor laws. These schedules ensure accurate time-off tracking and payroll processing.

#### Set up leave and absence plans (Define holiday schedule in Dynamics 365 Human Resources) (55.05.020.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Leave and absence > Leave and absence plans
- Menu item: LeavePlan
- Functional area: Functional areas > Human resources > Payroll > Labor planning

On the Leave and absence plans page, perform the work that backs "Define holiday schedule in Dynamics 365 Human Resources".

Test cases:

- `55.05.020.300.100.100` Create a Leave and absence plans record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.020.300.100.200` View a Leave and absence plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.020.300.100.300` Update a Leave and absence plans record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.020.300.100.400` Delete a Leave and absence plans record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage resource capacity/schedule in Dynamics 365 Project Operations (55.05.020.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Managing resource capacity and schedules in Dynamics 365 Project Operations enables organizations to allocate resources to projects, track availability, and optimize utilization. The system supports assignment of workers to tasks, monitoring of workloads, and integration with project planning tools.

### Manage resource capacity/schedule in Dynamics 365 Supply Chain Management (55.05.020.410)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Payroll > Labor planning

Resource capacity and scheduling in Dynamics 365 Supply Chain Management allows organizations to plan and allocate resources for production, logistics, and warehouse operations. The system supports capacity planning, shift assignment, and integration with production schedules.

## Define human resources policies (55.05.030.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Human Resources; Copilot Cowork
- APQC: 7.1.1 Develop human resources strategy
- Functional area: Business process catalog > Hire to retire

Dynamics 365 finance and operations apps supports the documentation and enforcement of HR policies, including leave, attendance, benefits, and compliance requirements. Policies can be linked to workflows, approval processes, and employee records, ensuring consistent application across the organization.

### Define the recruiting process in Dynamics 365 Human Resources (55.05.030.025)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

The recruiting process in Dynamics 365 Human Resources enables organizations to manage the end-to-end lifecycle of talent acquisition. This includes creating job requisitions, posting vacancies, tracking applicants, managing interviews, and facilitating offer acceptance. The system supports integration with applicant tracking systems (ATS), automates compliance checks, and ensures that all candidate data is securely stored and accessible for onboarding and reporting purposes. The recruiting process is designed to streamline hiring, improve candidate experience, and ensure regulatory compliance throughout the recruitment journey.

#### Manage recruiting requests (Define the recruiting process in Dynamics 365 Human Resources) (55.05.030.025.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Recruiting

On the Recruiting requests page, perform the work that backs "Define the recruiting process in Dynamics 365 Human Resources".

Test cases:

- `55.05.030.025.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect HRMMedia configuration (55.05.030.025.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: HRMMedia
- Functional area: Functional areas > Human resources > Human resources > Recruiting

Recruitment media setup and contact/language configuration. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `55.05.030.025.110.100` Inspect recruitment-media identity, type and vendor — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use hrmMediaId and explicit company context.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: []
- `55.05.030.025.110.110` Inspect recruitment-media contact and language configuration — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use hrmMediaId and explicit company context.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: []

#### Inspect HRMApplicationEmailTemplate configuration (55.05.030.025.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: HRMApplicationEmailTemplate
- Functional area: Functional areas > Human resources > Human resources > Recruiting

Recruitment application email templates; no email sending. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `55.05.030.025.120.100` Inspect one exact correspondence-action/template mapping and only its requested template content. Do not send email or select InsertButton. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

#### Inspect HRMMediaType configuration (55.05.030.025.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: HRMMediaType
- Functional area: Functional areas > Human resources > Human resources > Recruiting

Recruitment media-type definitions, distinct from media vendor/contact records. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `55.05.030.025.130.100` Inspect the recruitment media-type definition, not a media asset or recruiting project. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

### Define the hiring process in Dynamics 365 Human Resources (55.05.030.050)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

The hiring process in Dynamics 365 Human Resources covers the steps from candidate selection to onboarding. It includes capturing personal and employment details, assigning job positions, managing compliance documentation, and provisioning system access. The process ensures that new hires are properly onboarded, assigned to correct roles, and their employment status is accurately reflected in the system. Automated workflows can trigger IT provisioning, benefits enrollment, and payroll setup, supporting a smooth transition from candidate to employee.

#### Manage recruiting requests (Define the hiring process in Dynamics 365 Human Resources) (55.05.030.050.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Recruitment > Recruiting requests
- Menu item: HcmRecruitingRequest
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

On the Recruiting requests page, perform the work that backs "Define the hiring process in Dynamics 365 Human Resources".

Test cases:

- `55.05.030.050.100.200` View a Recruiting requests record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define the performance and review process in Dynamics 365 Human Resources (55.05.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

The performance and review process in Dynamics 365 Human Resources enables organizations to set goals, conduct performance appraisals, track development plans, and manage feedback cycles. The system supports automated reminders, workflow approvals, and documentation of performance outcomes, ensuring a structured approach to employee development and compliance with organizational policies.

#### Manage performance journals (Define the performance and review process in Dynamics 365 Human Resources) (55.05.030.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Performance > Performance journals
- Menu item: HcmPerfJournal_HR
- Functional area: Functional areas > Human resources > Human resources > Performance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-develop-add-performance-journal

On the Performance journal page, perform the work that backs "Define the performance and review process in Dynamics 365 Human Resources".

Test cases:

- `55.05.030.100.100.100` Create a Performance journal record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.030.100.100.200` View a Performance journal record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.030.100.100.300` Update a Performance journal record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.030.100.100.400` Delete a Performance journal record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect HcmPerfJournalSourceTypes configuration (55.05.030.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: HcmPerfJournalSourceTypes
- Functional area: Functional areas > Human resources > Human resources > Performance

Accepted performance-journal source-type definition and exact actual alias. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `55.05.030.100.110.100` Inspect the exact source-type/owner row. Both observed enum controls and Share/Enabled checkboxes were read-only; empty Options do not establish writable domains. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

### Define payroll policies in Dynamics 365 Human Resources (55.05.030.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

Payroll policies in Dynamics 365 Human Resources allow organizations to define pay cycles, compensation structures, deductions, and compliance requirements. The system can integrate with payroll providers, automate payroll journal entries, and ensure accurate financial reporting. Payroll policies are designed to support regulatory compliance and streamline payroll processing.

#### Set up fixed compensation plans (Define payroll policies in Dynamics 365 Human Resources) (55.05.030.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Compensation > Fixed compensation plans
- Menu item: HRMCompFixedPlanTable
- Functional area: Functional areas > Human resources > Payroll > Payroll
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-overview; https://learn.microsoft.com/dynamics365/human-resources/hr-compensation-structure

On the Fixed compensation plans page, perform the work that backs "Define payroll policies in Dynamics 365 Human Resources".

Test cases:

- `55.05.030.200.100.200` View a Fixed compensation plans record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a earning code in Dynamics 365 Finance (55.05.030.200.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Payroll
- Products: Finance
- Menu path: Payroll > Setup > Earnings > Earning codes
- Menu item: PayrollEarningCode
- Functional area: Functional areas > Human resources > Payroll > Payroll

Use the cached Earning codes surface to create and configure a earning code in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.030.200.510.100` Create earning code — Perform the profile-supported objective "Create earning code" on the cached Earning codes surface. Do not infer continuation beyond captured controls.
- `55.05.030.200.510.200` View earning code — Perform the profile-supported objective "View earning code" on the cached Earning codes surface. Do not infer continuation beyond captured controls.
- `55.05.030.200.510.300` Delete earning code — Perform the profile-supported objective "Delete earning code" on the cached Earning codes surface. Do not infer continuation beyond captured controls.
- `55.05.030.200.510.400` Attempt to create earning code without Description — Perform the profile-supported objective "Attempt to create earning code without Description" on the cached Earning codes surface. Do not infer continuation beyond captured controls.

#### Maintain period type records in Dynamics 365 Finance (55.05.030.200.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Calendars > Period types
- Menu item: ProjPeriodTable
- Functional area: Functional areas > Human resources > Payroll > Payroll

Use the cached Period types surface to maintain period type records in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.030.200.520.100` View period type — Perform the profile-supported objective "View period type" on the cached Period types surface. Do not infer continuation beyond captured controls.
- `55.05.030.200.520.200` Periods for period type — Perform the profile-supported objective "Periods for period type" on the cached Period types surface. Do not infer continuation beyond captured controls.
- `55.05.030.200.520.300` Workers for period type — Perform the profile-supported objective "Workers for period type" on the cached Period types surface. Do not infer continuation beyond captured controls.

### Establish expense reporting policies in Dynamics 365 Finance (55.05.030.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Expense reporting policies in Dynamics 365 Finance enable organizations to define rules for employee expense submissions, approvals, reimbursement methods, and compliance checks. The system supports automated workflows for expense approval, integration with payroll and accounts payable, and detailed reporting for audit and compliance purposes.

#### Create and configure expense report in Dynamics 365 Finance (55.05.030.300.010)

- Work item type: System process
- Status: 40 - Published
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Test cases:

- `55.05.030.300.010.010` Create expense report
- `55.05.030.300.010.020` View expense report
- `55.05.030.300.010.030` Edit
- `55.05.030.300.010.040` Retire policy
- `55.05.030.300.010.050` Parameters

### Review HR documents and find policy conflicts with HR & Onboarding for Cowork (55.05.030.400)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Accounts payable > Expense management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

HR teams use Copilot Cowork with the HR & Onboarding for Cowork plugin to draft HR documents from templates, check them against internal guidance, and compare policies with related documents to find conflicts. HR reviews the flagged issues and resolves them before policies are published.

## Develop code of conduct (55.05.040.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365 Copilot
- APQC: 7.1.1 Develop human resources strategy
- Functional area: Business process catalog > Hire to retire

Organizations can record and communicate codes of conduct in Dynamics 365 finance and operations apps, linking them to onboarding, compliance, and disciplinary processes. The system can track acknowledgments and integrate with HR workflows for policy violations.

### Use Microsoft 365 Copilot to develop a code of conduct (55.05.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365; Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://support.microsoft.com/word/copilot/draft-and-add-content-with-copilot-in-word

Leveraging Microsoft Copilot within Dynamics 365 finance and operations apps, organizations can streamline the creation of a code of conduct by utilizing AI-powered suggestions, templates, and collaborative editing features. Copilot can analyze existing organizational policies, industry standards, and regulatory requirements to propose draft language, highlight gaps, and facilitate stakeholder review. The process typically involves guided prompts, version control, and automated workflows for approvals and publishing, ensuring the code of conduct aligns with company values and compliance needs.

### Manually create a code of conduct (55.05.040.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

Manual creation of a code of conduct in Dynamics 365 finance and operations apps involves drafting policy documents directly within the system, using built-in document management tools or integrated Office 365 applications. The process may include uploading existing documents, collaborating via comments, routing drafts for approval, and storing finalized versions for reference and compliance audits. Manual workflows can be configured for document review, versioning, and access control, ensuring that the code of conduct is properly governed and accessible to relevant stakeholders.

### Use SharePoint to develop a code of conduct (55.05.040.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance

Integrating SharePoint with Dynamics 365 finance and operations apps allows organizations to collaboratively develop, store, and manage their code of conduct outside the core ERP system. SharePoint provides document libraries, version control, access permissions, and workflow automation for policy development. Dynamics 365 can reference SharePoint documents for compliance checks, employee onboarding, or audit purposes, but the actual creation and management of the code of conduct occurs within SharePoint, leveraging its robust collaboration and governance features.

## Define expense policies (55.05.050.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Functional area: Business process catalog > Hire to retire

Initial review in progress.

55.05.050 Define Expense Policies.docx [https://microsoft.sharepoint.com/:w:/t/BusinessApplicationsContentHub/ERTfCy7MjhVNtYC7IgPvdv0BCVLbzPnHajr0kBsbW-C-mQ?e=ki0s9r]

### Define expense policies in Dynamics 365 Finance (55.05.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Expense management

#### Create and configure per diem location in Dynamics 365 Finance (55.05.050.100.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Calculations and codes > Per diem locations
- Menu item: TrvLocations
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Per diem locations form profile to create and configure per diem location in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.05.050.100.410.100` Create per diem location — Prerequisite: open the cached Per diem locations page and perform one profile-supported objective: Create per diem location. Do not infer continuation beyond captured controls.
- `55.05.050.100.410.200` View per diem location — Prerequisite: open the cached Per diem locations page and perform one profile-supported objective: View per diem location. Do not infer continuation beyond captured controls.
- `55.05.050.100.410.300` Delete per diem location — Prerequisite: open the cached Per diem locations page and perform one profile-supported objective: Delete per diem location. Do not infer continuation beyond captured controls.

#### Maintain per diem amount in Dynamics 365 Finance (55.05.050.100.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > Calculations and codes > Per diems
- Menu item: TrvPerDiem
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Per diem amounts form profile to maintain per diem amount in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.05.050.100.420.100` Update per diem amount — Prerequisite: open the cached Per diem amounts page and perform one profile-supported objective: Update per diem amount. Do not infer continuation beyond captured controls.
- `55.05.050.100.420.200` View per diem amount — Prerequisite: open the cached Per diem amounts page and perform one profile-supported objective: View per diem amount. Do not infer continuation beyond captured controls.
- `55.05.050.100.420.300` Open in Microsoft Office — Prerequisite: open the cached Per diem amounts page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Create and configure expense category in Dynamics 365 Finance (55.05.050.100.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > General > Expense categories
- Menu item: TrvCostType
- Functional area: Functional areas > Finance > Accounts payable > Expense management

Use the cached Expense categories form profile to create and configure expense category in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `55.05.050.100.430.100` Create expense category — Prerequisite: open the cached Expense categories page and perform one profile-supported objective: Create expense category. Do not infer continuation beyond captured controls.
- `55.05.050.100.430.200` View expense category — Prerequisite: open the cached Expense categories page and perform one profile-supported objective: View expense category. Do not infer continuation beyond captured controls.
- `55.05.050.100.430.300` Setup — Prerequisite: open the cached Expense categories page and perform one profile-supported objective: Setup. Do not infer continuation beyond captured controls.
- `55.05.050.100.430.400` Validation — Prerequisite: open the cached Expense categories page and perform one profile-supported objective: Validation. Do not infer continuation beyond captured controls.
- `55.05.050.100.430.500` Function — Prerequisite: open the cached Expense categories page and perform one profile-supported objective: Function. Do not infer continuation beyond captured controls.

### Define expense policies in Dynamics 365 Project Operations (lite deployment) (55.05.050.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Finance > Accounts payable > Expense management

In Dynamics 365 Project Operations (lite deployment), "Define expense policies" allows organizations to set up project-specific expense rules, ensuring that costs incurred during project execution are properly governed and allocated. The system supports configuration of expense categories, limits, and approval workflows tailored to project needs. Expense submissions are validated against project budgets and policies, with integration to financial modules for accurate cost tracking and billing. The solution is designed to facilitate compliance, transparency, and control over project-related expenses, supporting both internal and client-billed projects.

## Plan workforce (55.05.060.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- APQC: 7.1.1 Develop human resources strategy
- Functional area: Business process catalog > Hire to retire

PG review to be done : 55.05.060 Plan workforce.docx [https://microsoft.sharepoint.com/:w:/t/BusinessApplicationsContentHub/EZITqdJyApVAuMTDCA4ZDckBPSreeu_Zk1gh3gf92qfFtA?e=OeCQiH]

### Copy a job from a template in Dynamics 365 Human Resources (55.05.060.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

#### Manage jobs (Copy a job from a template in Dynamics 365 Human Resources) (55.05.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the Job page, perform the work that backs "Copy a job from a template in Dynamics 365 Human Resources".

Test cases:

- `55.05.060.100.100.100` Create a Job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.100.100.200` View a Job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.100.100.300` Update a Job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.100.100.400` Delete a Job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a job card device configuration in Dynamics 365 Finance (55.05.060.100.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Setup > Manufacturing execution > Configure job card for devices
- Menu item: JmgRegistrationSetupTouch
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the cached Configure job card for devices surface to create and configure a job card device configuration in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.060.100.510.100` View job card device configuration — Perform the profile-supported objective "View job card device configuration" on the cached Configure job card for devices surface. Do not infer continuation beyond captured controls.
- `55.05.060.100.510.200` Create default setup for job card device configuration — Perform the profile-supported objective "Create default setup for job card device configuration" on the cached Configure job card for devices surface. Do not infer continuation beyond captured controls.
- `55.05.060.100.510.300` Add job card device configuration — Perform the profile-supported objective "Add job card device configuration" on the cached Configure job card for devices surface. Do not infer continuation beyond captured controls.

#### Manage create default setup for a job card device configuration in Dynamics 365 Finance (55.05.060.100.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Setup > Manufacturing execution > Configure job card for devices
- Menu item: JmgRegistrationSetupTouch
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the cached Configure job card for devices surface to manage create default setup for a job card device configuration in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.060.100.520.100` Create default setup for job card device configuration — Perform the profile-supported objective "Create default setup for job card device configuration" on the cached Configure job card for devices surface. Do not infer continuation beyond captured controls.

#### Manage add for a job card device configuration in Dynamics 365 Finance (55.05.060.100.530)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Setup > Manufacturing execution > Configure job card for devices
- Menu item: JmgRegistrationSetupTouch
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the cached Configure job card for devices surface to manage add for a job card device configuration in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.060.100.530.100` Add for job card device configuration — Perform the profile-supported objective "Add for job card device configuration" on the cached Configure job card for devices surface. Do not infer continuation beyond captured controls.

### Create a new job manually in Dynamics 365 Human Resources (55.05.060.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

Creating a new job manually in Dynamics 365 Human Resources enables HR professionals to define unique job roles that may not fit existing templates. This process involves entering job details such as title, responsibilities, qualifications, compensation, and reporting structure directly into the system. Manual job creation supports organizational agility, allowing for rapid response to evolving business needs and ensuring that all roles are accurately represented for workforce planning, compliance, and operational workflows.

#### Manage jobs (Create a new job manually in Dynamics 365 Human Resources) (55.05.060.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the Job page, perform the work that backs "Create a new job manually in Dynamics 365 Human Resources".

Test cases:

- `55.05.060.200.100.100` Create a Job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.200.100.200` View a Job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.200.100.300` Update a Job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.200.100.400` Delete a Job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect HcmJobFamily configuration (55.05.060.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: HcmJobFamily
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Job-family definitions supporting job setup, not department hierarchy. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `55.05.060.200.110.100` Inspect a job-family definition. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

#### Inspect HcmJobType configuration (55.05.060.200.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: HcmJobType
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Distinct job-type definitions supporting job setup. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `55.05.060.200.120.100` Inspect a compensation job-type definition without inferring Exempt status enum values or changing hourly pay. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

#### Create and configure a job card terminal configuration in Dynamics 365 Finance (55.05.060.200.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Setup > Manufacturing execution > Configure job card terminals
- Menu item: JmgRegistrationSetupPC
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the cached Configure job card terminals surface to create and configure a job card terminal configuration in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.060.200.510.100` View job card terminal configuration — Perform the profile-supported objective "View job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.
- `55.05.060.200.510.200` Setup of Action Pane for job card terminal configuration — Perform the profile-supported objective "Setup of Action Pane for job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.
- `55.05.060.200.510.300` Setup of grids for job card terminal configuration — Perform the profile-supported objective "Setup of grids for job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.
- `55.05.060.200.510.400` Create default setup for job card terminal configuration — Perform the profile-supported objective "Create default setup for job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.
- `55.05.060.200.510.500` Add job card terminal configuration — Perform the profile-supported objective "Add job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.

#### Manage setup of Action Pane for a job card terminal configuration in Dynamics 365 Finance (55.05.060.200.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Setup > Manufacturing execution > Configure job card terminals
- Menu item: JmgRegistrationSetupPC
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the cached Configure job card terminals surface to manage setup of Action Pane for a job card terminal configuration in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.060.200.520.100` Setup of Action Pane for job card terminal configuration — Perform the profile-supported objective "Setup of Action Pane for job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.

#### Manage setup of grids for a job card terminal configuration in Dynamics 365 Finance (55.05.060.200.530)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Setup > Manufacturing execution > Configure job card terminals
- Menu item: JmgRegistrationSetupPC
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the cached Configure job card terminals surface to manage setup of grids for a job card terminal configuration in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.060.200.530.100` Setup of grids for job card terminal configuration — Perform the profile-supported objective "Setup of grids for job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.

#### Manage create default setup for a job card terminal configuration in Dynamics 365 Finance (55.05.060.200.540)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Setup > Manufacturing execution > Configure job card terminals
- Menu item: JmgRegistrationSetupPC
- Functional area: Functional areas > Human resources > Human resources > Organization chart

Use the cached Configure job card terminals surface to manage create default setup for a job card terminal configuration in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `55.05.060.200.540.100` Create default setup for job card terminal configuration — Perform the profile-supported objective "Create default setup for job card terminal configuration" on the cached Configure job card terminals surface. Do not infer continuation beyond captured controls.

### Import jobs in Dynamics 365 Human Resources (55.05.060.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

Importing jobs in Dynamics 365 Human Resources allows organizations to bulk upload job records from external sources, such as spreadsheets or other HR systems. This process is essential during system implementations, mergers, or large-scale organizational changes, enabling efficient migration of job data while maintaining data integrity and compliance. The import functionality supports mapping of job attributes, validation of data, and error handling to ensure a smooth transition.

#### Manage jobs (Import jobs in Dynamics 365 Human Resources) (55.05.060.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Jobs > Jobs
- Menu item: HcmJobList
- Functional area: Functional areas > Human resources > Human resources > Organization chart
- References: https://learn.microsoft.com/dynamics365/commerce/tasks/create-pos-permission-groups; https://learn.microsoft.com/dynamics365/human-resources/benefit-bulk; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-define-jobs; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-departments-jobs-positions; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-jobs; https://learn.microsoft.com/dynamics365/human-resources/prorate-contributions

On the Job page, perform the work that backs "Import jobs in Dynamics 365 Human Resources".

Test cases:

- `55.05.060.300.100.100` Create a Job record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.300.100.200` View a Job record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.300.100.300` Update a Job record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.060.300.100.400` Delete a Job record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Develop communication strategy (55.05.070.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- APQC: 7.1.1.7 Communicate HR strategies
- Functional area: Business process catalog > Hire to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/hire-to-retire-develop-communication-strategy

Dynamics 365 finance and operations apps can support communication strategies by enabling automated notifications, workflow alerts, and integration with collaboration tools. The system can be configured to send onboarding, offboarding, and compliance communications to relevant stakeholders.

### Use Copilot to ask questions about benefits (55.05.070.100)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/employee-self-service/declarative-agent-overview

In a typical Dynamics 365 finance and operations apps implementation, Copilot enables employees and HR staff to interactively query benefit plans, eligibility, enrollment status, and coverage details. Users can ask about available health, dental, vision, and retirement benefits, compare plans, and get guidance on enrollment or changes. The system leverages integrated HR modules to surface real-time data, policy documents, and FAQs, supporting self-service and reducing HR administrative workload.

### Use Copilot to ask questions about compensation (55.05.070.200)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/employee-self-service/declarative-agent-overview

In standard Dynamics 365 finance and operations apps, Copilot allows users to inquire about compensation structures, pay grades, salary history, bonus eligibility, and payroll processing. Employees and managers can access compensation statements, review pay cycles, and understand how compensation aligns with roles and performance. The system integrates with payroll and HR modules to provide accurate, up-to-date information and analytics.

### Use Copilot to ask questions about leave and absence (55.05.070.300)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/employee-self-service/declarative-agent-overview

Dynamics 365 finance and operations apps typically supports leave and absence management, allowing employees to check balances, request time off, and review absence policies via Copilot. HR can track leave types, approvals, and compliance, with automated workflows and reporting. The system provides visibility into leave accruals, usage, and trends, supporting both employees and managers.

### Use cases to communicate about harassment issues to HR in Dynamics 365 Human Resources (55.05.070.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

In a full Dynamics 365 HR deployment, employees can report harassment issues confidentially via Copilot or case management modules. The system routes cases to HR, tracks investigation progress, documents outcomes, and ensures compliance with company policies and legal requirements. Automated notifications, secure records, and analytics support a safe workplace environment.

#### Manage HR cases (Use cases to communicate about harassment issues to HR in Dynamics 365 Human Resources) (55.05.070.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Use cases to communicate about harassment issues to HR in Dynamics 365 Human Resources".

Test cases:

- `55.05.070.400.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use cases to communicate safety issues with HR in Dynamics 365 Human Resources (55.05.070.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

Dynamics 365 HR typically enables employees to report safety incidents, hazards, or near-misses via Copilot or dedicated case management. The system tracks incidents, assigns investigations, and supports compliance reporting. Integration with safety policies and analytics helps organizations proactively manage workplace safety.

#### Record and manage injury or illness incidents (Use cases to communicate safety issues with HR in Dynamics 365 Human Resources) (55.05.070.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Injury and illness > Injury or illness incidents
- Menu item: HRMInjuryIncident
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-maintain-employee-injury-illness-information

On the Injury or illness incidents page, perform the work that backs "Use cases to communicate safety issues with HR in Dynamics 365 Human Resources".

Test cases:

- `55.05.070.500.100.100` Create a Injury or illness incidents record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.070.500.100.200` View a Injury or illness incidents record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.070.500.100.300` Update a Injury or illness incidents record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `55.05.070.500.100.400` Delete a Injury or illness incidents record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use cases to implement a "If you see something, say something" program in Dynamics 365 Human Resources (55.05.070.600)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

A typical Dynamics 365 HR deployment supports anonymous or named reporting of workplace concerns (e.g., safety, ethics, compliance) via Copilot or case management. The system routes reports to appropriate HR or compliance teams, tracks resolution, and supports analytics for proactive risk management.

#### Manage HR cases (Use cases to implement a "If you see something, say something" program in Dynamics 365 Human Resources) (55.05.070.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Human Resources
- Menu path: Human resources > Workers > Cases > All cases
- Menu item: CaseListPage_AllMyCases
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/cases; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/define-audit-policies-source-documents

On the Cases page, perform the work that backs "Use cases to implement a "If you see something, say something" program in Dynamics 365 Human Resources".

Test cases:

- `55.05.070.600.100.200` View a Cases record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Generate program FAQs from policy documents with HR & Onboarding for Cowork (55.05.070.700)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

HR and program teams use Copilot Cowork with the HR & Onboarding for Cowork plugin to turn a launch, policy, or program document into a set of frequently asked questions. Cowork groups the questions by topic and links each answer to the original passage, and the team reviews the FAQ before it is published.

### Complete HR requests through the Employee Self-Service agent (55.05.070.800)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Human resources > Human resources > Human resource compliance
- References: https://learn.microsoft.com/microsoft-365/copilot/employee-self-service/declarative-agent-overview

Employees use the Employee Self-Service agent in Microsoft 365 Copilot to ask HR policy and benefits questions and complete supported HR tasks in connected systems such as Workday and ServiceNow. Answers come from organizational HR knowledge, which reduces routine requests to HR teams.
