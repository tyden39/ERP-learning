# Manage system access and security (99.25.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Azure; Commerce; Customer Service; Human Resources; Other; Power Apps; Project Operations; Sales; Teams; Copilot Cowork; Microsoft 365 Copilot; Microsoft Copilot Studio; Microsoft Purview; SharePoint
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-manage-system-access-security

Security owners govern access to systems and the protection of business information. They relate identities, roles, data boundaries and protection controls to the responsibilities of users and service accounts. Changes are reviewed as access needs evolve. The outcome supports authorized operation without assuming that software licensing or a visible application feature establishes permission.


## Review access policies (99.25.010.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Azure; Commerce; Customer Service; Human Resources; Other; Project Operations; Sales; Microsoft 365 Copilot; Microsoft Copilot Studio
- Functional area: Business process catalog > Administer to operate

### Review security roles in finance and operations apps (99.25.010.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security

### Review security roles in customer engagement apps (99.25.010.110)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/power-platform/admin/security-roles-privileges

Review security roles for this product surface (steps differ per product). Ref: https://learn.microsoft.com/power-platform/admin/security-roles-privileges

### Review security roles in Business Central (99.25.010.120)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

Review security roles for this product surface (steps differ per product). Ref: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

### Review security roles in Microsoft Entra ID (99.25.010.130)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Review security roles for this product surface (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

### Review security roles in third-party applications (99.25.010.140)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Review security roles for this product surface (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

### Review and print user access in finance and operations apps (99.25.010.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security

#### System administration > Users > Groups (99.25.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Information technology > Applications > Security management

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `99.25.010.200.100.100` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-groups version: 2.0-typed-source description: Use for exact UserGroups definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c56787v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c56787v0 ---  # System administration > Users > Groups  ## Description  Groups provide group-based security administration for users in Finance. A system administrator imports an approved Microsoft Entra group, assigns the business roles that members should inherit, and ensures each intended member also exists as a Finance user with the baseline access needed to sign in. Use groups for stable job-based or organizational access patterns rather than temporary exceptions, and keep group ownership, membership approval, and role assignment responsibilities explicit. Review segregation-of-duties implications before adding roles, test access with a representative member, and confirm that removing a person from the group removes inherited access as expected. Group assignments should reduce repetitive user maintenance without hiding who authorized a privilege. Reconcile imported groups and active users regularly, especially after reorganizations or role redesign. Questions to ask include how access populations are governed, who approves membership and role changes, and which exceptions must remain individually assigned. Listen for indicators such as the same roles maintained user by user, orphaned groups, members unable to sign in because no user exists, excessive inherited access, or security changes made in the directory without Finance review.  ## Execution contract  Menu path: `System administration > Users > Groups` Menu item: `&mi=Display:SysGroupManagementPage`  ## Typed entity source alternative  Exact discovered entity set `UserGroups` / AOT `SystemUserGroupEntity`. Accepted catalog menu `&mi=Display:SysGroupManagementPage` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Finance` - Configuration keys MS BPC: `SysActiveDirectoryGroup`  This root is global. Its complete key is `GroupId`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `GroupId` / `@GroupId` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=10 | complete primary key | | `name` / `@name` | Type="String"; MaxLength=40 | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56787v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `GroupId`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `UserGroups` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `GroupId`, `name` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read one exact global GroupId, required String<=10/read-only-update/editable-create, from UserGroups/SystemUserGroupEntity. The group-name field is exactly lowercase name, String<=40; not Name or Description. - 2. For a future separately authorized basic header Create, require caller GroupId and include name only if explicitly supplied; inspect the same global key for collisions, never overwrite a matching group or borrow currentCompany as an identity segment. - 3. A future name-only update uses the unchanged GroupId key and only the explicitly requested lowercase name; a readonly existing key does not remove supported create-only identity source. - 4. Relationships is empty. A two-field group definition is NOT membership, an AAD group, security-role authorization or access to either restricted SysSec form. No member add/remove, role grant or group deletion was performed.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56787v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `GroupId`, `name`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Public writer permission and real group/member-role semantics remain external; no membership/Delete/role shell or restricted-form workaround.  Use the fresh exact identity/key/company/projection contract and field validation in case 99.25.010.200.100.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `99.25.010.200.100.110` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-groups version: 2.0-typed-source description: Use for exact UserGroups definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c56787v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c56787v0 ---  # System administration > Users > Groups  ## Description  Groups provide group-based security administration for users in Finance. A system administrator imports an approved Microsoft Entra group, assigns the business roles that members should inherit, and ensures each intended member also exists as a Finance user with the baseline access needed to sign in. Use groups for stable job-based or organizational access patterns rather than temporary exceptions, and keep group ownership, membership approval, and role assignment responsibilities explicit. Review segregation-of-duties implications before adding roles, test access with a representative member, and confirm that removing a person from the group removes inherited access as expected. Group assignments should reduce repetitive user maintenance without hiding who authorized a privilege. Reconcile imported groups and active users regularly, especially after reorganizations or role redesign. Questions to ask include how access populations are governed, who approves membership and role changes, and which exceptions must remain individually assigned. Listen for indicators such as the same roles maintained user by user, orphaned groups, members unable to sign in because no user exists, excessive inherited access, or security changes made in the directory without Finance review.  ## Execution contract  Menu path: `System administration > Users > Groups` Menu item: `&mi=Display:SysGroupManagementPage`  ## Typed entity source alternative  Exact discovered entity set `UserGroups` / AOT `SystemUserGroupEntity`. Accepted catalog menu `&mi=Display:SysGroupManagementPage` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Finance` - Configuration keys MS BPC: `SysActiveDirectoryGroup`  This root is global. Its complete key is `GroupId`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `GroupId` / `@GroupId` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=10 | complete primary key | | `name` / `@name` | Type="String"; MaxLength=40 | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56787v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `GroupId`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `UserGroups` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `GroupId`, `name` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read one exact global GroupId, required String<=10/read-only-update/editable-create, from UserGroups/SystemUserGroupEntity. The group-name field is exactly lowercase name, String<=40; not Name or Description. - 2. For a future separately authorized basic header Create, require caller GroupId and include name only if explicitly supplied; inspect the same global key for collisions, never overwrite a matching group or borrow currentCompany as an identity segment. - 3. A future name-only update uses the unchanged GroupId key and only the explicitly requested lowercase name; a readonly existing key does not remove supported create-only identity source. - 4. Relationships is empty. A two-field group definition is NOT membership, an AAD group, security-role authorization or access to either restricted SysSec form. No member add/remove, role grant or group deletion was performed.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56787v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `GroupId`, `name`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Public writer permission and real group/member-role semantics remain external; no membership/Delete/role shell or restricted-form workaround.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "UserGroups", "entityName": "UserGroup", "aotName": "SystemUserGroupEntity", "rootTableIsGlobal": true, "rootTableIdIsNotBusinessIdentity": 17155, "observedCompany": "CCUS", "requiredFields": [ "GroupId" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "GroupId" ], "keyTypes": { "GroupId": { "Type": "String", "Label": "Group", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 } }, "exactIdentityBindings": { "companyIdParameterFromInput": null, "nonCompanyPredicates": [ { "field": "GroupId", "input": "@GroupId", "constraintSource": "fieldContract.fields.GroupId.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "GroupId", "name" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.GroupId AS [GroupId], e.name AS [name] FROM UserGroups e WHERE e.GroupId = @GroupId", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Global identity: no synthetic dataAreaId key; captured CCUS is metadata-session context only.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit GroupId and requested lowercase name.", "Dedicated security-owner authority and current write transport before any group definition mutation.", "Membership, role assignment, privileges and administrator operations remain excluded. Preparation is not administration." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "GroupId" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "GroupId" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

### Review and print user access in customer engagement apps (99.25.010.210)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/power-platform/admin/security-roles-privileges

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/power-platform/admin/security-roles-privileges

### Review and print user access in Business Central (99.25.010.220)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

### Review and print user access in Microsoft Entra ID (99.25.010.230)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

### Review and print user access in third-party applications (99.25.010.240)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Review access in third-party applications (distinct system processes/test cases per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

### Review service account access in finance and operations apps (99.25.010.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security

### Review service account access in customer engagement apps (99.25.010.310)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/power-platform/admin/security-roles-privileges

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/power-platform/admin/security-roles-privileges

### Review service account access in Microsoft Entra ID (99.25.010.320)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

### Review service account access in third-party applications (99.25.010.330)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Review access in third-party applications (distinct system processes/test cases per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

### Explore and review new security features (99.25.010.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Secure data in the point of sales in Dynamics 365 Commerce (99.25.010.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > Store management

#### Maintain Retail and Commerce > Employees > Permission groups (99.25.010.500.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Employees > Permission groups
- Menu item: &mi=Display:RetailPosPermissionGroup
- Functional area: Functional areas > Customer experience > Commerce > Store management

Source-grounded definition maintenance through &mi=Display:RetailPosPermissionGroup. Child cases separately specify exact supported operations, inputs and control boundaries. Read remains read-only; separately authored Create/Update cases do not certify runtime persistence or business effects.

Test cases:

