# Develop service strategy (95.05.000.000)

End-to-end process: **Service to deliver** (95.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- Functional area: Business process catalog > Service to deliver
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/service-to-cash-introduction

Service strategy defines the offering and operating approach through which an organization intends to deliver services. It relates customer needs, service terms and delivery responsibilities to a sustainable service model. Contract definitions express the coverage and obligations relevant to that model. The outcome provides direction for subsequent service planning and delivery rather than the execution of an individual work order.


## Develop service pricing strategy (95.05.100.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Develop service pricing in Dynamics 365 Field Service (95.05.100.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

### Develop service pricing in Dynamics 365 Business Central (95.05.100.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

### Develop service pricing in Dynamics 365 Supply Chain Management (95.05.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Set up service pricing via trade agreements (Develop service pricing in Dynamics 365 Supply Chain Management) (95.05.100.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

On the Trade agreement journals page, perform the work that backs "Develop service pricing in Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.100.200.100.200` View a Trade agreement journals record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Project management and accounting > Setup > Prices > Sales price (subscription) (95.05.100.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Project Operations
- Menu path: Project management and accounting > Setup > Prices > Sales price (subscription)
- Menu item: &mi=Display:ProjSalesPriceSubscription
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Read-only inspection of Project management and accounting > Setup > Prices > Sales price (subscription) through &mi=Display:ProjSalesPriceSubscription. Accepted shared SMA subscription sales-price definition retained in the Project context; do not invent a separate Project form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `95.05.100.200.110.100` Read Project management and accounting > Setup > Prices > Sales price (subscription) — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:ProjSalesPriceSubscription` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. Grid context: Overview1_ValidFrom/CategoryId/SMASubscriptionId/ProjValidFor/ProjId/ProjPriceGroup, SMASalesPriceSubscription_ProjPeriodId, Overview1_CurrencyCode/SalesPrice. Keep accepted Project identity/gates/Description and preserve approved shared SMA source. - 3. DisplayOption blank0/Table1/Group2/All3 differs from record Overview1_ProjValidFor Table0/Group1/All2. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.
- `95.05.100.200.110.110` Prepare: Named positive definition header source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-sales-price-subscription version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Sales price (subscription)." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c59240v0" microsoftId: "d6689987c59240v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c59240v0", "Project management and accounting > Setup > Prices > Sales price (subscription)"] ---  # Project management and accounting > Setup > Prices > Sales price (subscription)  ## Description  Subscription sales prices define the customer charge used for project subscription transactions. Project accounting administrators establish these prices before recurring subscription activity is generated or billed, aligning the amount with the approved service, contract, currency, frequency, and effective period. Keep subscription pricing separate from fee, hour, and expense pricing so users and reviewers can trace the commercial basis of each charge. Where the page supports several levels of detail, use broad defaults only for genuinely common terms and create specific records for approved exceptions. Document ownership and renewal procedures, and review prices before contract anniversaries or service changes. Validate a representative subscription through transaction creation and invoicing, including an effective-date change and a subscription that should not use the price. Questions to ask include what recurring service or entitlement is being charged, how price and timing vary by agreement, and who approves renewals or exceptions. Listen for indicators such as recurring charges calculated in spreadsheets, stale prices after renewal, duplicate subscription and fee billing, manual invoice corrections, or subscriptions continuing after the underlying service has ended.  ## Used by business processes  ## Source qualification  Detailed actual source follows. Prior metadata remains unchanged; source-specific owner/reference/entry/application/lifecycle boundaries stay precise.  ## Execution contract  Menu path: `Project management and accounting > Setup > Prices > Sales price (subscription)` Menu item: `&mi=Display:ProjSalesPriceSubscription` Target data entity: `Missing`  ## Grounded source scope  Require caller-authorized `@company`, the named operation and complete requested comparison identity. Preserve omission versus explicit blank, false and zero. Exact accepted menu, product/configuration/feature/localization gates, prior metadata/manual copy and aliases remain controlling. Shared form/caption/casing alone is not an alias, owner or execution grant.  Read inspects the actual requested existing context and values without New, reference application, Save, Delete, activation, connection or generation. Mentions of New describe retained layouts, not extra Read actions. Resolve exact identity from currently exposed context; if missing, ambiguous or outside the inspected page, report that precise limitation. Do not invent pagination/filter support or global absence from an empty page/blank parent.  Readonly wrappers and child displays/Links/grid columns are comparison bindings, not setters. Omitted/null editability remains unknown. Lookup-backed values require independently evidenced selection/application and current native authority; no raw reference child bypass, silent API switch, defaults or unrelated policy repair.  Only expressly named positive header candidates describe source-supported inputs; unknown New/child/lifecycle branches get no Create shell. Future mutation requires its own current scope/payload authorization and actual editable required fields/commit/effects/readback contract. No historical missing Save blanket gate, but no invented Save, destructive confirmation or persistence. Original runtime/readiness status is unchanged, not new certification.  ## Retained target gates  - Products MS BPC: `Project Operations` - Configuration keys MS BPC: `Project` - Feature management keys MS BPC: `ProjHideWhenEnableOperationsIntegrationToggle`  ## Explicit scoped inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized comparison scope | Observed CCUS is not policy/default or full shared/cross-company scope. | | `@validFrom` | required Date | Overview1_ValidFrom. | | `@periodExpected` | required lookup-backed reference | SMASalesPriceSubscription_ProjPeriodId; actual empty FormState.Name/Caption ProjPeriodTable_SysTL, Grid/Sel+SysGen_Description, cancelled. | | `@currencyExpected` | required lookup-backed reference | Overview1_CurrencyCode. | | `@recordScope` | explicit enum | Overview1_ProjValidFor Table0/Group1/All2 versus DisplayOption blank0/Table1/Group2/All3. | | `@referencesExpected` | context-qualified comparison | Overview1_CategoryId/SMASubscriptionId/ProjId actual lookup inputs; ProjPriceGroup Link not setter. | | `@salesPrice` | explicit optional Real | Overview1_SalesPrice in selected currency; not fee local-currency calculation-basis semantics. |  ## Specific source boundaries  Shared physical destination/alias ownership, period/reference availability/application, scope/identity/date-overlap/domain/persistence and approved owner remain unverified. No business inputs or financial operations. Keep old SMA source/evidence; this exact Project-menu receipt is not an overwrite authorization.  ### Exact context-scoped Read  Operation key: `source:d6689987c59240v0:read`  Expected result: Inspect the exact requested context and values or report its precise visibility/identity limitation, without mutation or global absence/inventory/completion claims.  - 1. Open only `&mi=Display:ProjSalesPriceSubscription` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. Grid context: Overview1_ValidFrom/CategoryId/SMASubscriptionId/ProjValidFor/ProjId/ProjPriceGroup, SMASalesPriceSubscription_ProjPeriodId, Overview1_CurrencyCode/SalesPrice. Keep accepted Project identity/gates/Description and preserve approved shared SMA source. - 3. DisplayOption blank0/Table1/Group2/All3 differs from record Overview1_ProjValidFor Table0/Group1/All2. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.  ### Named positive definition header source  Operation key: `source:d6689987c59240v0:createcandidate`  Expected result: Prepare the actual source-supported named header values and remaining scoped prerequisites, not saved persistence or downstream execution.  - 1. Open only `&mi=Display:ProjSalesPriceSubscription` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. Required Date Overview1_ValidFrom, required lookup Inputs SMASalesPriceSubscription_ProjPeriodId and Overview1_CurrencyCode. Additional lookup Inputs Overview1_CategoryId/SMASubscriptionId/ProjId; Overview1_ProjPriceGroup is only a Link, not a proven input. - 3. Actual period lookup has EMPTY FormState.Name, Caption ProjPeriodTable_SysTL, Grid/Sel (Period types) and SysGen_Description, no rows. Preserve the empty Name; do not invent a typed form name. Lookup was cancelled via close returning parent, no selection/application. - 4. Real Overview1_SalesPrice help explicitly Enter the sales price in the selected currency. Unlike fee-price local-currency calculation-basis help, do not conflate the two contracts. Observed0.00 is not policy/default; no implied currency populated in this New state. - 5. Prepare only the named positive header inputs. Keep required lookup/application/domain/child/commit/persistence/owner boundaries exact; this candidate does not commit or execute a business operation.

### Develop service pricing in Dynamics 365 Supply Chain Management and use Dual Write to sync to Field Service (95.05.100.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Set up service pricing via trade agreements (Develop service pricing in Dynamics 365 Supply Chain Management and use Dual Write to sync to Field Service) (95.05.100.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

On the Trade agreement journals page, perform the work that backs "Develop service pricing in Dynamics 365 Supply Chain Management and use Dual Write to sync to Field Service".

Test cases:

- `95.05.100.300.100.200` View a Trade agreement journals record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Integrate service pricing from a third-party into Dynamics 365 Field Service (95.05.100.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

### Integrate service pricing from a third-party into Dynamics 365 Supply Chain Management (95.05.100.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### Set up service pricing via trade agreements (Integrate service pricing from a third-party into Dynamics 365 Supply Chain Management) (95.05.100.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Sales and marketing > Prices > Trade agreements
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

On the Trade agreement journals page, perform the work that backs "Integrate service pricing from a third-party into Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.100.500.100.200` View a Trade agreement journals record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Develop service policies (95.05.200.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Develop service policies in Dynamics 365 Field Service (95.05.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Develop service policies in Dynamics 365 Supply Chain Management (95.05.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/project-attached-to-service-agreement; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes

#### Configure service management policies (Develop service policies in Dynamics 365 Supply Chain Management) (95.05.200.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/project-attached-to-service-agreement; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes

On the Service management parameters page, perform the work that backs "Develop service policies in Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.200.200.100.100` Assign the service Hour journal name — In the requested company's Service management parameters/Journals, assign only the approved existing Hour journal name. Its journal-definition and project start/end-time settings are separate prerequisites, not changes made here. Retain before-image, Save once and independently reopen to compare the Hour reference. Do not post a journal or infer the Expense/Fee/Item editors from this one documented label.
- `95.05.200.200.100.200` View a Service management parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.200.200.100.300` Update a Service management parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.200.200.100.400` Assign a service number-sequence reference — For one caller-approved exact Service-management reference label in @company, select an approved existing sequence code on Number sequences and close the page as documented to save. Keep the existing .500 Read procedure byte-value unchanged and use its exact fresh reference-resolution rules for before/after comparison. A readonly code presentation is not a raw setter. No sequence definition, format/scope edit, number generation or service transaction is part of assignment.
- `95.05.200.200.100.500` View service number-sequence reference — Review the number-sequence mapping for one approved Service-management reference in the requested legal entity. Match its exact reference label and inspect the current code and separate description without changing the assignment or generating a service document.

#### Maintain subscription parameters in Dynamics 365 Supply Chain Management (95.05.200.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Service management
- Products: Supply Chain Management
- Menu path: Service management > Setup > Subscription parameters
- Menu item: &mi=Display:SMASubscriptionParameters
- Functional area: Functional areas > Operations > Service operations > Service planning

Update subscription parameters on the captured General FastTab using only supplied values and the captured Save control. During discovery, ask how Calculate accrued revenue per day, Delete accrued period, and Reverse accruals on crediting should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Calculate accrued revenue per day, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `95.05.200.200.200.100` Update subscription parameters — Before changing parameters, require authorization for the explicit slice and retained before-images for all five captured fields in the caller-specified company. Set only supplied values, preserve omitted values and false, use exact displayed choices for the two choice fields, Save once and independently reopen the same parameter page to verify supplied and unchanged values.

### Develop service policies in Dynamics 365 Business Central (95.05.200.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service planning

## Develop service catalogs (95.05.300.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Develop service catalogs in Dynamics 365 Field Service (95.05.300.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Develop service catalogs in Dynamics 365 Business Central (95.05.300.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service planning

### Develop service catalogs in Dynamics 365 Supply Chain Management (95.05.300.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

#### Develop service catalogs (Develop service catalogs in Dynamics 365 Supply Chain Management) (95.05.300.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

On the Service objects page, perform the work that backs "Develop service catalogs in Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.300.200.100.100` Create a Service objects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.200.100.200` View a Service objects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.200.100.300` Update a Service objects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.200.100.400` Delete a Service objects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Develop service catalogs in Dynamics 365 Supply Chain Management and use Dual Write to sync to Field Service (95.05.300.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

#### Develop service catalogs (Develop service catalogs in Dynamics 365 Supply Chain Management and use Dual Write to sync to Field Service) (95.05.300.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

On the Service objects page, perform the work that backs "Develop service catalogs in Dynamics 365 Supply Chain Management and use Dual Write to sync to Field Service".

Test cases:

- `95.05.300.300.100.100` Create a Service objects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.300.100.200` View a Service objects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.300.100.300` Update a Service objects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.300.100.400` Delete a Service objects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Integrate service catalogs from a third-party into Dynamics 365 Field Service (95.05.300.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Integrate service catalogs from a third-party into Dynamics 365 Supply Chain Management (95.05.300.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

#### Develop service catalogs (Integrate service catalogs from a third-party into Dynamics 365 Supply Chain Management) (95.05.300.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service objects
- Menu item: SMAServiceObjectTable
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-inventory-items-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/attach-templates-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-objects; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-objects

On the Service objects page, perform the work that backs "Integrate service catalogs from a third-party into Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.300.500.100.100` Create a Service objects record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.500.100.200` View a Service objects record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.500.100.300` Update a Service objects record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.300.500.100.400` Delete a Service objects record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Define service contracts (95.05.400.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Service to deliver
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/service-to-cash-introduction

Service owners establish the contractual terms under which delivery work is provided. They define the service scope, coverage, responsibilities and expectations that the parties need to understand. These terms are distinguished from the support-request policies used to handle contact-center enquiries. The outcome is an agreed basis for planning and evaluating delivered service.

### Define service terms in Dynamics 365 Field Service (95.05.400.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/en-us/dynamics365/field-service/agreements-overview
https://learn.microsoft.com/en-us/dynamics365/field-service/set-up-agreements-work-orders

In Dynamics 365 Field Service, service owners record the terms governing the delivery work covered by an agreement. They clarify scope and responsibilities so that delivery planning is based on understandable commitments rather than contact-center support assumptions. The outcome is an agreed basis for planning and evaluating delivered service.

### Define service terms in Dynamics 365 Supply Chain Management (95.05.400.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/service-management/project-attached-to-service-agreement
https://learn.microsoft.com/en-us/dynamics365/supply-chain/service-management/service-level-agreements
https://learn.microsoft.com/en-us/dynamics365/supply-chain/service-management/use-stage-reason-codes

In Dynamics 365 Supply Chain Management, service owners record the terms governing the delivery work covered by an agreement. They clarify scope and responsibilities so that delivery planning is based on understandable commitments rather than contact-center support assumptions. The outcome is an agreed basis for planning and evaluating delivered service.

#### Set up service level agreements (Create and track service level agreements (SLA) in Dynamics 365 Supply Chain Management) (95.05.400.200.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Service management > Service level agreements
- Menu item: SMAServiceLevelAgreement
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/service-management/service-level-agreements

A service management administrator maintains service-level agreement setup when the organization needs a consistent basis for its service commitments. In Dynamics 365 Supply Chain Management, service-level agreement setup is maintained on the Service level agreements page in Service management setup. The administrator relates the agreement to the commitments the business intends to manage. The review should distinguish the meaning of the agreement from an individual service activity carried out under it. Agreement ownership and the point at which revised terms apply need clear business decisions. The person maintaining setup should coordinate with service owners before treating changed terms as the basis for ongoing work. Unclear scope or conflicting commitments need resolution before the setup is relied on operationally. The outcome is an agreed setup basis for the team responsible for subsequent service delivery and review. Questions to ask include what service promise must be represented, who authorizes changes to that promise, and how existing work is treated when terms change. Listen for indicators such as different teams interpreting one agreement differently, informal commitments outside the maintained setup, and reporting expectations that do not match the agreed service terms.

Test cases:

- `95.05.400.200.010.010` Create a Service level agreements record — The Service level agreements page must be available in the target environment.
- `95.05.400.200.010.020` View a Service level agreements record — An existing record on the Service level agreements page is required.
- `95.05.400.200.010.030` Update a Service level agreements record — An existing record on the Service level agreements page is required.
- `95.05.400.200.010.040` Delete a Service level agreements record — An existing record on the Service level agreements page is required.

#### Configure service management policies (Define service terms in Dynamics 365 Supply Chain Management) (95.05.400.200.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/service-management/project-attached-to-service-agreement
https://learn.microsoft.com/en-us/dynamics365/supply-chain/service-management/use-stage-reason-codes

A service management administrator reviews shared policies when the organization needs a consistent foundation for service terms. In Dynamics 365 Supply Chain Management, the page is Service management parameters in Service management setup. This work concerns shared setup rather than carrying out an individual service request. The administrator considers which policies should be common and which belong to a separately maintained agreement. Business ownership matters because a shared parameter decision can influence how teams expect service work to be governed. Proposed changes need coordination with the owners of the affected operating practices. Unclear policy responsibility or conflicting expectations should be resolved before the setup is relied on. The handoff is an agreed basis for maintaining service terms and guiding subsequent operational work. Questions to ask include which service policies must be consistent across teams, who approves exceptions, and how a shared setup change is assessed against existing agreements and reporting expectations. Listen for indicators such as conflicting local practices, agreement changes being confused with global policy changes, and administrators changing parameters without an accountable service owner.

Test cases:

- `95.05.400.200.100.200` View a Service management parameters record — The Service management parameters setup must be available in the target environment.
- `95.05.400.200.100.300` Update a Service management parameters record — The Service management parameters setup must be available in the target environment.

### Define service terms in Dynamics 365 Business Central (95.05.400.300)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service planning

In Dynamics 365 Business Central, service owners record the terms governing the delivery work covered by an agreement. They clarify scope and responsibilities so that delivery planning is based on understandable commitments rather than contact-center support assumptions. The outcome is an agreed basis for planning and evaluating delivered service.

### Define service terms with Microsoft 365 (95.05.400.400)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Service operations > Service planning

In Microsoft 365, service owners record the terms governing the delivery work covered by an agreement. They clarify scope and responsibilities so that delivery planning is based on understandable commitments rather than contact-center support assumptions. The outcome is an agreed basis for planning and evaluating delivered service.

## Define service risk management strategy (95.05.500.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365 Copilot
- Functional area: Business process catalog > Service to deliver

### Define risk management strategy with Microsoft 365 (95.05.500.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Service operations > Service planning

### Define risk management strategy with Azure DevOps (95.05.500.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Service operations > Service planning

### Define risk management strategy with Microsoft Copilot (95.05.500.300)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Other; Microsoft 365 Copilot
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/microsoft-365/copilot/copilot-overview

Service managers use Microsoft Copilot to draft a service risk management strategy in Word, summarize risk discussions from Teams meetings and Outlook threads, and analyze risk registers in Excel. They refine the draft to define risks, owners, and mitigation actions, producing a documented strategy that guides service delivery.

## Define service scheduling approach (95.05.600.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Define service approach in Dynamics 365 Field service (95.05.600.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Define service approach in Dynamics 365 Supply Chain Management (95.05.600.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/project-attached-to-service-agreement; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes

#### Configure service management policies (Define service approach in Dynamics 365 Supply Chain Management) (95.05.600.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/project-attached-to-service-agreement; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes

On the Service management parameters page, perform the work that backs "Define service approach in Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.600.200.100.200` View a Service management parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.600.200.100.300` Update a Service management parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define service approach in Dynamics 365 Business Central (95.05.600.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Service operations > Service planning

### Define service approach with Microsoft 365 (95.05.600.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Service operations > Service planning

## Define service workflows (95.05.650.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Define service workflows in Dynamics 365 Field Service (95.05.650.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Define service workflows in Dynamics 365 Supply Chain Management (95.05.650.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/project-attached-to-service-agreement; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes

#### Configure service management policies (Define service workflows in Dynamics 365 Supply Chain Management) (95.05.650.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Setup > Service management parameters
- Menu item: SMAParameters
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/project-attached-to-service-agreement; https://learn.microsoft.com/dynamics365/supply-chain/service-management/use-stage-reason-codes

On the Service management parameters page, perform the work that backs "Define service workflows in Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.650.200.100.200` View a Service management parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.650.200.100.300` Update a Service management parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Create inspection templates using Copilot in Dynamics 365 Field Service (95.05.650.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/field-service/inspections-copilot
https://learn.microsoft.com/dynamics365/field-service/copilot-overview

Service administrators use Copilot in Dynamics 365 Field Service to convert uploaded PDF files or images of existing forms and checklists into draft inspection templates. They review and edit the draft, publish it, and add it to service task types or work orders so technicians complete the inspection in the mobile app.

## Develop frontline team (95.05.700.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Develop frontline team in Dynamics 365 Field Service (95.05.700.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Develop frontline team in Dynamics 365 Supply Chain Management (95.05.700.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

#### Manage frontline/service workers (Develop frontline team in Dynamics 365 Supply Chain Management) (95.05.700.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Develop frontline team in Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.700.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.700.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.700.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.700.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Forecast service demand (95.05.750.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Forecast service demand with Dynamics 365 Field Service (95.05.750.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Forecast service demand with Dynamics 365 Supply Chain Management (95.05.750.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service planning

### Forecast service demand in Business Performance Planning with Dynamics 365 Finance (95.05.750.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Service operations > Service planning

## Develop contractor network (95.05.800.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Service to deliver

### Develop contractor network in Dynamics 365 Field Service (95.05.800.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service planning

### Develop contractor network in Dynamics 365 Supply Chain Management (95.05.800.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

#### Manage frontline/service workers (Develop contractor network in Dynamics 365 Supply Chain Management) (95.05.800.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Employees
- Menu item: HcmWorkerListPage
- Functional area: Functional areas > Operations > Service operations > Service planning
- References: https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-enter-worker-information; https://learn.microsoft.com/dynamics365/human-resources/hr-personnel-workers-without-employment

On the Workers (Active, All legal entities) page, perform the work that backs "Develop contractor network in Dynamics 365 Supply Chain Management".

Test cases:

- `95.05.800.200.100.100` Create a Workers (Active, All legal entities) record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.800.200.100.200` View a Workers (Active, All legal entities) record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.800.200.100.300` Update a Workers (Active, All legal entities) record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `95.05.800.200.100.400` Delete a Workers (Active, All legal entities) record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
