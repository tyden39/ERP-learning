# Manage active assets (10.40.000.000)

End-to-end process: **Acquire to dispose** (10.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3 Perform general accounting and reporting
- Functional area: Business process catalog > Acquire to dispose
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/acquire-to-dispose-manage-internal-assets

Organization may have certain assets that are large items in the balance sheet. Based on the location and area where the assets are installed or deployed, there may be extra tax component associated with the asset. These assets may have insurance associated with them as well. In some cases, assets may be leased out to a lessee. Hence, it becomes important for companies to optimally manage and report asset information.

Fixed assets are reported on the balance sheet. Activities related to investments are captured in a company's cash flow statement. The acquisition or disposal of an asset is also recorded in the cash flow statement.

When you use a general ledger together with fixed assets, you can view the current value of all fixed assets. The way in which fixed assets are handled must correspond to both international accounting standards and the accounting legislation in each country/region.

Companies start off by evaluating the need for assets and budget/plan it up in advance. The process then involves either acquiring an asset or leasing an asset depending on multiple parameters. In case the asset is acquired, it goes through a high-level process that could be a mix of more asset related information adjustment, depreciation, disposal. Companies can define rules to record acquisition method, depreciation and disposal, write-ups and write-downs.

The management of assets and its finance is an ongoing operational process for an organization. It becomes more important when audits are executed to review financial information.

In Dynamics 365, you find multiple reports to assess fixed asset information. One such example is the Fixed assets roll forward report (Finance).


## Maintain fixed assets (10.40.025.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3 Perform fixed-asset accounting
- Functional area: Business process catalog > Acquire to dispose

### Manually create fixed assets in Dynamics 365 Finance (10.40.025.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Users can manually create fixed asset records in Dynamics 365 Finance by entering asset details such as asset group, location, acquisition date, cost, and useful life. The system assigns a unique asset ID (with configurable numbering logic), and the asset is tracked from acquisition through its lifecycle. Manual creation is typically used for assets acquired outside of procurement or bulk import processes.

#### Manually create a fixed asset in Dynamics 365 Finance (10.40.025.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, create a fixed asset record and assign it to a fixed asset group so it inherits the group's number sequence, books, and default depreciation. Add the value model (Books) that will hold the asset's acquisition and depreciation values.

Test cases:

- `10.40.025.100.100.100` Create a fixed asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.100.100.200` Add a value model to the fixed asset — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.100.100.300` View a fixed asset — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Make additions to fixed assets in Dynamics 365 Finance (10.40.025.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

This process allows users to add value to existing fixed assets, such as capitalized improvements or major repairs. Dynamics 365 supports additions through journals or acquisition proposals, updating the asset’s book value and adjusting depreciation schedules as needed.

#### Record additions to a fixed asset with a fixed asset journal in Dynamics 365 Finance (10.40.025.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, post an acquisition adjustment that adds value to an existing fixed asset (for example a capitalized addition), increasing the asset's acquisition cost on the selected book.

Test cases:

- `10.40.025.200.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.200.100.200` Add a Acquisition adjustment journal line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.200.100.300` Post the fixed asset journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.200.100.400` View the fixed asset journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update assets for Mid-Quarter Conversion depreciation (USA) in Dynamics 365 Finance (10.40.025.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 supports U.S. tax depreciation methods, including Mid-Quarter Convention. Users can configure asset books to apply the appropriate convention, and the system calculates depreciation accordingly. Updates to assets for Mid-Quarter Convention are managed through asset book settings and periodic depreciation runs.

#### Configure the mid-quarter depreciation convention for US tax reporting in Dynamics 365 Finance (10.40.025.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Depreciation profiles page, create or adjust the depreciation profile that applies the US mid-quarter convention, so assets placed in service in the last quarter are depreciated using the mid-quarter rule for the year.

Test cases:

- `10.40.025.300.100.100` Create a depreciation profile with the mid-quarter convention — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.300.100.200` View the depreciation profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update fixed assets details in Dynamics 365 Finance (10.40.025.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Users can update fixed asset details such as location, responsible party, status, and custom attributes. Dynamics 365 maintains audit trails for all changes and ensures updates are reflected in financial and operational modules.

#### Update fixed asset details in Dynamics 365 Finance (10.40.025.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, maintain a fixed asset's descriptive and management details (name, responsible worker, type, and related attributes) as the asset changes during its active life.

Test cases:

- `10.40.025.400.100.100` Update fixed asset details — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.400.100.200` View the updated fixed asset — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a work order to start up an asset in Dynamics 365 Supply Chain Management (10.40.025.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Work order types
- Menu item: $mi=EntAssetWorkOrderType
- Functional area: Functional areas > Finance > Accounting > Asset financials

In Dynamics 365 Supply Chain Management, users can initiate asset activation through work orders. This process links asset commissioning or startup activities to maintenance or production work orders, ensuring that assets are properly set up, tested, and recorded as active in the system.

#### Set up a work order type to commission (start up) an asset in Dynamics 365 Supply Chain Management (10.40.025.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Work order types
- Menu item: $mi=EntAssetWorkOrderType
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Work order types page in Asset management, create the work order type used to commission and start up a maintenance asset, including its cost type, lifecycle model, and mandatory fault registration. Startup itself is then executed as a work order of this type against the asset.

Test cases:

- `10.40.025.500.100.100` Create a work order type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.025.500.100.200` View the work order type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain work order lifecycle model in Dynamics 365 Supply Chain Management (10.40.025.500.510)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Lifecycle models
- Menu item: EntAssetWorkOrderLifecycleModel
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create, review, update, or remove work order lifecycle model setup using the captured Work order lifecycle models page. Work order lifecycle models define the permitted sequence of states for different kinds of maintenance work. They translate an organization's maintenance workflow into a controlled progression, allowing a detailed preventive-maintenance process to use more stages than an urgent corrective process that may already be complete when recorded.

Before configuration, define the work order lifecycle states and agree which transitions, controls, and responsibilities apply to each maintenance process. Build models that are specific enough to govern meaningful differences without creating unnecessary variants. Associate each work order type with the appropriate lifecycle model and align states with Project management and accounting stages where work order jobs use project accounting.

Lifecycle models control how work orders progress through creation, planning, scheduling, execution, completion, and related updates. Validate each model by creating a work order of the associated type and moving it through every intended transition, including any automatic state updates caused by scheduling or completion. Review models when maintenance governance, work order types, project-stage mappings, automation, or approval responsibilities change, because an incorrect sequence can block work or allow premature completion.

Test cases:

- `10.40.025.500.510.100` Create work order lifecycle model — Perform the profile-supported operation **Create work order lifecycle model** on the cached Work order lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.510.200` Update work order lifecycle model — Perform the profile-supported operation **Update work order lifecycle model** on the cached Work order lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.510.300` View work order lifecycle model — Perform the profile-supported operation **View work order lifecycle model** on the cached Work order lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.510.400` Lifecycle state updates — Perform the profile-supported operation **Lifecycle state updates** on the cached Work order lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.510.500` Remove — Perform the profile-supported operation **Remove** on the cached Work order lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain work order service level in Dynamics 365 Supply Chain Management (10.40.025.500.520)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Service level
- Menu item: EntAssetWorkOrderServiceLevel
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create, review, update, or remove work order service level setup using the captured Work order service levels page. Work order service levels define reusable service commitments for maintenance work orders. They let an organization classify the expected urgency or service expectation of work and provide an input to scheduled execution, where the allowable completion interval can be made more or less specific for planning.

Agree the service-level structure, naming convention, ownership, and intended use before creating values. Keep levels distinct enough that planners and requesters interpret them consistently, and coordinate them with work order types, asset priorities, maintenance policies, and scheduled-execution rules. Avoid creating multiple labels that imply the same commitment or values that cannot be supported by workforce capacity.

Service levels are selected on work orders and influence how maintenance work is planned and dispatched when scheduled execution is configured. Validate by creating representative urgent and routine work orders, assigning the intended service level, and confirming that the resulting execution window and planner interpretation match policy. Review the values and related scheduling rules when service commitments, asset criticality, operating calendars, or maintenance capacity change, because inconsistent levels can distort priorities and expected completion dates.

Test cases:

- `10.40.025.500.520.100` Create work order service level — Perform the profile-supported operation **Create work order service level** on the cached Work order service levels page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.520.200` Update work order service level — Perform the profile-supported operation **Update work order service level** on the cached Work order service levels page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.520.300` View work order service level — Perform the profile-supported operation **View work order service level** on the cached Work order service levels page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.520.400` Delete work order service level — Perform the profile-supported operation **Delete work order service level** on the cached Work order service levels page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain work order type in Dynamics 365 Supply Chain Management (10.40.025.500.530)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Work order types
- Menu item: EntAssetWorkOrderType
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create, review, update, or remove work order type setup using the captured Work order types page. Work order types categorize maintenance work and connect each category to the workflow that governs it. Organizations can distinguish preventive, corrective, emergency, service, or other work patterns and associate each type with an appropriate work order lifecycle model.

Before configuration, define the maintenance categories that require different handling, establish the lifecycle models and states, and agree naming and ownership. Select a model whose state sequence matches the intended process: a comprehensive preventive-maintenance type might need planning and scheduling stages, while an urgent corrective type may use a shorter lifecycle. Coordinate the design with project setup and any billing requirements where work order jobs are tracked or charged through projects.

Work order types are selected when work orders are created and influence lifecycle progression, planning, reporting, and related project behavior. The deliverable graph identifies them as prerequisites for maintenance execution. Validate each type by creating a representative work order and completing its intended lifecycle, including scheduling and cost processing where applicable. Review types when maintenance strategies, workflows, project relationships, or service offerings change.

Test cases:

- `10.40.025.500.530.100` Create work order type — Perform the profile-supported operation **Create work order type** on the cached Work order types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.530.200` Update work order type — Perform the profile-supported operation **Update work order type** on the cached Work order types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.530.300` View work order type — Perform the profile-supported operation **View work order type** on the cached Work order types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.40.025.500.530.400` Delete work order type — Perform the profile-supported operation **Delete work order type** on the cached Work order types page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and configure work order lifecycle state in Dynamics 365 Supply Chain Management (10.40.025.500.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Lifecycle states
- Menu item: EntAssetWorkOrderLifecycleState
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the captured Work order lifecycle state surface to create and configure work order lifecycle state in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.40.025.500.710.100` Create work order lifecycle state — Prerequisite: open the cached Work order lifecycle state page and perform one profile-supported objective: Create work order lifecycle state. Do not infer continuation beyond captured controls.
- `10.40.025.500.710.200` View work order lifecycle state — Prerequisite: open the cached Work order lifecycle state page and perform one profile-supported objective: View work order lifecycle state. Do not infer continuation beyond captured controls.
- `10.40.025.500.710.300` Delete work order lifecycle state — Prerequisite: open the cached Work order lifecycle state page and perform one profile-supported objective: Delete work order lifecycle state. Do not infer continuation beyond captured controls.

## Maintain asset leases (10.40.035.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3 Perform fixed-asset accounting
- Functional area: Business process catalog > Acquire to dispose

This process covers the ongoing management of asset lease records, including updating lease terms, tracking payment schedules, handling modifications, and managing lease renewals or terminations. The system supports compliance with accounting standards and provides audit trails for all lease-related changes.

### Extend an asset lease in Dynamics 365 Finance (10.40.035.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

For organizations that adhere to ASC 842 or IFRS 16, a lease is remeasured to reflect a change in the present value of the future minimum lease payments (PVFMLP). If the PVFMLP increases, the journal entry that is created will be a debit to the right-of-use (ROU) asset account and a credit to the lease liability account for the difference between the new PVFMLP and the previous PVFMLP. If the PVFMLP decreases, the journal entry will be a debit to the lease liability account and a credit to the ROU asset account for the difference. If the adjustment decreases the ROU asset past 0 (zero), the remainder is credited to the gain on lease modification posting account that is specified on the Lease posting accounts page. The system accounts for these transactions and other adjustment entries, such as classification changes, initial direct costs, lease incentives, prepayments, and dismantling costs that arise from lease modifications.

#### Extend an asset lease in Dynamics 365 Finance (10.40.035.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, extend an asset lease by changing its useful life / lease term, so the payment schedule and right-of-use asset are recalculated over the longer period.

Test cases:

- `10.40.035.100.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.035.100.100.200` Extend the asset lease term — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Modify asset lease terms in Dynamics 365 Finance (10.40.035.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Asset leasing allows leases to be adjusted if the lease terms are modified, the lease is extended, or if there are additional circumstances under which a lease requires an adjustment. Lease adjustments are posted to increase or decrease right-of-use asset and lease liability. The adjustment process takes carryover ending balances of liability amortization and asset balance at the adjustment date. When a lease is linked to fixed asset, the right-of-use adjustment is posted using the ID that's assigned in Fixed assets.

#### Modify asset lease terms in Dynamics 365 Finance (10.40.035.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, modify an asset lease's terms (for example the implicit rate or leasing convention), so the lease liability and right-of-use asset reflect the revised terms.

Test cases:

- `10.40.035.200.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.035.200.100.200` Modify the asset lease terms — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Update asset lease details in Dynamics 365 Finance (10.40.035.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Updating asset lease details in Dynamics 365 Finance covers changes to non-financial information such as asset location, responsible party, or descriptive fields, as well as minor financial adjustments. The system ensures all updates are logged, and relevant schedules or reports are refreshed as needed.

#### Configure update fields for the asset lease import framework in Dynamics 365 Supply Chain Management (10.40.035.300.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset leasing
- Products: Supply Chain Management
- Menu path: Asset leasing > Lease import framework > Setup > Update fields selection
- Menu item: &mi=Display:AssetLeaseUpdateLeaseSelection
- Functional area: Functional areas > Finance > Accounting > Asset financials

Configure and maintain Asset leasing > Lease import framework > Setup > Update fields selection for the parent scenario.

Test cases:

- `10.40.035.300.020.100` Add a field to the asset lease update selection — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.035.300.020.200` View asset lease update fields — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.035.300.020.300` Remove a field from the asset lease update selection — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Update asset lease details in Dynamics 365 Finance (10.40.035.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, maintain an asset lease's descriptive and management details as the lease changes during its active life.

Test cases:

- `10.40.035.300.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.035.300.100.200` Update the asset lease details — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

## Make payments on asset leases (10.40.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3 Perform fixed-asset accounting
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 automates and tracks lease payment schedules, generating payment proposals and integrating with accounts payable for processing. The system posts payments, updates lease liabilities, and provides reporting on outstanding and completed payments.

### Make payments on long-term asset leases in Dynamics 365 Finance (10.40.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Dynamics 365 Finance enables users to manage and automate payments for long-term asset leases by generating scheduled payment entries based on lease agreements. The system calculates payment amounts, posts them to the appropriate accounts, and updates lease liability and right-of-use asset balances. Payment schedules, accruals, and amortization are tracked for compliance with accounting standards.

#### Make payments on a long-term asset lease in Dynamics 365 Finance (10.40.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

On the Lease books page, process the scheduled payments on a long-term (capitalized) asset lease so the lease liability is reduced and interest expense is recorded each period.

Test cases:

- `10.40.060.100.100.100` View the asset lease and payment schedule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.100.100.200` Record a long-term lease payment — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.100.100.300` View recorded lease payments — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Make variable payments on asset leases in Dynamics 365 Finance (10.40.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Index rate types
- Menu item: $mi=AssetLeaseIndexRateType
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

If lease payments depend on an index, the index rate types can be added and maintained in the system.  Variable lease payments are produced by an index revaluation under ASC 842, ASC 840, and IAS 17 leases. The index rate revaluation process uses the most recent index rate from the date of revaluation.

#### Set up index rate types for variable asset lease payments in Dynamics 365 Finance (10.40.060.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Index rate types
- Menu item: $mi=AssetLeaseIndexRateType
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

On the Index rate types page, define the index rate type and its rates used to calculate variable (index-linked) asset lease payments, so payments adjust when the referenced index changes.

Test cases:

- `10.40.060.200.100.100` Create an index rate type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.200.100.200` Add an index rate for the type — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.200.100.300` View index rates — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Make payments and record expenses for low value leases in Dynamics 365 Finance (10.40.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Dynamics 365 Finance allows users to process payments and record expenses for low value leases, typically using simplified accounting treatment. Payments are scheduled or entered as incurred, and expenses are recognized directly in the income statement without capitalization of right-of-use assets.

#### Make payments and record expenses for a low-value asset lease in Dynamics 365 Finance (10.40.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

On the Lease books page, process payments for a low-value asset lease that is expensed rather than capitalized, so payments are recorded directly as lease expense.

Test cases:

- `10.40.060.400.100.100` View the asset lease and payment schedule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.400.100.200` Record a low-value lease payment — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.400.100.300` View recorded lease payments — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Make payments and record expenses for short-term leases in Dynamics 365 Finance (10.40.060.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Dynamics 365 Finance supports the management of short-term leases by allowing users to process payments and record expenses without capitalizing the lease. Payments are tracked, and expenses are recognized as incurred, in line with accounting standards for short-term leases.

#### Make payments and record expenses for a short-term asset lease in Dynamics 365 Finance (10.40.060.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

On the Lease books page, process payments for a short-term asset lease that is expensed rather than capitalized, so payments are recorded directly as lease expense.

Test cases:

- `10.40.060.500.100.100` View the asset lease and payment schedule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.500.100.200` Record a short-term lease payment — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.060.500.100.300` View recorded lease payments — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Revalue and adjust assets (10.40.090.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3.4 Process and record fixed-asset adjustments, enhancements, revaluations, and transfers
- Functional area: Business process catalog > Acquire to dispose

This process allows users to revalue fixed assets based on market value, impairment, or other adjustments. Dynamics 365 supports revaluation journals, impairment postings, and adjustment tracking, ensuring compliance with accounting standards and accurate financial reporting.

### Reclassify a fixed asset in Dynamics 365 Finance (10.40.090.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Assets which may assigned to a particular fixed asset group may need to be reclassified based on new ledger posting requirements. For example, Company A has one fixed asset group titled VEHICLES to capture cars and semi-trucks. At the end of the month, the controller of Company A decides to create a second fixed asset group titled TRUCKS. The TRUCKS fixed asset group will have new ledger postings and the system allows the user to reclassify any trucks in the VEHICLES fixed asset group to the TRUCKS fixed asset group an automatically update future postings.

#### Reclassify a fixed asset by changing its fixed asset group in Dynamics 365 Finance (10.40.090.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, use Change fixed asset group to move a fixed asset from one fixed asset group to another, reclassifying the asset and updating its group-driven defaults.

Test cases:

- `10.40.090.100.100.100` Reclassify the fixed asset to a new group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.100.100.200` View the reclassified fixed asset — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Write down fixed asset values in Dynamics 365 Finance (10.40.090.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Fixed asset revaluations can be captured as an individual line-level transaction within a fixed asset journal record. The corresponding accounts associated with the transaction will populate based on the preconfigured fixed asset posting profile.

#### Write down fixed asset values with a fixed asset journal in Dynamics 365 Finance (10.40.090.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, post a write-down transaction that reduces the net book value of a fixed asset on the selected book.

Test cases:

- `10.40.090.200.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.200.100.200` Add a Write down journal line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.200.100.300` Post the fixed asset journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.200.100.400` View the fixed asset journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Write up fixed asset values in Dynamics 365 Finance (10.40.090.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Revaluations associated with any upgrades or enhancements to a fixed asset record will be processed via a fixed asset transaction journal. Depending on the scenario, the user can process a revaluation transaction or re-acquire the original fixed asset to update the FBV.

#### Write up fixed asset values with a fixed asset journal in Dynamics 365 Finance (10.40.090.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, post a write-up transaction that increases the net book value of a fixed asset on the selected book.

Test cases:

- `10.40.090.300.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.300.100.200` Add a Write up journal line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.300.100.300` Post the fixed asset journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.300.100.400` View the fixed asset journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record a fixed asset impairment in Dynamics 365 Finance (10.40.090.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Fixed asset revaluation transactions can be generated as an individual fixed asset line item on a fixed asset journal. To accurately reflect a decrease to the fixed asset's FMV, a value in the 'Credit' field would be populated.

#### Record a fixed asset impairment with a fixed asset journal in Dynamics 365 Finance (10.40.090.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, post an impairment transaction that reduces a fixed asset's carrying value to its recoverable amount when the asset is impaired.

Test cases:

- `10.40.090.400.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.400.100.200` Add a Impairment journal line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.400.100.300` Post the fixed asset journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.400.100.400` View the fixed asset journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reverse a fixed asset revaluation in Dynamics 365 Finance (10.40.090.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Fixed asset revaluation transactions can be generated as an individual fixed asset line item on a fixed asset journal. To accurately reflect a decrease to the fixed asset's FMV, a value in the 'Debit' field would be populated.

#### Reverse a fixed asset revaluation with a fixed asset journal in Dynamics 365 Finance (10.40.090.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, post a reversing transaction that backs out a prior revaluation (write-up) so the fixed asset returns to its pre-revaluation value on the selected book.

Test cases:

- `10.40.090.500.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.500.100.200` Add a Revaluation reversal journal line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.500.100.300` Post the fixed asset journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.500.100.400` View the fixed asset journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform index revaluation for asset leases in Dynamics 365 Finance (10.40.090.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Index rate types
- Menu item: $mi=AssetLeaseIndexRateType
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance supports index revaluation for asset leases, allowing users to adjust lease liabilities and right-of-use assets based on changes in indices (e.g., CPI). The system recalculates payment schedules and updates financial records accordingly.

#### Perform index revaluation for asset leases in Dynamics 365 Finance (10.40.090.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Index rate types
- Menu item: $mi=AssetLeaseIndexRateType
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Index rate types page, maintain the index rates used to revalue index-linked asset leases, so a new index rate triggers revaluation of the lease liability and right-of-use asset.

Test cases:

- `10.40.090.600.100.100` Create an index rate type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.600.100.200` Add a revised index rate — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.600.100.300` View index rates — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record a right-of-use asset lease impairment in Dynamics 365 Finance (10.40.090.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Recording a right-of-use asset lease impairment in Dynamics 365 Finance enables users to recognize impairment losses on leased assets. The system posts impairment entries, adjusts lease balances, and updates depreciation schedules in compliance with accounting standards.

#### Record a right-of-use asset lease impairment in Dynamics 365 Finance (10.40.090.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, record an impairment of a right-of-use asset lease so the ROU asset's carrying value is reduced to its recoverable amount.

Test cases:

- `10.40.090.700.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.090.700.100.200` Record the ROU asset impairment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

## Depreciate assets (10.40.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.3.6 Calculate and record depreciation expense
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 automates asset depreciation based on configured schedules, methods, and useful lives. The system posts periodic depreciation entries to the general ledger, updates asset book values, and provides detailed reporting for compliance and analysis.

### Record extraordinary depreciation for fixed assets in Dynamics 365 Finance (10.40.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

For any asset which is extended past its normal wear and tear, the overall service life associated with that asset record must be updated to ensure accurate depreciation calculations.

#### Record extraordinary depreciation for fixed assets in Dynamics 365 Finance (10.40.100.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, run an extraordinary depreciation proposal to record a one-off, non-scheduled depreciation charge against selected fixed assets and books.

Test cases:

- `10.40.100.100.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.100.100.200` Run the Extraordinary depreciation proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.100.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.100.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record fixed asset depreciation for multiple legal entities in Dynamics 365 Finance (10.40.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Fixed assets can be depreciated by utilizing a variety of different depreciation methods which may differ between legal entities. Despite this, depreciation proposals and proposed entries can be generated for multiple legal entities at once thus expediting the entry process.

#### Record fixed asset depreciation for multiple legal entities in Dynamics 365 Finance (10.40.100.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Run the depreciation proposal in the Fixed asset journal for each legal entity that owns fixed assets, so scheduled depreciation is recorded consistently across companies.

Test cases:

- `10.40.100.200.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.200.100.200` Run the Depreciation proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.200.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.200.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use depreciation proposals to depreciate fixed assets in Dynamics 365 Finance (10.40.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Similarly to fixed asset acquisitions, fixed asset depreciation transactions can be automatically created via proposal functionality. Depreciation proposals are useful as the user can avoid the task of manually creating all depreciation entries. Depreciation entry values are calculated based on the depreciation profile, placed in service date, and NBV.

#### Use depreciation proposals to depreciate fixed assets in Dynamics 365 Finance (10.40.100.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, use the depreciation proposal to automatically generate scheduled depreciation lines for the selected assets and books, then post the journal.

Test cases:

- `10.40.100.300.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.300.100.200` Run the Depreciation proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.300.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.300.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Generate depreciation of assets in Dynamics 365 Business Central (10.40.100.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

Similarly to fixed asset acquisitions, fixed asset depreciation transactions can be automatically created via proposal functionality. Depreciation proposals are useful as the user can avoid the task of manually creating all depreciation entries. Depreciation entry values are calculated based on the depreciation profile, placed in service date, and NBV.

### Record special depreciation allowance for fixed assets in Dynamics 365 Finance (10.40.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance supports special depreciation allowances, enabling users to record additional depreciation for qualifying assets under specific tax or regulatory provisions. The system posts the allowance, updates asset values, and maintains compliance with reporting requirements.

#### Record a special depreciation allowance for fixed assets in Dynamics 365 Finance (10.40.100.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, run a special depreciation allowance (bonus depreciation) proposal to record the additional first-year deduction on eligible fixed assets.

Test cases:

- `10.40.100.400.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.400.100.200` Run the Special depreciation allowance proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.400.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.400.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record depreciation for finance leases in Dynamics 365 Finance (10.40.100.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance calculates and posts depreciation for assets acquired under finance leases, recognizing right-of-use assets and lease liabilities. Depreciation is scheduled according to lease terms and accounting standards, with entries posted to the general ledger.

#### Record depreciation for finance leases in Dynamics 365 Finance (10.40.100.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Record scheduled depreciation of the right-of-use asset for a finance-lease-classified asset lease, so the ROU asset is amortized over the lease term.

Test cases:

- `10.40.100.500.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.500.100.200` Run the Depreciation proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.500.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.500.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record depreciation for operation leases in Dynamics 365 Finance (10.40.100.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance supports depreciation for assets under operation leases, recognizing expenses according to lease terms and accounting standards. The system tracks lease payments and posts depreciation or expense entries as required.

#### Record depreciation for operating leases in Dynamics 365 Finance (10.40.100.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Record scheduled depreciation of the right-of-use asset for an operating-lease-classified asset lease, so the ROU asset is amortized in line with the operating-lease expense pattern.

Test cases:

- `10.40.100.600.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.600.100.200` Run the Depreciation proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.600.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.600.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record fixed asset depreciation adjustments in Dynamics 365 Finance (10.40.100.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows users to record adjustments to fixed asset depreciation, such as changes in useful life, residual value, or correction of errors. The system recalculates depreciation schedules and posts adjustment entries to the general ledger.

#### Record fixed asset depreciation adjustments in Dynamics 365 Finance (10.40.100.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, record a depreciation adjustment to correct previously posted depreciation on a fixed asset book.

Test cases:

- `10.40.100.700.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.700.100.200` Run the Depreciation adjustment proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.700.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.700.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Depreciate rental fleet assets in Dynamics 365 Supply Chain Management (10.40.100.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Finance > Accounting > Asset financials

### Record asset lease depreciation adjustments in Dynamics 365 Finance (10.40.100.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance supports adjustments to asset lease depreciation, allowing users to update schedules and values due to lease modifications, impairments, or other events. The system recalculates depreciation and posts adjustment entries to the general ledger.

#### Record asset lease depreciation adjustments in Dynamics 365 Finance (10.40.100.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Record a depreciation adjustment for a right-of-use asset lease to correct previously posted ROU asset depreciation.

Test cases:

- `10.40.100.800.100.100` Create a fixed asset journal for depreciation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.800.100.200` Run the Depreciation adjustment proposal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.800.100.300` Post the depreciation journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.100.800.100.400` View the depreciation journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Insure assets (10.40.200.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3.2 Maintain fixed-asset master data files
- Functional area: Business process catalog > Acquire to dispose

This process involves tracking insurance coverage for fixed assets, including policy details, coverage periods, and renewal dates. Dynamics 365 allows users to attach insurance documents, set reminders for renewals, and report on coverage status.

### Insure a fixed asset in Dynamics 365 Finance (10.40.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance enables organizations to record and manage insurance details for fixed assets. Users can attach insurance policies to assets, track coverage amounts, renewal dates, and policy documents. The system can generate reminders for upcoming renewals and provide reporting on insured asset values and policy status.

#### Insure a fixed asset in Dynamics 365 Finance (10.40.200.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, record insurance details for a fixed asset through its valuations so the asset's insured value and replacement cost are tracked against the asset group's insurance factors.

Test cases:

- `10.40.200.100.100.100` Record insurance details for the fixed asset — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.200.100.100.200` View the fixed asset insurance details — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Insure an asset lease in Dynamics 365 Finance (10.40.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows users to associate insurance policies with leased assets, including finance and operating leases. The system tracks policy details, coverage periods, and renewal dates, ensuring compliance with lease terms and risk management requirements.

#### Insure an asset lease in Dynamics 365 Finance (10.40.200.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, record insurance details for an asset lease so the leased asset's insured value is tracked alongside the lease.

Test cases:

- `10.40.200.200.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.200.200.100.200` Record insurance details for the asset lease — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Insure assets manually in Dynamics 365 Finance in Dynamics 365 Finance (10.40.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Supply Chain Management allows users to manually record insurance information for assets, including policy numbers, coverage amounts, and renewal dates. Manual entry supports assets not managed through automated workflows, providing flexibility for unique or non-standard insurance arrangements.

#### Insure fixed assets manually in Dynamics 365 Finance (10.40.200.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, manually maintain insurance values for fixed assets when insured amounts are not derived automatically from the asset group's insurance factors.

Test cases:

- `10.40.200.300.100.100` Manually record an insured value — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.200.300.100.200` View the manual insurance value — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Transfer assets (10.40.300.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.3.4 Process and record fixed-asset adjustments, enhancements, revaluations, and transfers
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 supports asset transfers between locations, departments, or legal entities. The system manages transfer approvals, updates asset records, and posts necessary financial entries to reflect the transfer.

### Move an asset to another functional location in Dynamics 365 Supply Chain Management (10.40.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Active assets
- Menu item: $mi=EntAssetObjectTableActive
- Functional area: Functional areas > Operations > Production > Maintenance

Dynamics 365 Supply Chain Management allows users to move assets between functional locations, such as warehouses, plants, or operational sites. The process updates the asset’s location, responsible party, and associated operational data, ensuring accurate tracking for maintenance, inventory, and operational reporting.

#### Move a maintenance asset to another functional location in Dynamics 365 Supply Chain Management (10.40.300.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Assets > Active assets
- Menu item: $mi=EntAssetObjectTableActive
- Functional area: Functional areas > Operations > Production > Maintenance

In Asset management, use the Move asset action on Active assets to reassign a maintenance asset to a different functional location so the asset's location hierarchy, responsible workers, and maintenance scheduling follow the new location.

Test cases:

- `10.40.300.100.100.100` Reassign the maintenance asset to a new functional location — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.100.100.200` View the maintenance asset location — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Move an asset to another functional location in Dynamics 365 Field Service (10.40.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

### Move a fixed asset to a new location in Dynamics 365 Finance (10.40.300.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance enables users to update the location of fixed assets, reflecting changes in physical placement, responsible department, or operational site. The system maintains a history of location changes and ensures financial and operational records are updated for accurate reporting and compliance.

#### Move a fixed asset to a new location in Dynamics 365 Finance (10.40.300.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, change a fixed asset's Location to a value defined in Fixed asset locations, so the asset's physical location is updated for tracking and reporting.

Test cases:

- `10.40.300.300.100.100` Change the fixed asset location — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.300.100.200` View the fixed asset location — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Transfer a fixed asset to another legal entity in Dynamics 365 Finance (10.40.300.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance supports the transfer of fixed assets between legal entities, including asset disposal in the sending entity and acquisition in the receiving entity. The process ensures proper accounting, asset ID management, and adjustment of depreciation schedules, maintaining compliance and auditability.

#### Transfer a fixed asset to another legal entity with a fixed asset journal in Dynamics 365 Finance (10.40.300.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, use Post and transfer to dispose of a fixed asset in the source legal entity and acquire it in the destination legal entity, recording the intercompany fixed asset transfer.

Test cases:

- `10.40.300.400.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.400.100.200` Add the transfer line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.400.100.300` Post and transfer the fixed asset — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.400.100.400` View the transfer — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Transfer an asset lease to another legal entity in Dynamics 365 Finance (10.40.300.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows for the transfer of asset leases between legal entities, updating lease terms, payment schedules, and asset histories. The system supports both finance and operating leases, ensuring accurate financial reporting and compliance with lease agreements.

#### Transfer an asset lease to another legal entity in Dynamics 365 Finance (10.40.300.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, transfer an asset lease to another legal entity so the lease liability and right-of-use asset are recorded in the destination company.

Test cases:

- `10.40.300.500.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.500.100.200` Transfer the asset lease to a new legal entity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Update financial dimensions for a fixed asset in Dynamics 365 Finance (10.40.300.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance enables users to update financial dimensions (such as cost center, department, or project) for fixed assets. This ensures accurate allocation of asset costs, depreciation, and reporting across the organization, supporting financial analysis and compliance.

#### Update financial dimensions for a fixed asset in Dynamics 365 Finance (10.40.300.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Fixed assets > Fixed assets
- Menu item: $mi=AssetTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets page, maintain the financial dimensions (for example Department, Cost center, Business unit) that default onto the fixed asset's transactions.

Test cases:

- `10.40.300.600.100.100` Update the fixed asset financial dimensions — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.600.100.200` View the fixed asset financial dimensions — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update financial dimensions for an asset lease in Dynamics 365 Finance (10.40.300.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows users to update financial dimensions for asset leases, ensuring lease costs and payments are allocated correctly across cost centers, departments, or projects. This supports accurate financial reporting and analysis.

#### Update financial dimensions for an asset lease in Dynamics 365 Finance (10.40.300.700.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, maintain the financial dimensions that default onto an asset lease's postings (lease liability, interest, and right-of-use asset depreciation).

Test cases:

- `10.40.300.700.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.300.700.100.200` Update the asset lease financial dimensions — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Transfer assets into the rental fleet in Dynamics 365 Supply Chain Management (10.40.300.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Asset financials

Transfer eligible organizational assets into the rental fleet while retaining asset identity, financial, and lifecycle traceability.

## Improve assets (10.40.400.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.3.3.4 Process and record fixed-asset adjustments, enhancements, revaluations, and transfers
- Functional area: Business process catalog > Acquire to dispose

This process allows users to capitalize improvements or major repairs to existing assets. Dynamics 365 supports adding value to assets, updating depreciation schedules, and tracking improvement history for compliance and analysis.

### Create fixed asset additions for fixed asset improvements in Dynamics 365 Finance (10.40.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows users to record improvements to fixed assets by creating asset additions. These additions can be linked to the original asset, increasing its value and potentially extending its useful life. The system supports tracking of improvement costs, updating depreciation schedules, and maintaining audit trails for all asset changes.

#### Create fixed asset additions for improvements with a fixed asset journal in Dynamics 365 Finance (10.40.400.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, post an acquisition adjustment that capitalizes an improvement to an existing fixed asset, increasing the asset's cost basis on the selected book.

Test cases:

- `10.40.400.100.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.100.100.200` Add a Acquisition adjustment journal line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.100.100.300` Post the fixed asset journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.100.100.400` View the fixed asset journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use the Adjustment wizard to make improvements to an asset lease in Dynamics 365 Finance (10.40.400.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance provides an Adjustment wizard for asset leases, enabling users to record improvements or changes to leased assets. The wizard guides users through updating lease terms, asset values, and payment schedules, ensuring compliance with accounting standards and accurate financial reporting.

#### Record an improvement to an asset lease with the Adjustment wizard in Dynamics 365 Finance (10.40.400.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, record a leasehold improvement to an asset lease so the right-of-use asset value is increased for the capitalized improvement.

Test cases:

- `10.40.400.200.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.200.100.200` Record the leasehold improvement — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Manually use a fixed asset journal to record improvement values in Dynamics 365 Finance (10.40.400.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance enables users to manually record asset improvements using fixed asset journals. Users can enter improvement costs, adjust asset values, and update depreciation schedules. The system maintains a detailed audit trail of all journal entries and supports flexible accounting for various improvement scenarios.

#### Manually record fixed asset improvement values with a fixed asset journal in Dynamics 365 Finance (10.40.400.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Journal entries > Fixed assets journal
- Menu item: $mi=LedgerJournalTableAssets
- Functional area: Functional areas > Finance > Accounting > Asset financials

In the Fixed asset journal, manually post an acquisition adjustment to record improvement values on a fixed asset when the improvement is entered directly rather than through an addition proposal.

Test cases:

- `10.40.400.300.100.100` Create a fixed asset journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.300.100.200` Add a Acquisition adjustment journal line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.300.100.300` Post the fixed asset journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.300.100.400` View the fixed asset journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually use an asset lease journal to record improvement values in Dynamics 365 Finance (10.40.400.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 Finance allows users to manually record improvements to leased assets using asset lease journals. Users can enter improvement costs, adjust lease asset values, and update payment schedules. The system ensures all changes are tracked and reflected in financial statements.

#### Manually record asset lease improvement values in Dynamics 365 Finance (10.40.400.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, manually record improvement values on an asset lease so the right-of-use asset reflects the capitalized improvement.

Test cases:

- `10.40.400.400.100.100` View the asset lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.40.400.400.100.200` Manually record the lease improvement value — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Refurbish rental fleet assets in Dynamics 365 Supply Chain Management (10.40.400.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Maintenance

Plan and record major refurbishment that improves the condition, capability, or useful life of rental fleet assets.