- `99.25.010.500.100.100` Read Retail and Commerce > Employees > Permission groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailPosPermissionGroup` in the explicit authorized context; do not substitute a sibling shared-form menu. - 2. Open RetailPosPermissionGroup/POS permission groups and resolve caller's existing group through Grid/RetailPosPermissionGroup_PosPermissionGroupId; compare _name and detail _PosPermissionGroupId1(required),_name1. - 3. Read Permissions'39distinct checkboxes by exact raw control identity, not a bulk manager/default switch. Includes managerPrivileges,shift-close/X/Z reports/tender declarations/suspension/voids/drawer/timeclock/multiplelogons/tax/order actions/password-reset/device/sharedshift/non-assorted/transfer-purchase/stockpost/task/refund/fiscal-healthcheck permissions. RetailPositionPosPermission_allowUseSharedShift and _allowManageSharedShift use a DIFFERENT prefix from RetailPosPermissionGroup; preserve it. - 4. Read six Reals separately: maxLineDiscountAmount,maximumDiscountPct,maxTotalDiscountAmount,maxTotalDiscountPct,maxLineReturnAmount,maxTotalReturnAmount. No zero/minimum/unlimited interpretation is supplied by the captured empty-parent values. - 5. Price override actual domain Higher and lower0,Higher only1,Lower only2,None allowed3. Printing receipt copy actual domain Allow always0,Allow only once1,Allow only once and only if HQ DB available2,Never3. Do not copy observed empty-parent None allowed3/Allow always0 as customer policy. - 6. Actual Notifications expansion exposes Operations grid DisplayOrder(Integer) and Operation explicitly readonly lookup-capable ReferenceGroup, nested _OperationName Input/Link not a bypass. One initial unkeyed DisplayOrder0 row WITH HasNextPage=true is not a named subscription or exhaustive absence. - 7. Return named group and requested individual permission/limit/enum/subscription observations. AllowCloseShift and other checkboxes authorize future POS functions; reading them does NOT execute close shifts, refunds, password resets, fiscal skips or assignments. - 8. Compare only explicitly requested values on the same uniquely identified context; report wrong menu, ambiguous/nonvisible key or unresolved parent/reference scope precisely. Leave configuration unchanged and do not invoke the retained action intent.
- `99.25.010.500.100.110` Create the unassigned POS permission-group header — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-permission-groups version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Permission groups." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56815v0" microsoftId: "d6689987c56815v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c56815v0", "Retail and Commerce > Employees > Permission groups"] ---  # Retail and Commerce > Employees > Permission groups  ## Description  Permission groups defines reusable Retail and Commerce values or rules that users select when completing related setup and business processes. Organizations configure permission groups when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate permission groups by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Retail and Commerce scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Used by business processes  ## Source qualification  Actual accepted-menu Read is detailed below; original metadata and wider operation-specific boundaries remain unchanged. Historical recovery disposition is superseded only for this exact Read.  ## Execution contract  Menu path: `Retail and Commerce > Employees > Permission groups` Menu item: `&mi=Display:RetailPosPermissionGroup`  ## Exact combined source scope  Use caller-authorized `@company` and explicit `@recordContext` / `@expectedValues`. An observed ID, zero, timestamp, enum member, active row or checkbox state is not a default. Resolve the actual complete named identity and accepted menu before comparing details; preserve parent, subsystem, company/user scope and explicit false/zero/blank. Return unresolved identity or nonvisible requested fields rather than selecting the first row or claiming exhaustive absence. Only source-marked filterable columns support their own proposed filter; capture executed no filtering, selection, marking or paging.  Readonly reference wrappers and IDs cannot be bypassed through nested Inputs/Links or duplicate headers. Columns, Links, labels, HelpText and trees are not setter/action contracts. NULL/omitted editability or requiredness remains unknown; empty parent/child and paginated zero-visible rows are not negative-membership proof. A command's IsEditable=false metadata alone is not universal proof it is disabled.  The exact new scoped Read below controls this continuation. Existing approved source, selectors and variables remain available under their own original boundaries, not freshly certified by this inspection. Legacy action intents supplied with an explicit before-image procedure retain only that usable Read portion here; Create/Update/Delete/action continuation requires separately grounded exact target/input/effect/commit/independent readback and fresh authority. No arbitrary policy, owner, alias, numeric default or generic saved-header prerequisite is added.  This source writing authorizes no New/Add/Remove, setters, lookup application, Save/Delete, copy/import/export/upload/designer/generation/synchronization/job/SQL/POS/workflow/lead/case/order/payment/fraud/refund/security-role/number/business execution. No new canonical/whole/runtime/persistence promotion or BPC admission follows.  ## Retained target gates  - Products MS BPC: `Commerce` - Configuration keys MS BPC: `Retail`  ### Exact menu and parent-scoped Read  Operation key: `source:d6689987c56815v0:read`  Expected result: Context-qualified POS permission-definition inspection with39flag/sixReal/twoenum distinctions and parent-qualified notification surface, no privileged action or user assignment. Report requested native values or precise unresolved visibility/identity, never a successful mutation, global absence or downstream outcome.  - 1. Open only `&mi=Display:RetailPosPermissionGroup` in the explicit authorized context; do not substitute a sibling shared-form menu. - 2. Open RetailPosPermissionGroup/POS permission groups and resolve caller's existing group through Grid/RetailPosPermissionGroup_PosPermissionGroupId; compare _name and detail _PosPermissionGroupId1(required),_name1. - 3. Read Permissions'39distinct checkboxes by exact raw control identity, not a bulk manager/default switch. Includes managerPrivileges,shift-close/X/Z reports/tender declarations/suspension/voids/drawer/timeclock/multiplelogons/tax/order actions/password-reset/device/sharedshift/non-assorted/transfer-purchase/stockpost/task/refund/fiscal-healthcheck permissions. RetailPositionPosPermission_allowUseSharedShift and _allowManageSharedShift use a DIFFERENT prefix from RetailPosPermissionGroup; preserve it. - 4. Read six Reals separately: maxLineDiscountAmount,maximumDiscountPct,maxTotalDiscountAmount,maxTotalDiscountPct,maxLineReturnAmount,maxTotalReturnAmount. No zero/minimum/unlimited interpretation is supplied by the captured empty-parent values. - 5. Price override actual domain Higher and lower0,Higher only1,Lower only2,None allowed3. Printing receipt copy actual domain Allow always0,Allow only once1,Allow only once and only if HQ DB available2,Never3. Do not copy observed empty-parent None allowed3/Allow always0 as customer policy. - 6. Actual Notifications expansion exposes Operations grid DisplayOrder(Integer) and Operation explicitly readonly lookup-capable ReferenceGroup, nested _OperationName Input/Link not a bypass. One initial unkeyed DisplayOrder0 row WITH HasNextPage=true is not a named subscription or exhaustive absence. - 7. Return named group and requested individual permission/limit/enum/subscription observations. AllowCloseShift and other checkboxes authorize future POS functions; reading them does NOT execute close shifts, refunds, password resets, fiscal skips or assignments. - 8. Compare only explicitly requested values on the same uniquely identified context; report wrong menu, ambiguous/nonvisible key or unresolved parent/reference scope precisely. Leave configuration unchanged and do not invoke the retained action intent.  #### Exact controls for the Read steps above  These are individually named comparisons, not setter bindings. Explicit readonly remains authoritative over nested presentation. Capture values are deliberately not defaults or example payloads.  | Actual context | Type | Control | Label | Source constraint | | --- | --- | --- | --- | --- | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_managerPrivileges` | Manager privileges | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowBlindClose` | Allow blind close | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowCloseShift` | Allow close shift | help: Enabling this permission will allow the logged in user to execute the close shift function. | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowXReportPrinting` | Allow X-report printing | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowZReportPrinting` | Allow Z-report printing | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowTenderDeclaration` | Allow tender declaration | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowFloatingTenderDeclaration` | Allow floating declaration | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowTransactionSuspension` | Allow transaction suspension | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowTransactionVoiding` | Allow transaction voiding | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowChangeNoVoid` | Allow change, no void | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowOpenDrawerOnly` | Open drawer without sale | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_viewTimeClockEntries` | View time clock entries | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowMultipleLogins` | Allow multiple logons | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowMultipleShiftLogon` | Allow multiple shift logon | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowSalesTaxChange` | Allow sales tax change | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowCreateOrder` | Allow create order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowEditOrder` | Allow edit order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowRetrieveOrder` | Allow retrieve order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowAcceptOrder` | Allow accept order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowRejectOrder` | Allow reject order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowPasswordChange` | Allow password change | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowChangePeripheralStation` | Allow change peripheral station | help: Select this to allow the employee who is assigned to the permission group to select a hardware station, and then pair it with a device. | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowResetPassword` | Allow reset password | help: Select this to allow the employee who is assigned to the permission group to reset another employee's password by using a temporary password. | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_allowKitDisassembly` | Allow kit disassembly | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_manageDevice` | Manage device | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPositionPosPermission_allowUseSharedShift` | Allow use shared shift | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPositionPosPermission_allowManageSharedShift` | Allow manage shared shift | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowSaleOutsideAssortment` | Sell non-assorted products | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowCreateTransferOrder` | Allow create transfer order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowCreatePurchaseOrder` | Allow create purchase order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowConfirmPurchaseOrder` | Allow confirm purchase order | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowTaskManagement` | Allow task management | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowPostInventoryAdjustment` | Allow auto-post inventory adjustments | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowPostStockCounting` | Allow posting stock counts | No additional editability/default/range authority | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowAllRefundPaymMethods` | Allow using all payment methods for refund | help: When return policy allows manager override, this privilege allows the user to use all payment methods for refund. | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowSkipFiscalRegistration` | Allow skip fiscal registration | help: Select this to allow the employee who is assigned to the permission group to skip the fiscal registration. | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowSkipRegistrationOrMarkAsRegistered` | Allow skip registration or mark as registered | help: Select this to allow the employee who is assigned to the permission group to skip the fiscal registration or to mark events and transactions as registered. | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowPostponeFiscalRegistration` | Allow postpone | help: Select this to allow postponing of a fiscal registration. | | /Tab/Permissions/Children | Checkbox | `RetailPosPermissionGroup_AllowSkipHealthCheckError` | Allow skip health check error | help: Select this to allow the empolyee who is assigned to the permission group to continue process after health check error | | /Tab/Permissions/Children | Real | `RetailPosPermissionGroup_maxLineDiscountAmount` | Maximum line discount amount | No additional editability/default/range authority | | /Tab/Permissions/Children | Real | `RetailPosPermissionGroup_maximumDiscountPct` | Maximum line discount percentage | No additional editability/default/range authority | | /Tab/Permissions/Children | Real | `RetailPosPermissionGroup_maxTotalDiscountAmount` | Maximum total discount amount | No additional editability/default/range authority | | /Tab/Permissions/Children | Real | `RetailPosPermissionGroup_maxTotalDiscountPct` | Maximum total discount percentage | No additional editability/default/range authority | | /Tab/Permissions/Children | Real | `RetailPosPermissionGroup_maxLineReturnAmount` | Maximum line return amount | No additional editability/default/range authority | | /Tab/Permissions/Children | Real | `RetailPosPermissionGroup_maxTotalReturnAmount` | Maximum total return amount | No additional editability/default/range authority | | /Tab/Permissions/Children | Combobox | `RetailPosPermissionGroup_allowPriceOverride` | Allow price override | choices [{"Label": "Higher and lower", "Value": "0"}, {"Label": "Higher only", "Value": "1"}, {"Label": "Lower only", "Value": "2"}, {"Label": "None allowed", "Value": "3"}] | | /Tab/Permissions/Children | Combobox | `RetailPosPermissionGroup_AllowPrintingReceiptCopy` | Allow printing receipt copy | choices [{"Label": "Allow always", "Value": "0"}, {"Label": "Allow only once", "Value": "1"}, {"Label": "Allow only once, and only if HQ DB is available", "Value": "2"}, {"Label": "Never", "Value": "3"}] | | /Tab/Notifications/Children/Grid/Operations/Children | Integer | `RetailNotificationSubscriptions_DisplayOrder` | Display order | No additional editability/default/range authority | | /Tab/Notifications/Children/Grid/Operations/Children | Link | `RetailNotificationSubscriptions_DisplayOrder` | Display order | No additional editability/default/range authority | | /Tab/Notifications/Children/Grid/Operations/Children | Link | `RetailNotificationSubscriptions_Operation` | Operation | help: Unique ID for the record in the database | | /Tab/Notifications/Children/Grid/Operations/Children | ReferenceGroup | `RetailNotificationSubscriptions_Operation` | Operation | explicitly readonly; lookup-capable, not resolved/applied; help: Unique ID for the record in the database | | /Tab/Notifications/Children/Grid/Operations/Children/ReferenceGroup/RetailNotificationSubscriptions_Operation | Input | `RetailNotificationSubscriptions_Operation_OperationName` | Operation name | No additional editability/default/range authority | | /Tab/Notifications/Children/Grid/Operations/Children/ReferenceGroup/RetailNotificationSubscriptions_Operation | Link | `RetailNotificationSubscriptions_Operation_OperationName` | Operation name | No additional editability/default/range authority |  ## Specific continuation boundaries  No New/Save/role-worker-device assignment, limit policy or notification Add/operation lookup resolution. Parent empty, child operation wrapper readonly and metadata zeroes not defaults.  ## Actual New/Add header source continuation  The accepted menu `&mi=Display:RetailPosPermissionGroup` reaches actual `RetailPosPermissionGroup` / POS permission groups. The source below supplements every preserved earlier Read and supported Create/Update/Delete; it is not replay/testing of those Skills. Original frontmatter and runtime/readiness gates remain unchanged. Actual New/Add exposes data controls, not proof of persistence, permission, complete reference domains or an enabled runtime Create binding. A successful historical Save is not an authoring prerequisite. Existing data controls and current editability must be respected; omitted editability is unknown, while generic CommandButton IsEditable=false alone does not establish a disabled action. No readonly wrapper may be bypassed through a nested Input.  ### Caller inputs and actual data controls  Use the exact caller-approved target company/context, operation and unique identity; captured CCUS, zeroes, No/Yes and initial option selections are not policy defaults. Preserve omitted versus intentionally blank/null/false/zero. Require all explicitly mandatory header controls and any actually requested reference/advanced scope; do not make an unrelated child record a universal basic-header prerequisite. Unknown requiredness/length/range remains unknown, not optionality or an invented limit.  | Source input / observed setter | Actual type | Returned header contract | |---|---|---| | `@RetailPosPermissionGroup_PosPermissionGroupId1` → `RetailPosPermissionGroup_PosPermissionGroupId1` | Input | IsRequired=true; Editability not returned; honor actual native validation | | `@RetailPosPermissionGroup_name1` → `RetailPosPermissionGroup_name1` | Input | Requiredness not returned; Editability not returned; honor actual native validation |  The table is an omission-aware source map, not a request to populate every field or a compiler/public-write permission grant. Resolve references by their actual native route, not internal-ID substitution or a name written into a readonly wrapper. Optional omission is not an implicit blank; current requiredness/validation never permits Save with an unresolved mandatory input.  ### Subject-specific New/Add procedure  - 1. Actual New required RetailPosPermissionGroup_PosPermissionGroupId1 and optional RetailPosPermissionGroup_name1; preserve exact39 permission flags, six Real amount/percentage limits and two distinct four-option Combobox domains from actual Permissions source. - 2. Basic unassigned group HEADER Create maps unique caller ID/optional description, Save/Refresh and same ID-description readback. Explicitly requested permission/limit edits have exact field mappings but remain security-sensitive caller decisions, never a captured39No/0 limit/manager-default template or automatic grant. - 3. Price override Higherandlower0/Higher1/Lower2/None3 differs from receipt copies Always0/Once1/OnceandHQDB2/Never3; no boolean collapse, currency/range or effective-access proof. No permissions were toggled, group assigned to staff/position, password reset, fiscal bypass, sale/refund, stock post or operational function executed. - 4. Actual New Notifications tab has Operations child DisplayOrder Integer and readonly lookup-backed Operation reference with child OperationName. AddNotificationsButton uninvoked; no subscription assignment/default0 order or operation-ID inference. Keep header authoring distinct from assignment/effective runtime/security policy.  ### Create the unassigned POS permission-group header  Operation key: `source:d6689987c56815v0:create-basic-header`  Expected result: One exact caller-named basic header/POS text row, independently resolved after a separately permitted Save and compared against EVERY explicitly supplied value. This does not certify advanced children, application, effective access, usable downstream behavior or deployment.  - 1. Obtain explicit company/context and exact approved identity, plus caller assignments for the observed control map above. For explicitly requested Active or permission choices obtain that actual choice; never copy the captured state or force a blanket inactive/all-No policy. Validate the exact sparse enum domain and input type, preserving zero/false when genuinely requested and valid. - 2. On accepted menu `&mi=Display:RetailPosPermissionGroup`, use actual grid `Grid` and complete exact identity columns `RetailPosPermissionGroup_PosPermissionGroupId` for the before-image/collision check. Match the complete requested context and traverse necessary filtered pages. An unkeyed/zero-visible/paginated buffer is not global absence. Do not select the first row, overwrite an existing identity or allocate/generate a replacement key silently. - 3. Invoke observed `SystemDefinedNewButton` on actual `RetailPosPermissionGroup`. Confirm this New-state control slice; a later Revert shape does not replace these setter observations or prove cleanup. - 4. Enter the explicitly approved header inputs ONLY through the exact controls in the table, using their declared types/options and actual containing tab. Reuse the retained Read and subject-specific source above for tab/context boundaries. Readonly derived fields remain observational; never treat a Grid column as an Input or resolve a lookup by an invented internal ID. - 5. Compare the exact named header/POS input values before commit and surface validation. For requested reference/child/advanced cases retain their specific domain/selection holds; for a basic header do not invent mandatory member lines, designer content, ranges, notifications, permissions, schema tables or prior successful Save evidence. No silent optional-field removal, reference substitution or policy defaults. - 6. Under separate exact write authority and a reviewed runtime form contract, use the observed `SystemDefinedSaveButton`/native Save contract ONCE. Do not dispatch while any actual mandatory input/reference or authority is unresolved. Report native errors and uncertain effects explicitly; do not infer success from the click or blindly retry. Authoring this procedure itself grants no live-write approval. - 7. Refresh or close/reopen the accepted menu, independently resolve the SAME exact `RetailPosPermissionGroup_PosPermissionGroupId` identity/context in `Grid`, then compare EVERY requested table assignment using the corresponding reselected header controls and observed comparison columns `RetailPosPermissionGroup_PosPermissionGroupId`, `RetailPosPermissionGroup_name`. Omitted fields are not expected blank; all requested false/zero/text/enum values require their own comparison. A transient New buffer is not persisted readback. - 8. Report only the bounded header/POS translation result separately from child membership, reference application, runtime/effective access, activation, distribution, jobs, payments or printing. Preserve the subject-specific continuation constraints above. No guaranteed persistence or business outcome follows from static metadata or the source capture.  ### Separate permission/limit source map  The unassigned basic header above does not grant or prescribe these security-sensitive settings. Each requested change needs its own explicit approved policy and exact comparison; captured values are never a template. Staff/position assignment, effective access, fiscal bypass and Notifications/operation references remain separate.  | Exact control | Type | Observed label/domain | |---|---|---| | `RetailPosPermissionGroup_managerPrivileges` | Checkbox | Manager privileges | | `RetailPosPermissionGroup_AllowBlindClose` | Checkbox | Allow blind close | | `RetailPosPermissionGroup_AllowCloseShift` | Checkbox | Allow close shift | | `RetailPosPermissionGroup_allowXReportPrinting` | Checkbox | Allow X-report printing | | `RetailPosPermissionGroup_AllowZReportPrinting` | Checkbox | Allow Z-report printing | | `RetailPosPermissionGroup_allowTenderDeclaration` | Checkbox | Allow tender declaration | | `RetailPosPermissionGroup_allowFloatingTenderDeclaration` | Checkbox | Allow floating declaration | | `RetailPosPermissionGroup_allowTransactionSuspension` | Checkbox | Allow transaction suspension | | `RetailPosPermissionGroup_allowTransactionVoiding` | Checkbox | Allow transaction voiding | | `RetailPosPermissionGroup_allowChangeNoVoid` | Checkbox | Allow change, no void | | `RetailPosPermissionGroup_allowOpenDrawerOnly` | Checkbox | Open drawer without sale | | `RetailPosPermissionGroup_viewTimeClockEntries` | Checkbox | View time clock entries | | `RetailPosPermissionGroup_allowMultipleLogins` | Checkbox | Allow multiple logons | | `RetailPosPermissionGroup_allowMultipleShiftLogon` | Checkbox | Allow multiple shift logon | | `RetailPosPermissionGroup_allowSalesTaxChange` | Checkbox | Allow sales tax change | | `RetailPosPermissionGroup_allowCreateOrder` | Checkbox | Allow create order | | `RetailPosPermissionGroup_allowEditOrder` | Checkbox | Allow edit order | | `RetailPosPermissionGroup_allowRetrieveOrder` | Checkbox | Allow retrieve order | | `RetailPosPermissionGroup_AllowAcceptOrder` | Checkbox | Allow accept order | | `RetailPosPermissionGroup_AllowRejectOrder` | Checkbox | Allow reject order | | `RetailPosPermissionGroup_AllowPasswordChange` | Checkbox | Allow password change | | `RetailPosPermissionGroup_allowChangePeripheralStation` | Checkbox | Allow change peripheral station | | `RetailPosPermissionGroup_AllowResetPassword` | Checkbox | Allow reset password | | `RetailPosPermissionGroup_allowKitDisassembly` | Checkbox | Allow kit disassembly | | `RetailPosPermissionGroup_manageDevice` | Checkbox | Manage device | | `RetailPositionPosPermission_allowUseSharedShift` | Checkbox | Allow use shared shift | | `RetailPositionPosPermission_allowManageSharedShift` | Checkbox | Allow manage shared shift | | `RetailPosPermissionGroup_AllowSaleOutsideAssortment` | Checkbox | Sell non-assorted products | | `RetailPosPermissionGroup_AllowCreateTransferOrder` | Checkbox | Allow create transfer order | | `RetailPosPermissionGroup_AllowCreatePurchaseOrder` | Checkbox | Allow create purchase order | | `RetailPosPermissionGroup_AllowConfirmPurchaseOrder` | Checkbox | Allow confirm purchase order | | `RetailPosPermissionGroup_AllowTaskManagement` | Checkbox | Allow task management | | `RetailPosPermissionGroup_AllowPostInventoryAdjustment` | Checkbox | Allow auto-post inventory adjustments | | `RetailPosPermissionGroup_AllowPostStockCounting` | Checkbox | Allow posting stock counts | | `RetailPosPermissionGroup_AllowAllRefundPaymMethods` | Checkbox | Allow using all payment methods for refund | | `RetailPosPermissionGroup_AllowSkipFiscalRegistration` | Checkbox | Allow skip fiscal registration | | `RetailPosPermissionGroup_AllowSkipRegistrationOrMarkAsRegistered` | Checkbox | Allow skip registration or mark as registered | | `RetailPosPermissionGroup_AllowPostponeFiscalRegistration` | Checkbox | Allow postpone | | `RetailPosPermissionGroup_AllowSkipHealthCheckError` | Checkbox | Allow skip health check error | | `RetailPosPermissionGroup_maxLineDiscountAmount` | Real | Maximum line discount amount | | `RetailPosPermissionGroup_maximumDiscountPct` | Real | Maximum line discount percentage | | `RetailPosPermissionGroup_maxTotalDiscountAmount` | Real | Maximum total discount amount | | `RetailPosPermissionGroup_maxTotalDiscountPct` | Real | Maximum total discount percentage | | `RetailPosPermissionGroup_maxLineReturnAmount` | Real | Maximum line return amount | | `RetailPosPermissionGroup_maxTotalReturnAmount` | Real | Maximum total return amount | | `RetailPosPermissionGroup_allowPriceOverride` | Combobox | Allow price override: Higher and lower=0; Higher only=1; Lower only=2; None allowed=3 | | `RetailPosPermissionGroup_AllowPrintingReceiptCopy` | Combobox | Allow printing receipt copy: Allow always=0; Allow only once=1; Allow only once, and only if HQ DB is available=2; Never=3 |  ## NH20 source and runtime boundary  These are fresh source-authoring New/Add continuations, not old Read replay or generated-Skill evaluation. New/Revert/Close responses contain no entered values, Save, Delete, lookup selection, assignments or job/business execution. Empty/unkeyed rows and HasNext flags do not prove global absence, cleanup or number release. Existing runtime metadata/form-compilation/native-approval gates and proper BPC definition ownership remain separate and unchanged; this packet admits no BPC rows, graph edge or whole/runtime readiness.

### Configure tenant restrictions for Copilot Chat in the Microsoft Entra admin center (99.25.010.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/external-id/tenant-restrictions-v2
https://learn.microsoft.com/copilot/manage-copilot-chat

Administrators configure tenant restrictions v2 in the Microsoft Entra admin center to control whether users can sign in with personal Microsoft accounts or other external accounts on organization networks and devices. Using tenant restrictions instead of blocking Copilot URLs keeps copilot.cloud.microsoft reachable while users sign in to Copilot Chat with their work accounts.

### Restrict access to Copilot Chat in the Microsoft 365 admin center (99.25.010.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/copilot/manage-copilot-chat
https://learn.microsoft.com/copilot/manage

Administrators restrict Copilot Chat by unpinning it, limiting the Copilot app to specific users or groups, or blocking it through Integrated apps in the Microsoft 365 admin center. Blocked users can't use Copilot Chat in the Copilot app, Teams, Outlook, or on the web, and can see a link to the company policy.

### Remediate site oversharing for Microsoft 365 Copilot in the SharePoint admin center (99.25.010.800)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-secure-governed-data-foundation-microsoft-365-copilot

Administrators run SharePoint Advanced Management site access reviews for high-risk sites, apply Restricted Access Control to business-critical sites, and restrict company-wide sharing groups and Anyone links. These steps remove excessive access so that Microsoft 365 Copilot only works with content that users should see.

### Configure agent sharing limits for Copilot Studio in the Power Platform admin center (99.25.010.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/power-platform/admin/managed-environment-sharing-limits

Administrators set agent sharing rules for managed environments in the Power Platform admin center to control whether makers can share Copilot Studio agents as editors or viewers, block sharing with security groups, and cap the number of viewers per agent. They can also show makers custom governance messages when sharing is blocked.

### Control maker access for Copilot Studio in the Power Platform admin center (99.25.010.910)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/troubleshoot/power-platform/copilot-studio/licensing/authors-access

Administrators limit who can build Copilot Studio agents by combining the Copilot Studio authors tenant setting with environment security groups and Dataverse security roles in the Power Platform admin center. Using these controls together keeps agent creation and editing in governed environments limited to approved makers.

### Assign Copilot security roles for Dynamics 365 Finance in the Power Platform admin center (99.25.010.920)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/enable-copilot-in-finance

Administrators assign the Finance and Operations AI security role in the Dataverse environment linked to Dynamics 365 Finance to the users or teams who need Copilot. The role gives them access to the Copilot features delivered by the Copilot in Microsoft Dynamics 365 Finance app.

### Assign Copilot privileges for Dynamics 365 Customer Service in the Power Platform admin center (99.25.010.930)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-copilot-features

Administrators add the required Copilot table privileges and the prvIntelligenceUsage privilege to custom security roles in the Power Platform admin center. Service representatives with custom roles can then use Copilot features in Dynamics 365 Customer Service, which are otherwise available only to the Customer Service Representative role.

## Review audit logs (99.25.020.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales; Microsoft Purview
- Functional area: Business process catalog > Administer to operate

### Review voucher audit logs (99.25.020.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > Security management

### Review database logs (99.25.020.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Review activity logging (99.25.020.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Review audit logging (99.25.020.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Print user log (99.25.020.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Print security role assignments (99.25.020.600)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Review audit logs for Microsoft 365 Copilot interactions in the Microsoft Purview portal (99.25.020.700)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/audit-copilot

Compliance and security teams search the audit log in the Microsoft Purview portal for Copilot interaction records. Each record shows who used Copilot or Copilot Cowork, when and where, the files and sites accessed with their sensitivity labels, any policy that blocked access, and the plugins used.

### Search the audit log in Microsoft Purview Audit (99.25.020.710)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/audit-search

Compliance and security administrators search the unified audit log in Microsoft Purview Audit for user and admin activities across Microsoft 365 services, filter the results by date, user, and activity, and export them to support investigations and compliance reviews.

## Enable and configure audit logs (99.25.030.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Finance; Azure; Other; Power Apps; Microsoft Purview
- Functional area: Business process catalog > Administer to operate

### Enable activity logging in the Dataverse in Microsoft Dataverse (99.25.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > Security management

### Enable database logging in Finance and Operations apps (99.25.030.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

#### Enable database logging on the Database log setup page (99.25.030.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Database log > Database log setup
- Menu item: SysDatabaseLogSetup
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/finance/localizations/china/user-operation-log-china-working-rule

On the Database log setup page, perform the work that backs "Enable database logging in Finance and Operations apps".

Test cases:

- `99.25.030.200.100.100` Create a Database log setup record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.25.030.200.100.200` View a Database log setup record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.25.030.200.100.400` Delete a Database log setup record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure database log parameters in Finance and Operations apps (99.25.030.200.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Database log > Database log parameters
- Menu item: DatabaseLogParameters
- Functional area: Functional areas > Information technology > Applications > Security management

An authorized system administrator reviews or changes Track all values for array fields according to the approved audit-depth and log-volume policy. This singleton parameter controls whether database logging captures every value of indexed fields. Keep its boolean choice separate from selecting tables and fields in Database log setup, and verify the saved setting without generating test transactions or changing logging rules.

Test cases:

- `99.25.030.200.200.100` View array-field logging depth — Read Track all values for array fields on the singleton Database log parameters page and compare the actual boolean with the approved expected value when supplied. Preserve false as a value. Do not Save, change logging rules or infer that an audit trail has been generated.
- `99.25.030.200.200.200` Update array-field logging depth — With approval from the audit/control owner for the environment and @trackAllArrayValues, update only the singleton array-field logging checkbox. Capture its prior boolean, Save once, close and reopen the same page to verify the saved choice. Stop if the exact control is not editable or validation fails; do not switch transport, replay an uncertain Save or modify table/field logging rules.

### Enable audit log in the Dataverse in Microsoft Dataverse (99.25.030.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > Security management

### Configure audit logging for Azure Logic Apps in Microsoft Azure (99.25.030.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management

### Configure audit logging for third-party applications (99.25.030.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management

### Enable audit logging for Microsoft 365 Copilot in the Microsoft Purview portal (99.25.030.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/audit-log-enable-disable
https://learn.microsoft.com/purview/audit-copilot
https://learn.microsoft.com/microsoft-365/copilot/copilot-setup-assign-licenses

Administrators confirm that auditing is turned on in the Microsoft Purview portal so that Microsoft 365 Copilot and Copilot Cowork interactions are recorded automatically in the audit log. They also set audit log retention policies to keep these records for as long as compliance requirements demand.

## Onboard new users (99.25.040.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Azure; Commerce; Customer Service; Human Resources; Power Apps; Project Operations; Sales; Teams
- Functional area: Business process catalog > Administer to operate

### Set up a user by using teams of users in the Dataverse in Microsoft Teams (99.25.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up a named user in the Dataverse in Microsoft Dataverse (99.25.040.150)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > Security management

### Add users to Azure Active Directory user groups for automatic user creation in Microsoft Azure (99.25.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up a named user for Finance and Operations apps (99.25.040.250)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

#### System administration > Users > Users (99.25.040.250.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Information technology > Applications > Security management

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `99.25.040.250.100.100` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-users version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Users in Finance." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56792v0" microsoftId: "d6689987c56792v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Finance"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c56792v0", "System administration > Users > Users"] ---  # System administration > Users > Users  ## Description  Users define the internal and external identities that may sign in to Finance and Operations apps and connect each identity to the appropriate person, organization context, preferences, and access lifecycle. Administrators use the page to create, review, enable, disable, and maintain user records before or alongside role assignment.  Establish a unique user identity that matches the approved Microsoft Entra account, associate the correct person where applicable, and maintain user settings such as default company, language, time zone, start page, and workflow email behavior according to organizational policy. Coordinate user creation with approved requests, external invitations, role assignment, legal-entity scope, licensing, and joiner-mover-leaver controls. Avoid duplicate or shared identities.  The user record is consumed at sign-in and provides the identity context for security roles, workflows, personalization, and business transactions. Validate with the intended identity, confirming sign-in, person association, default experience, authorized companies, workflow notifications, and least-privilege access. Disable access promptly when no longer required and retain or delete records only under approved audit and retention rules. The exact page is restricted in the cached inspection, so authorized security-administrator evidence should support final implementation approval.  ## Used by business processes  ## Source qualification  Detailed typed-source alternatives below supplement the preserved business scope. Existing metadata gates and any separately grounded UI procedures remain unchanged; entity fields are not UI controls or transport permission.  ## Execution contract  Menu path: `System administration > Users > Users (Security user role association)` Menu item: `&mi=Display:SysUserInfoPage` Target data entity: `Security user role association, User information, User to person relationship`  ## Typed entity source alternative  Exact discovered entity set `SystemUsers` / AOT `SystemUserEntity`. Accepted catalog menu `&mi=Display:SysUserInfoPage` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Finance` - Configuration keys MS BPC: `SysAdmin` - Feature management keys MS BPC: `ScaleUnitDisabledOrIsHubToggle`  This root is global. Its complete key is `UserID`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `UserID` / `@UserID` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=20 | complete primary key | | `UserName` / `@UserName` | Type="String"; IsRequired=true; MaxLength=81 | explicit requested assignment/comparison | | `NetworkDomain` / `@NetworkDomain` | Type="String"; IsRequired=true; MaxLength=255 | explicit requested assignment/comparison | | `UserInfo_language` / `@UserInfo_language` | Type="String"; IsRequired=true; MaxLength=7 | explicit requested assignment/comparison | | `Helplanguage` / `@Helplanguage` | Type="String"; IsRequired=true; MaxLength=7 | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56792v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `UserID`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `SystemUsers` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `UserID`, `UserName`, `Company`, `NetworkDomain`, `UserInfo_language`, `Helplanguage`, `Language`, `AccountType`, `PreferredCalendar` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read only the caller-authorized exact global UserID<=20; Company<=4 is a FIELD, not dataAreaId/primary-key scope. This is independent static metadata for accepted SysUserInfoPage, NOT an alternate route into restricted SysSecConfiguration or segregation-of-duties forms. - 2. Explicit required source fields are UserID readonly-update/editable-create, UserName<=81, NetworkDomain/provider<=255, UserInfo_language<=7 and Helplanguage<=7. Language<=7 is a distinct field and cannot replace either required language. - 3. AccountType ADUser0/ADGroup1/ClaimsUser2/ClaimsGroup3 and PreferredCalendar Gregorian0/Hijri1/UmAlQura2 are exact enums, not default identity provisioning choices. - 4. Enabled, ExternalUser and UserInfo_defaultPartition use EnumType boolean without a returned boolean map. ExternalUser is readonly-update/editable-create; do not erase this distinction or substitute NoYes0/1. No enabling, disabling or account-type conversion is part of this source. - 5. Exclude SecurityIdentifier, SqmGUID, UserObjectId, email/alias/person names, export paths and telemetry material from generic reads. Do not grant roles, link persons, import AAD identities, change provider/security policy or reset credentials.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56792v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `UserID`, `UserName`, `NetworkDomain`, `UserInfo_language`, `Helplanguage`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Public identity/provider provisioning policy, missing boolean domain, person linkage and role-association contracts remain unverified. No role/segregation metadata or records were accessed.  Use the fresh exact identity/key/company/projection contract and field validation in case 99.25.040.250.100.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `99.25.040.250.100.110` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-users version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Users in Finance." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56792v0" microsoftId: "d6689987c56792v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Finance"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c56792v0", "System administration > Users > Users"] ---  # System administration > Users > Users  ## Description  Users define the internal and external identities that may sign in to Finance and Operations apps and connect each identity to the appropriate person, organization context, preferences, and access lifecycle. Administrators use the page to create, review, enable, disable, and maintain user records before or alongside role assignment.  Establish a unique user identity that matches the approved Microsoft Entra account, associate the correct person where applicable, and maintain user settings such as default company, language, time zone, start page, and workflow email behavior according to organizational policy. Coordinate user creation with approved requests, external invitations, role assignment, legal-entity scope, licensing, and joiner-mover-leaver controls. Avoid duplicate or shared identities.  The user record is consumed at sign-in and provides the identity context for security roles, workflows, personalization, and business transactions. Validate with the intended identity, confirming sign-in, person association, default experience, authorized companies, workflow notifications, and least-privilege access. Disable access promptly when no longer required and retain or delete records only under approved audit and retention rules. The exact page is restricted in the cached inspection, so authorized security-administrator evidence should support final implementation approval.  ## Used by business processes  ## Source qualification  Detailed typed-source alternatives below supplement the preserved business scope. Existing metadata gates and any separately grounded UI procedures remain unchanged; entity fields are not UI controls or transport permission.  ## Execution contract  Menu path: `System administration > Users > Users (Security user role association)` Menu item: `&mi=Display:SysUserInfoPage` Target data entity: `Security user role association, User information, User to person relationship`  ## Typed entity source alternative  Exact discovered entity set `SystemUsers` / AOT `SystemUserEntity`. Accepted catalog menu `&mi=Display:SysUserInfoPage` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Finance` - Configuration keys MS BPC: `SysAdmin` - Feature management keys MS BPC: `ScaleUnitDisabledOrIsHubToggle`  This root is global. Its complete key is `UserID`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `UserID` / `@UserID` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=20 | complete primary key | | `UserName` / `@UserName` | Type="String"; IsRequired=true; MaxLength=81 | explicit requested assignment/comparison | | `NetworkDomain` / `@NetworkDomain` | Type="String"; IsRequired=true; MaxLength=255 | explicit requested assignment/comparison | | `UserInfo_language` / `@UserInfo_language` | Type="String"; IsRequired=true; MaxLength=7 | explicit requested assignment/comparison | | `Helplanguage` / `@Helplanguage` | Type="String"; IsRequired=true; MaxLength=7 | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c56792v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `UserID`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `SystemUsers` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `UserID`, `UserName`, `Company`, `NetworkDomain`, `UserInfo_language`, `Helplanguage`, `Language`, `AccountType`, `PreferredCalendar` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read only the caller-authorized exact global UserID<=20; Company<=4 is a FIELD, not dataAreaId/primary-key scope. This is independent static metadata for accepted SysUserInfoPage, NOT an alternate route into restricted SysSecConfiguration or segregation-of-duties forms. - 2. Explicit required source fields are UserID readonly-update/editable-create, UserName<=81, NetworkDomain/provider<=255, UserInfo_language<=7 and Helplanguage<=7. Language<=7 is a distinct field and cannot replace either required language. - 3. AccountType ADUser0/ADGroup1/ClaimsUser2/ClaimsGroup3 and PreferredCalendar Gregorian0/Hijri1/UmAlQura2 are exact enums, not default identity provisioning choices. - 4. Enabled, ExternalUser and UserInfo_defaultPartition use EnumType boolean without a returned boolean map. ExternalUser is readonly-update/editable-create; do not erase this distinction or substitute NoYes0/1. No enabling, disabling or account-type conversion is part of this source. - 5. Exclude SecurityIdentifier, SqmGUID, UserObjectId, email/alias/person names, export paths and telemetry material from generic reads. Do not grant roles, link persons, import AAD identities, change provider/security policy or reset credentials.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c56792v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `UserID`, `UserName`, `NetworkDomain`, `UserInfo_language`, `Helplanguage`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  Public identity/provider provisioning policy, missing boolean domain, person linkage and role-association contracts remain unverified. No role/segregation metadata or records were accessed.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "SystemUsers", "entityName": "SystemUser", "aotName": "SystemUserEntity", "rootTableIsGlobal": true, "rootTableIdIsNotBusinessIdentity": 65531, "observedCompany": "CCUS", "requiredFields": [ "UserID", "NetworkDomain", "UserInfo_language", "Helplanguage", "UserName" ], "missingEnumDomains": [ "boolean" ], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "UserID" ], "keyTypes": { "UserID": { "Type": "String", "Label": "ID", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 20 } }, "exactIdentityBindings": { "companyIdParameterFromInput": null, "nonCompanyPredicates": [ { "field": "UserID", "input": "@UserID", "constraintSource": "fieldContract.fields.UserID.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "UserID", "UserName", "NetworkDomain", "UserInfo_language", "Helplanguage" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.UserID AS [UserID], e.UserName AS [UserName], e.NetworkDomain AS [NetworkDomain], e.UserInfo_language AS [UserInfo_language], e.Helplanguage AS [Helplanguage] FROM SystemUsers e WHERE e.UserID = @UserID", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Global identity: no synthetic dataAreaId key; captured CCUS is metadata-session context only.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit UserID, required NetworkDomain, UserInfo_language, Helplanguage and UserName.", "Dedicated identity/security authority and current public transport proof, exact requested settings and before-image.", "No password/token/credential values; no enabling, account provisioning, role/membership or administrator changes inferred.", "EnumType boolean has no returned values; do not invent ordinal mapping. Preparation is not user creation." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "UserID", "NetworkDomain", "UserInfo_language", "Helplanguage", "UserName" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "UserID" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Maintain assign users to role in Dynamics 365 Finance (99.25.040.250.910)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Security > Assign users to roles
- Menu item: SysSecRolesEditUsers
- Functional area: Functional areas > Information technology > Applications > Security management

Maintain assign users to role in Dynamics 365 Finance is performed by the administrators responsible for Assign users to roles when the business needs to review or maintain this surface. Open System administration > Security > Assign users to roles from the home page. Relevant captured information includes Assignment mode. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Assignment mode is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Assignment mode values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `99.25.040.250.910.100` Update assign users to role — Start at the Dynamics 365 home page with access to System administration > Security > Assign users to roles. Use an authorized test context and project-supplied values when a record is required. Objective: Update assign users to role. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.250.910.200` View assign users to role — Start at the Dynamics 365 home page with access to System administration > Security > Assign users to roles. Use an authorized test context and project-supplied values when a record is required. Objective: View assign users to role. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.250.910.300` Run automatic role assignment — Start at the Dynamics 365 home page with access to System administration > Security > Assign users to roles. Use an authorized test context and project-supplied values when a record is required. Objective: Run automatic role assignment. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.250.910.400` Add rule — Start at the Dynamics 365 home page with access to System administration > Security > Assign users to roles. Use an authorized test context and project-supplied values when a record is required. Objective: Add rule. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.250.910.500` Manually assign / exclude users — Start at the Dynamics 365 home page with access to System administration > Security > Assign users to roles. Use an authorized test context and project-supplied values when a record is required. Objective: Manually assign / exclude users. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.250.910.600` Assign organizations — Start at the Dynamics 365 home page with access to System administration > Security > Assign users to roles. Use an authorized test context and project-supplied values when a record is required. Objective: Assign organizations. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.250.910.700` Remove — Start at the Dynamics 365 home page with access to System administration > Security > Assign users to roles. Use an authorized test context and project-supplied values when a record is required. Objective: Remove. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

#### Create and configure user request in Dynamics 365 Finance (99.25.040.250.920)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Users > User requests
- Menu item: UserRequestListPage
- Functional area: Functional areas > Information technology > Applications > Security management

Create and configure user request in Dynamics 365 Finance is performed by the administrators responsible for User requests when the business needs to review or maintain this surface. Open System administration > Users > User requests from the home page. Relevant captured information includes Organization, Person, Request ID, Status. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Organization, Person, Request ID, Status is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Organization, Person, Request ID, Status values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `99.25.040.250.920.100` View user request — Start at the Dynamics 365 home page with access to System administration > Users > User requests. Use an authorized test context and project-supplied values when a record is required. Objective: View user request. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.250.920.200` Delete user request — Start at the Dynamics 365 home page with access to System administration > Users > User requests. Use an authorized test context and project-supplied values when a record is required. Objective: Delete user request. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Set up users by using Azure Active Directory for finance and operations apps (99.25.040.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Restrict access by legal entity for users in finance and operations apps (99.25.040.350)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up a mobile device user for Dynamics 365 Supply Chain Management (99.25.040.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up retail point of sale device users for Dynamics 365 Commerce (99.25.040.450)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > Store management

### Set up external users for the vendor collaboration portal (99.25.040.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

#### Create and configure user request in Dynamics 365 Finance (99.25.040.500.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Menu path: System administration > Users > User requests
- Menu item: UserRequestListPage
- Functional area: Functional areas > Information technology > Applications > Security management

Create and configure user request in Dynamics 365 Finance is performed by the administrators responsible for User requests when the business needs to review or maintain this surface. Open System administration > Users > User requests from the home page. Relevant captured information includes Organization, Person, Request ID, Status. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Organization, Person, Request ID, Status is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Organization, Person, Request ID, Status values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `99.25.040.500.910.100` View user request — Start at the Dynamics 365 home page with access to System administration > Users > User requests. Use an authorized test context and project-supplied values when a record is required. Objective: View user request. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.040.500.910.200` Delete user request — Start at the Dynamics 365 home page with access to System administration > Users > User requests. Use an authorized test context and project-supplied values when a record is required. Objective: Delete user request. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Set up an Azure Active Group for access to Finance and Operations apps (99.25.040.550)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up access for an application integration to Finance and Operations apps (99.25.040.600)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

#### Create and review Key Vault parameters in Dynamics 365 Finance (99.25.040.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Key vault parameters
- Menu item: &mi=Display:KeyVaultParameters
- Functional area: Functional areas > Information technology > Applications > Security management

Create a Key Vault parameter record only with the two exact captured required fields and review the exact General and Secrets labels. During discovery, ask which Key Vault URL, client, general record, and secret row are expected; do not infer certificate validation or secret retrieval outcomes. During discovery, ask how Key Vault URL, Key Vault client, and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Key Vault URL, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.25.040.600.100.100` Create a Key Vault parameter record — Test type: Create. Use only the captured New, Key Vault URL, Key Vault client, and Save controls.
- `99.25.040.600.100.200` View Key Vault parameter and secret details — Test type: Read. Review only exact cached-profile labels on General and Secrets.

### Set up access for Power Pages Portal users to access Finance and Operations apps data (99.25.040.650)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

## Manage data security (99.25.050.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Azure; Customer Service; Other; Sales; Microsoft 365 Copilot; Microsoft Purview; SharePoint
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-introduction

Data security owners define how information is accessed, used and retained within the solution. They consider the sensitivity of the data and the purpose for which people or connected services need it. Access boundaries and retention responsibilities are coordinated with operational and compliance owners. The outcome is a controlled data-protection approach rather than an unrestricted right to view customer information.

### Record and retain regulated conversations in Dynamics 365 Contact Center (99.25.050.010)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/agent-sensitive-data-masking
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-screen-recording
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/mask-data-in-screen-recording
https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/download-call-recordings-bulk
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/data-masking-settings
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/download-email-chat-transcripts
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-transcripts-messaging-channels
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/relevance-search-chat-transcript
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-configure-transcripts
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-delete-calls
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-search-transcipts
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-call-recordings-transcripts

In Dynamics 365 Contact Center, data and compliance owners define the recording and retention approach applicable to regulated conversations. They consider permitted use and access to retained information rather than treating recording capability as compliance approval. The outcome is a controlled data-protection approach rather than an unrestricted right to view customer information.

#### Review the recording and transcription settings of a voice channel in Dynamics 365 Contact Center (99.25.050.010.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-configure-transcripts

A contact center administrator reviews recording and transcription policy when voice conversations need a controlled capture experience. In Dynamics 365 Contact Center, the voice settings include enabled status and operating mode for recording and transcription. Recording mode distinguishes no recording, manual operation, and automatic operation. Consent requests, representative recording controls, stop-on-hold choices, and caller notifications describe further parts of the policy. The administrator considers these settings together rather than assuming that enabling recording settles consent or sensitive-content handling. Recording and transcription are related but separate choices. A conflict between intended policy and the configured mode should be referred to the compliance and service owners. The outcome informs the separate work of validating caller notices, representative handling, access, and retention. Questions to ask include when conversations may be captured, who decides how sensitive information and hold periods are handled, and what callers and representatives need to understand about the selected mode. Listen for indicators such as automatic recording with unclear consent responsibility, inconsistent transcription decisions, and policy assumptions that are not reflected in the available controls.

Test cases:

- `99.25.050.010.010.010` View the recording and transcription settings of a voice channel in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing voice channel is required.
- `99.25.050.010.010.020` Change the recording mode of a voice channel in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A disposable voice channel and a separate write approval are required; do not change the live channel.

#### Review the recording and transcript of a closed voice conversation in Dynamics 365 Contact Center (99.25.050.010.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-configure-transcripts

An authorized service or compliance reviewer examines the retained recording and transcript after a voice conversation has closed. In Dynamics 365 Contact Center, the recording information identifies the conversation and associated media. Transcript information provides a separate relationship to the conversation and its voice transcript content. Both include indicators for redaction being enabled, redaction being applied, and whether an original is stored. The reviewer distinguishes the intent to redact from an indication that redaction has actually been applied. Audio and transcript context should be considered together rather than assumed to have identical availability. A missing relationship or unclear treatment of the original needs follow-up with the responsible data owner. The outcome supports a controlled review of the retained interaction without itself changing redaction or retention settings. Questions to ask include who may review the audio and transcript, what justifies retaining an original alongside protected content, and how gaps between the two are investigated. Listen for indicators such as recordings without a matching transcript, redaction expected but not indicated as applied, and uncertainty about who can access original content.

Test cases:

- `99.25.050.010.020.010` View the recording and redaction flags of a closed conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A closed voice conversation with a recording is required.
- `99.25.050.010.020.020` View the transcript record of a closed voice conversation in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A closed voice conversation with a transcript is required.

#### Review retention and audit coverage for conversation data in Dynamics 365 Contact Center (99.25.050.010.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/data-masking-settings

A compliance owner reviews retention and audit arrangements when conversation information needs a defined storage and accountability policy. For Dynamics 365 Contact Center data in Dataverse, the retention context identifies the affected information, retention type, recurrence, and next run. Archival and deletion are different outcomes and need separate business decisions. The conversation-record context also includes a lifetime setting that needs to be understood alongside the wider retention arrangement. The owner considers which conversation materials must remain available and which should be removed under the applicable policy. Audit coverage is a separate question from whether data remains stored. Missing rules or unclear approval for deletion should be referred to the accountable compliance and platform owners. The outcome is an agreed follow-up for retention scope and access accountability rather than an assumption that a schedule proves successful disposal. Questions to ask include what justifies the retention period for each conversation material, who authorizes deletion, and how access to recordings is reviewed later. Listen for indicators such as indefinite storage with no owner, recording rules that omit transcripts, and confidence in auditing without an agreed way to inspect access history.

Test cases:

- `99.25.050.010.030.010` View the retention configuration that applies to conversation tables in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing retention configuration for a conversation table is required.

### Manage data security in finance and operations apps (99.25.050.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

#### Create and configure case category type security in Dynamics 365 Supply Chain Management (99.25.050.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Cases > Case category type security
- Menu item: CaseCategoryTypeSecurity
- Functional area: Functional areas > Information technology > Applications > Security management

Use the captured Case category type security setup surface to configure setup data for Manage data security in finance and operations apps.

Test cases:

- `99.25.050.100.310.100` View case category type security — Validate view case category type security using the profiled setup surface.
- `99.25.050.100.310.200` Revert — Validate revert using the profiled setup surface.
- `99.25.050.100.310.300` Always open for editing — Validate always open for editing using the profiled setup surface.
- `99.25.050.100.310.400` Security diagnostics — Validate security diagnostics using the profiled setup surface.
- `99.25.050.100.310.500` Create a custom alert — Validate create a custom alert using the profiled setup surface.

#### Create and configure user group in Dynamics 365 Finance (99.25.050.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Users > User groups (User group user list)
- Menu item: SysUserGroupInfo
- Functional area: Functional areas > Information technology > Applications > Security management

Create and configure user group in Dynamics 365 Finance is performed by the administrators responsible for User groups (User group user list) when the business needs to review or maintain this surface. Open System administration > Users > User groups (User group user list) from the home page. Relevant captured information includes Group, User group name. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Group, User group name is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Group, User group name values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `99.25.050.100.910.100` View user group — ### Read the requested user group  Required inputs: - `@groupId`: nonempty exact Group identifier. - `@expectedName`: optional string; omission means return observed name.  Expected result: An exact group header and its displayed name are returned without changing membership or security.  - 1. Open System administration > Users > User groups (User group user list), menu SysUserGroupInfo, in the intended environment. - 2. Find the row whose Group equals @groupId using the captured Group/User group name columns. Require exactly one match. Do not use the first row or rename the key. - 3. Read Group and User group name from that row. Compare User group name with @expectedName if supplied, otherwise return the actual displayed name. - 4. Recheck the Group before returning. Report absent, ambiguous or changed data explicitly. Make no changes and do not infer user membership or role-based security from the group header.

### Manage data security (ownership of records) in customer engagement apps or the Dataverse (99.25.050.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Manage row level security with extensible data security (XDS) policies in finance and operations apps (99.25.050.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up security for exported data such as the Data Lake or Data Warehouse in Dynamics 365 Supply Chain Management (99.25.050.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up security for third-party applications (99.25.050.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management

### Set up security for other Azure components in Microsoft Azure (99.25.050.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management

### Apply role-based access to customer and conversation data in Dynamics 365 Contact Center (99.25.050.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/agent-sensitive-data-masking
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-screen-recording
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/mask-data-in-screen-recording
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-quality-management-security-roles
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-security-roles
https://learn.microsoft.com/en-us/dynamics365/contact-center/extend/download-call-recordings-bulk
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/data-masking-settings
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/download-email-chat-transcripts
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-transcripts-messaging-channels
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/relevance-search-chat-transcript
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/role-persona-mapping
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-configure-transcripts
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-delete-calls
https://learn.microsoft.com/en-us/dynamics365/customer-service/implement/persona-privilege-mapping
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/inbox-create-personalized-view
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-personalize-sound-notifications
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/oc-search-transcipts
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-call-recordings-transcripts
https://learn.microsoft.com/en-us/dynamics365/get-started/privacy
https://learn.microsoft.com/en-us/power-apps/user/email-dynamic-text

In Dynamics 365 Contact Center, security administrators align access to customer and conversation information with defined responsibilities. They distinguish appropriate data access from workspace presentation and software licensing. The outcome is a controlled data-protection approach rather than an unrestricted right to view customer information.

#### Review contact center security roles before assigning access in Dynamics 365 Contact Center (99.25.050.700.010)

- Work item type: System process
- Type: Governance
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-quality-management-security-roles
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-security-roles
https://learn.microsoft.com/en-us/dynamics365/customer-service/implement/add-users-assign-roles
https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-manage-system-access-security

A contact center administrator reviews available security roles before deciding how representatives, supervisors, and administrators should receive access. In Dynamics 365 Contact Center, the role list includes Omnichannel agent, Omnichannel supervisor, and Omnichannel Administrator. Other role contexts concern CRM access, integration access, scheduling, and sensitive review responsibilities. A role's name helps identify its purpose but does not by itself explain every permission it contains. The administrator relates the role to the person's actual duties. Sensitive recording or fraud review responsibilities should be considered separately from routine conversation handling. Unclear role ownership or excessive administrator access needs review before assignments are made. The outcome supports an accountable access plan for the team that will assign and periodically review user access. Questions to ask include who approves elevated service administration, how supervisor access is justified, and how unnecessary privileges are removed when responsibilities change. Listen for indicators such as routine representatives holding administrator access, sensitive-review roles with no named approver, and role lists treated as proof of effective least privilege.

Test cases:

- `99.25.050.700.010.010` View the contact center security roles in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read security roles.

#### Map personas to security roles in Dynamics 365 Contact Center (99.25.050.700.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-quality-management-security-roles
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/workforce-management-security-roles
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/role-persona-mapping

A contact center administrator reviews persona-to-role mapping when users need the appropriate service experience for their responsibilities. In Dynamics 365 Contact Center, the configuration includes persona security role mapping and default-persona mapping choices. The administrator considers how assigned roles relate to the intended representative or supervisor experience. A default mapping needs an explicit business purpose rather than being accepted without ownership. Users with several relevant roles may need a clearer decision about their intended experience. Persona mapping should not be treated as a replacement for reviewing the underlying permissions. An unmapped user or conflicting role expectations should be referred to the access owner before onboarding is considered complete. The outcome supports a coordinated access and user-experience arrangement for subsequent validation with the relevant personas. Questions to ask include how the intended experience is chosen for people with several responsibilities, what should happen when no mapping applies, and who maintains the default after organizational changes. Listen for indicators such as users arriving in the wrong experience, several roles implying different personas, and a default that nobody remembers approving.

Test cases:

- `99.25.050.700.020.010` View the persona and security role mapping settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The Omnichannel Configuration record must exist.

#### Review supervisor permissions and data masking in Dynamics 365 Contact Center (99.25.050.700.030)

- Work item type: System process
- Type: Governance
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/agent-sensitive-data-masking
https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/mask-data-in-screen-recording
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/data-masking-settings

A contact center administrator reviews supervisor actions and data masking when oversight responsibilities need to be aligned with service policy. In Dynamics 365 Contact Center, the configuration distinguishes monitoring from assignment, transfer, and force-close actions. Customer masking and representative masking are separate choices. The administrator considers what supervisors need to observe and which actions they should be able to take. Monitoring authority should not be assumed to justify every intervention. Masking choices also need a clear explanation of whose view is affected and why. Conflicting expectations about intervention or unmasked information should be referred to service and privacy owners. The outcome supports an agreed oversight configuration for later testing with the intended users. Questions to ask include when a supervisor may change rather than only observe an interaction, who authorizes access to unmasked information, and how exceptions are reviewed. Listen for indicators such as unintended force-closing authority, inconsistent expectations about hidden data, and intervention rights granted without a clear operational reason.

Test cases:

- `99.25.050.700.030.010` View the supervisor action and masking settings in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The Omnichannel Configuration record must exist.

#### Restrict recording and transcript download per workstream in Dynamics 365 Contact Center (99.25.050.700.040)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/download-email-chat-transcripts

A contact center administrator reviews download restrictions when voice recordings and transcripts need controlled handling outside the workspace. In Dynamics 365 Contact Center, the workstream information has separate restrictions for recording downloads and transcript downloads. The administrator considers the business need for each type of export. A person who needs to review a conversation does not automatically need a local copy. Workstream-specific requirements should be understood rather than copied from an unrelated service. Download restrictions are separate from recording capture and retention decisions. Unclear approval for exporting sensitive content should be referred to the responsible access or compliance owner. The outcome is an agreed workstream-level download policy for later validation of the intended user experience. Questions to ask include which work requires a downloaded copy, how exported transcripts and audio are protected afterward, and who reviews differences between workstreams. Listen for indicators such as recordings kept on personal devices, unrestricted downloads despite a restrictive policy, and teams unable to explain why one service permits export while another does not.

Test cases:

- `99.25.050.700.040.010` View the recording and transcript download restrictions in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing voice workstream is required.

#### Configure voice authentication settings in Dynamics 365 Contact Center (99.25.050.700.050)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-chat-auth-settings

A contact center administrator reviews voice authentication setup before callers are allowed to progress to account-specific assistance. In Dynamics 365 Contact Center, the authentication information distinguishes the authentication type from the channel to which it applies. Maximum authentication attempts, one-time password, voice biometrics, and authentication factors provide further policy context. The administrator relates the selected approach to the assurance needed for the intended customer request. A channel setting and a successful identity decision are not the same thing. Failed attempts, unavailable factors, and callers unable to complete the expected method need an agreed service route. Unclear disclosure policy should be resolved with the identity and service owners before the setup is relied on. The outcome supports a controlled authentication design and a handoff for validating the complete caller experience. Questions to ask include what level of assurance different account requests need, who decides the response after repeated unsuccessful attempts, and how customers without the normal factor can still seek help safely. Listen for indicators such as account details disclosed before verification, repeated failures with no supported alternative, and authentication choices made without an owner for fraud risk.

Test cases:

- `99.25.050.700.050.010` View the authentication settings for the voice channel in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An authentication settings record is required.

#### Review the conversation records created by the voice workstream in Dynamics 365 Contact Center (99.25.050.700.060)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A contact center administrator reviews voice conversation records when checking whether recorded handling aligns with the intended workstream and queue. In Dynamics 365 Contact Center, the information includes Subject, Channel, Conversation type, Workstream, Queue, Customer, and Active agent. Status and Status reason provide lifecycle context. The reviewer relates the handling information to the responsible service team. A closed voice conversation can explain historical handling but does not establish what every user is authorized to see. Queue placement and access permissions therefore need separate interpretation. Unexpected ownership or a conversation associated with the wrong service context should be referred for investigation. The outcome supports an access and handling review without changing the conversation or resolving the customer's issue. Questions to ask include which past conversations a representative needs to review, who investigates handling outside the intended queue, and how retained closed work is included in access reviews. Listen for indicators such as conversations visible without a business need, unexplained queue associations, and historic handling records used as a substitute for checking effective access.

Test cases:

- `99.25.050.700.060.010` View a closed voice conversation record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. At least one conversation exists.

#### Govern administration boundaries with the CRM in Dynamics 365 Contact Center (99.25.050.700.070)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A platform owner reviews team and record ownership when contact center administration and CRM administration need clear boundaries. In Dynamics 365 Contact Center and the shared customer environment, the team information includes Name, Team type, and Membership type. Owner teams and access teams represent different ownership contexts. Queues and workstreams also carry an owner that needs a clear business interpretation. The reviewer relates those records to the teams responsible for service configuration and customer issue maintenance. A team name alone may not explain its purpose, especially when it is generated rather than business-readable. Unclear ownership or reliance on a shared account should be resolved before administrative responsibilities are treated as governed. The outcome is an accountable division of responsibilities and a clear handoff when people or teams change. Questions to ask include who may change queues versus customer issues, how ownership is transferred when staff leave, and how shared administration is reviewed across platform teams. Listen for indicators such as ownerless service setup, generated team names with no known purpose, and both teams assuming the other controls an important record.

Test cases:

- `99.25.050.700.070.010` View the teams in the environment in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. The signed-in user must be able to read teams.
- `99.25.050.700.070.020` View the owner of a queue and a workstream in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A queue and workstreams are required.

### Assess oversharing risk for Microsoft 365 Copilot in the SharePoint admin center (99.25.050.710)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-secure-governed-data-foundation-microsoft-365-copilot

Administrators review Microsoft Purview Data Security Posture Management data risk assessments and run the SharePoint Advanced Management content management assessment to find overshared, ownerless, inactive, or sensitive sites. The findings show which high-risk sites to remediate so that Microsoft 365 Copilot doesn't surface overshared content.

### Configure Restricted Content Discovery for Microsoft 365 Copilot in the SharePoint admin center (99.25.050.800)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/sharepoint/restricted-content-discovery

SharePoint administrators turn on Restricted Content Discovery for selected sites in the SharePoint admin center to keep their content out of organization-wide search and Microsoft 365 Copilot responses and to remove AI entry points on those sites. Permissions don't change, so the setting serves as a temporary control while site access is reviewed.

### Apply data loss prevention to connectors and channels in Dynamics 365 Contact Center (99.25.050.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/power-platform/admin/prevent-data-loss

In Dynamics 365 Contact Center, security owners review the data-movement boundaries applicable to connectors and channels. Controls are related to the intended information flow rather than assumed to govern every possible connected action. The outcome is a controlled data-protection approach rather than an unrestricted right to view customer information.

#### Apply data loss prevention to connectors in Dynamics 365 Contact Center (99.25.050.900.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/power-platform/admin/prevent-data-loss

A Power Platform administrator reviews connector policy when contact center processes exchange business information through connected services. For Dynamics 365 Contact Center solutions, the administration surface is data policies in the Power Platform admin center. Connector classification distinguishes business, nonbusiness, and blocked uses in the policy context. The administrator relates classification to the information that the organization permits to move between services. Policy scope and the selected environments are separate decisions from choosing a connector group. The default group also matters when additional connectors become relevant to the solution. An exception or an unclear policy owner should be resolved before a connected process is relied on. The outcome is an agreed connector-governance arrangement rather than a claim that every contact channel has its own policy object. Questions to ask include which business information may cross connected services, who approves classification exceptions, and how tenant-wide and environment-specific responsibilities are coordinated. Listen for indicators such as new connectors adopted without review, business data shared through consumer services, and teams assuming that a channel name is itself a data-policy classification.

Test cases:

- `99.25.050.900.010.010` Create a data policy that classifies connectors in Dynamics 365 Contact Center — Prerequisite: the Power Platform Administrator role for a tenant-level policy, or System Administrator for an environment-level policy. Design only; do not create the policy.
- `99.25.050.900.010.020` Review and edit an existing data policy in Dynamics 365 Contact Center — Prerequisite: an existing policy. Environment admins cannot edit policies created by the tenant admin. Design only; do not save.

### Set up Data Security Posture Management for Microsoft 365 Copilot in the Microsoft Purview portal (99.25.050.910)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/data-security-posture-management-setup

Administrators complete the setup tasks in Microsoft Purview Data Security Posture Management, such as confirming auditing, creating one-click and collection policies, onboarding devices, and deploying the Purview browser extension. These tasks give security teams visibility into sensitive data in AI interactions, including Microsoft 365 Copilot.

### Configure sensitivity labels for Microsoft 365 Copilot in the Microsoft Purview portal (99.25.050.920)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/ai-m365-copilot-considerations

Administrators publish default and automatic sensitivity labels in the Microsoft Purview portal so that Microsoft 365 Copilot respects label protection on files and emails. Labels that apply encryption without the EXTRACT usage right stop Copilot from summarizing that content, and new content that Copilot creates can inherit the sensitivity label of the content it references.

### Configure external sharing for SharePoint and OneDrive in the SharePoint admin center (99.25.050.930)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: SharePoint
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/sharepoint/turn-external-sharing-on-or-off

SharePoint administrators set organization-level external sharing for SharePoint and OneDrive in the SharePoint admin center, along with default link types and expiration for Anyone links. Each site can then use the same or a more restrictive setting to protect content shared outside the organization.

### Apply site lifecycle policies for Microsoft 365 Copilot in the SharePoint admin center (99.25.050.940)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-secure-governed-data-foundation-microsoft-365-copilot

Administrators use SharePoint Advanced Management inactive site and site ownership policies to find and address inactive or ownerless sites, and use Microsoft 365 Archive to store inactive content that Copilot shouldn't process. Keeping stale content out of reach improves the accuracy of Microsoft 365 Copilot responses.

### Classify and protect sensitive data with sensitivity labels in Microsoft Purview Information Protection (99.25.050.950)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/sensitivity-labels

Compliance administrators create sensitivity labels in Microsoft Purview Information Protection, configure encryption, content marking, and automatic labeling, and publish the labels to users so that documents, emails, meetings, and sites are classified and protected wherever they go.

### Prevent data loss with Microsoft Purview Data Loss Prevention policies (99.25.050.960)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Purview
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/purview/dlp-learn-about-dlp

Compliance administrators create data loss prevention policies in Microsoft Purview that detect sensitive information in Exchange, SharePoint, OneDrive, Teams, and devices, warn users with policy tips, and block risky sharing. Administrators review alerts and tune the policies over time.

## Manage segregation of duties (99.25.060.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Business process catalog > Administer to operate

### Manage segregation of duties conflicts in finance and operations apps (99.25.060.050)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

Manage reviewed and unresolved segregation-of-duties conflicts for finance and operations apps.

#### Review segregation of duties conflicts in finance and operations apps (99.25.060.050.910)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Security > Segregation of duties > Segregation of duties conflicts
- Menu item: SysSecSegregationOfDutiesConflictsAll
- Functional area: Functional areas > Information technology > Applications > System administration

Review segregation of duties conflicts in finance and operations apps is performed by the administrators responsible for Segregation of duties conflicts when the business needs to review or maintain this surface. Open System administration > Security > Segregation of duties > Segregation of duties conflicts from the home page. Relevant captured information includes Duty name, Existing role, New role, SOD Status. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Duty name, Existing role, New role, SOD Status is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Duty name, Existing role, New role, SOD Status values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `99.25.060.050.910.100` Update segregation of duties conflict — Start at the Dynamics 365 home page with access to System administration > Security > Segregation of duties > Segregation of duties conflicts. Use an authorized test context and project-supplied values when a record is required. Objective: Update segregation of duties conflict. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.060.050.910.200` View segregation of duties conflict — Start at the Dynamics 365 home page with access to System administration > Security > Segregation of duties > Segregation of duties conflicts. Use an authorized test context and project-supplied values when a record is required. Objective: View segregation of duties conflict. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

#### Review unresolved segregation of duties conflicts in finance and operations apps (99.25.060.050.920)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Security > Segregation of duties > Segregation of duties unsolved conflicts
- Menu item: SysSecSegregationOfDutiesConflictsNew
- Functional area: Functional areas > Information technology > Applications > System administration

Review unresolved segregation of duties conflicts in finance and operations apps is performed by the administrators responsible for Segregation of duties unsolved conflicts when the business needs to review or maintain this surface. Open System administration > Security > Segregation of duties > Segregation of duties unsolved conflicts from the home page. Relevant captured information includes Duty name, Existing role, New role, SOD Status. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Duty name, Existing role, New role, SOD Status is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Duty name, Existing role, New role, SOD Status values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `99.25.060.050.920.100` Update segregation of duties conflict — Start at the Dynamics 365 home page with access to System administration > Security > Segregation of duties > Segregation of duties unsolved conflicts. Use an authorized test context and project-supplied values when a record is required. Objective: Update segregation of duties conflict. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.25.060.050.920.200` View segregation of duties conflict — Start at the Dynamics 365 home page with access to System administration > Security > Segregation of duties > Segregation of duties unsolved conflicts. Use an authorized test context and project-supplied values when a record is required. Objective: View segregation of duties conflict. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Configure segregation of duties (99.25.060.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > Security management

## Manage authentication (99.25.070.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Finance; Azure; Other; Copilot Cowork; Microsoft 365 Copilot; Microsoft Copilot Studio
- Functional area: Business process catalog > Administer to operate

### Configure Azure Active Directory Authentication in Microsoft Azure (99.25.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management

### Configure authentication for portals and external systems (99.25.070.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management

### Configure business to consumer (B2C) authentication provider with finance and operations apps (99.25.070.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Manage connector authentication for Copilot Cowork plugins in the Microsoft 365 admin center (99.25.070.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-manage-plugins

Administrators plan for Copilot Cowork plugin connectors that require each user to complete their own sign-in or consent, because admins can't authorize connectors on users' behalf. They can revoke stored authorizations and turn off the Dynamics 365 Sales and Customer Service integrations, which are on by default, in the Microsoft 365 admin center.

### Configure Conditional Access and MFA for Microsoft 365 Copilot in the Microsoft Entra admin center (99.25.070.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-365/copilot/copilot-setup-assign-licenses

Administrators require multifactor authentication for all users and create Conditional Access policies in Microsoft Entra ID that enforce it based on user risk, location, and device compliance before rolling out Microsoft 365 Copilot. These controls help protect Copilot access to organizational data from unauthorized sign-ins.

### Require user authentication for Copilot Studio agents in the Power Platform admin center (99.25.070.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-copilot-studio/admin-data-loss-prevention

Administrators create a data policy in the Power Platform admin center that blocks the Chat without Microsoft Entra ID authentication in Copilot Studio connector. Makers then can't publish agents that anyone with the link can use, and users must sign in to chat with the agents.

### Configure user authentication for Copilot Studio agents in Copilot Studio (99.25.070.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/microsoft-copilot-studio/configuration-end-user-authentication

Agent makers choose how users sign in to a Copilot Studio agent in its security settings, using Authenticate with Microsoft or manual authentication with Microsoft Entra ID or another OAuth 2.0 provider. With manual authentication, makers can require users to sign in before they chat, so the agent can access restricted information on their behalf.

## Manage encryption (99.25.080.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/power-platform/admin/about-encryption

Security and platform owners manage the encryption arrangements that protect information in storage and transfer. They relate protection needs to the systems, connections and data involved. Review distinguishes a stated encryption capability from evidence that the relevant data path is covered. The outcome supports informed protection decisions and clear responsibility for gaps.

### Implement customer managed keys (CMK) (99.25.080.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Configure credit card encryption in Dynamics 365 Commerce (99.25.080.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Information technology > Applications > Security management

### Manage Transport Layer Security (TLS) versions (99.25.080.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

### Verify encryption of conversation data in transit and at rest in Dynamics 365 Contact Center (99.25.080.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, security owners assess the encryption coverage relevant to conversation data in transfer and storage. They distinguish documented capability from evidence covering the actual data path and operating configuration. The outcome supports informed protection decisions and clear responsibility for gaps.

#### Verify encryption of conversation data at rest in Dynamics 365 Contact Center (99.25.080.400.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/power-platform/admin/about-encryption
https://learn.microsoft.com/en-us/power-platform/admin/customer-managed-key

A platform administrator reviews environment encryption policy when conversation information needs to align with the organization's requirements for data at rest. For Dynamics 365 Contact Center data in Dataverse, the review uses the Power Platform admin center. Customer-managed encryption key policy and environment encryption status provide the relevant administration context. Environment history can help explain key-policy updates where that arrangement applies. The administrator distinguishes the existence of a policy from evidence about how the target environment is associated with it. Key ownership and responsibility for future changes need to be clear to the platform team. An unexpected status or unclear update history should be referred to the encryption-policy owner. The outcome supports an informed compliance review without changing keys or treating one environment setting as proof about every conversation artifact. Questions to ask include who owns the key lifecycle, how environment coverage is checked, and what review is required when the key policy changes. Listen for indicators such as key responsibilities split without agreement, environments omitted from the intended policy, and encryption assumptions based on an outdated change record.

Test cases:

- `99.25.080.400.010.010` Review the environment encryption status in Dynamics 365 Contact Center — Prerequisite: Power Platform administrator access. Design only; do not edit the policy.
- `99.25.080.400.010.020` Review the key update history of the environment in Dynamics 365 Contact Center — Prerequisite: the environment was added to an enterprise policy. Design only.

#### Verify encryption of conversation data in transit in Dynamics 365 Contact Center (99.25.080.400.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/power-platform/admin/about-encryption
https://learn.microsoft.com/en-us/power-platform/admin/customer-managed-key

A platform or security owner reviews documented transport protections when assessing how customer conversation information moves between user devices and Microsoft services. For Dynamics 365 Contact Center, the review concerns documented Dataverse data encryption protections. The review distinguishes data in transit from data held at rest. The owner relates the documented protection boundary to the actual solution's devices and connected services. A general platform description should not be treated as an inspection of an individual call or conversation. Connections outside the described boundary need their own accountable owner and review. An unexplained integration path should be resolved before the end-to-end protection story is considered complete. The outcome is a clearer handoff of transport-security responsibilities to the architecture and compliance teams. Questions to ask include where conversation information leaves the documented platform boundary, who reviews each connected path, and how changes in devices or integrations are assessed against the protection requirements. Listen for indicators such as end-to-end claims based on one platform article, undocumented third-party connections, and no owner for checking protection after an integration changes.

Test cases:

- `99.25.080.400.020.010` Confirm the documented in-transit protections in Dynamics 365 Contact Center — The About data encryption article must be available for the in-transit and at-rest protection review.

## Manage service accounts and certificates (99.25.090.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Azure; Commerce; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Use Azure Key Value to manage secrets and certificates in Microsoft Azure (99.25.090.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management

### Manage secrets and certificates manually (99.25.090.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations; Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > Security management

## Revoke users access to systems (99.25.100.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Finance; Azure; Other; Power Apps
- Functional area: Business process catalog > Administer to operate

### Disable a user in Finance and Operations apps (99.25.100.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Disable a user in the Dataverse in Microsoft Dataverse (99.25.100.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > Security management

### Disable a user in third-party applications (99.25.100.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management

### Disable a user in Business Central (99.25.100.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Business Central
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

### Disable a user in Microsoft Entra ID (99.25.100.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

## Update access to systems (99.25.110.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Business Central; Finance; Azure; Other; Power Apps
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-introduction

Access administrators maintain system access as people, accounts and responsibilities change. They consider the identity, intended duties and continuing need for access before making a change. Access updates are distinguished from changes to licensing or workspace presentation. The outcome keeps access aligned with current responsibilities and identifies obsolete permissions for review.

### Manage representative identities and access in Dynamics 365 Contact Center (99.25.110.010)

- Work item type: Scenario
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-manage-system-access-security

In Dynamics 365 Contact Center, access administrators maintain the identities and access required by representatives. Changes reflect current responsibilities and account status rather than merely the availability of a license or workspace. The outcome keeps access aligned with current responsibilities and identifies obsolete permissions for review.

#### Review the representative identity records used by the contact center in Dynamics 365 Contact Center (99.25.110.010.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A contact center administrator reviews representative identity records when onboarding users or checking that handling can be traced to the right person. In Dynamics 365 Contact Center and the shared customer environment, the user information includes Full Name, User Name, Access mode, and disabled status. Conversation information separately identifies the Active agent and Last active owner. The reviewer relates the user record to the person's intended interactive service responsibilities. Human representative identities should remain distinguishable from integration and support accounts. A disabled account still associated with work needs investigation rather than an assumption that the earlier handling was unauthorized. Duplicate or shared identities should be referred to the identity owner for a clear accountability decision. The outcome supports consistent access administration and interpretable conversation ownership across the service and CRM experience. Questions to ask include how representatives are provisioned across the shared environment, who disables access when they leave, and how outstanding conversation ownership is handled at that point. Listen for indicators such as shared accounts, noninteractive accounts used for human handling, and work left assigned to users who no longer support the service.

Test cases:

- `99.25.110.010.010.010` View a representative user record in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An enabled interactive representative user with a known name is required.

### Update security roles in the Dataverse in Microsoft Dataverse (99.25.110.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > Security management

### Update security roles in Finance and Operations apps (99.25.110.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Update security roles in third-party applications (99.25.110.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management

### Update security roles for a user in Business Central (99.25.110.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

### Update security roles for a user in Microsoft Entra ID (99.25.110.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

## Delete users (99.25.120.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Finance; Azure; Other; Power Apps
- Functional area: Business process catalog > Administer to operate

### Delete users in Dataverse in Microsoft Dataverse (99.25.120.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > Security management

### Delete users in Finance and Operations applications in finance and operations apps (99.25.120.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > Security management

### Delete users in third-party applications (99.25.120.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications > Security management

### Delete a user in Business Central (99.25.120.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/dynamics365/business-central/ui-define-granular-permissions

### Delete a user in Microsoft Entra ID (99.25.120.500)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > Security management
- References: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

Product-specific variant (steps differ per product). Ref: https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference

## Manage signatures and signing limits (99.25.130.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Administer to operate

### Configure electronic signature requirements in finance and operations apps (99.25.130.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configure which business actions require electronic signatures and the controls used to capture attributable approval evidence in finance and operations apps.

#### Configure and maintain Electronic signature requirements in Dynamics 365 Finance (99.25.130.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Electronic signatures > Electronic signature requirements
- Menu item: &mi=Display:SIGProcSetup
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Electronic signature requirements to perform the observed configuration task. Questions to ask include how teams use Electronic signature requirements, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.25.130.100.010.100` Create Electronic signature requirements — Prerequisites/setup: use an authorized user and representative Electronic signature requirements data. Validate the observed create behavior on Electronic signature requirements; the page must complete the action without unexpected validation or data loss.
- `99.25.130.100.010.200` View Electronic signature requirements — Prerequisites/setup: use an authorized user and representative Electronic signature requirements data. Validate the observed view behavior on Electronic signature requirements; the page must complete the action without unexpected validation or data loss.
- `99.25.130.100.010.300` Update Electronic signature requirements — Prerequisites/setup: use an authorized user and representative Electronic signature requirements data. Validate the observed update behavior on Electronic signature requirements; the page must complete the action without unexpected validation or data loss.

#### Maintain electronic signature parameters in Dynamics 365 Finance (99.25.130.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Electronic signatures > Electronic signature parameters
- Menu item: &mi=Display:SIGParameters
- Functional area: Functional areas > Finance > Accounting > Organization structure

Maintain the captured electronic signature recipient, timeout, key-expiry, printed-name, comment, and passphrase-constraint parameters. During discovery, ask how Signature alert recipient, Key expiry, and Require printed name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Signature alert recipient, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.25.130.100.100.100` Update electronic signature parameters — Enter only supplied values in the nine captured parameter controls, click Save, and stop at the captured boundary.

#### Create and configure electronic signature reason codes in Dynamics 365 Finance (99.25.130.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Electronic signatures > Electronic signature reason codes
- Menu item: &mi=Display:SIGReasonCode
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create and configure electronic signature reason codes using only the captured controls. During discovery, ask how Reason code and Description should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Reason code, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.25.130.100.200.100` Create an electronic signature reason code — Execute only the exact captured controls and stop at the stated evidence boundary.
