# Define asset strategy (10.05.000.000)

End-to-end process: **Acquire to dispose** (10.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.1 Plan and acquire assets
- Functional area: Business process catalog > Acquire to dispose


## Classify assets (10.05.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.1.1 Develop property strategy and long term vision
- Functional area: Business process catalog > Acquire to dispose

Classifying assets means organizing and categorizing assets based on specific criteria such as type, usage, value, location, or lifecycle stage. This helps organizations manage, track, and report on their assets more effectively.

Common asset classifications include:
- Tangible vs. Intangible (e.g., machinery vs. patents)
- Current vs. Non-current (e.g., inventory vs. buildings)
- IT assets, Facilities, Vehicles, etc.
- Depreciation categories for accounting purposes

How Dynamics 365 Supports Asset Classification Microsoft Dynamics 365, particularly in modules like Dynamics 365 Finance and Dynamics 365 Supply Chain Management, provides robust tools for asset classification:

Asset Types and Categories:

You can define asset types (e.g., equipment, vehicles) and assign them to categories. Categories can include depreciation profiles, useful life, and accounting rules.
- Fixed Asset Management: Allows classification by asset group, location, department, and responsible employee. Supports tagging assets with custom attributes for more granular classification.
- Hierarchical Structures: Assets can be grouped into parent-child relationships (e.g., a vehicle fleet with individual cars).
- Lifecycle Tracking: Tracks assets from acquisition to disposal, with classification updates at each stage.
- Reporting and Analytics: Enables filtering and reporting based on asset classifications for audits, budgeting, and compliance.

### Classify fixed assets in Dynamics 365 Finance (10.05.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset groups
- Menu item: $mi=AssetGroup
- Functional area: Functional areas > Finance > Accounting > Asset financials

#### Configure fixed asset reasons in Dynamics 365 Finance (10.05.010.100.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Asset reasons
- Menu item: &mi=Display:AssetReasons
- Functional area: Functional areas > Finance > Accounting > Asset financials

Configure and maintain Fixed assets > Setup > Asset reasons for the parent scenario.

Test cases:

- `10.05.010.100.020.100` Create fixed asset reason — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.100.020.200` View fixed asset reason — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.100.020.300` Update fixed asset reason — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.100.020.400` Delete fixed asset reason — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.100.020.500` Attempt to create fixed asset reason without default comment — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Set up fixed asset groups to classify fixed assets in Dynamics 365 Finance (10.05.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset groups
- Menu item: $mi=AssetGroup
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed asset groups page, create the groups used to classify fixed assets (for example BUILDINGS, COMP, MACH). Each group carries default posting layers, a capitalization threshold, insured/replacement cost factors, and the number sequence that auto-numbers assets in the group.

Test cases:

- `10.05.010.100.100.100` Create a fixed asset group — Create the approved unused fixed-asset group from the Dynamics 365 home page. Enter the approved group, Name and capitalization threshold, Save its header and reselect that exact group before setting approved asset/barcode autonumber flags. Use each distinct parent ReferenceGroup lookup to select its approved existing sequence code; never directly set a child Input because its own HasLookup property is absent. Read the applied code from the corresponding child Input, not the blank parent Value. Retain final settings Save, Refresh and exact-group comparisons. The initial Save/reselection follows the observed authoring route, not a claim it is universally mandatory. If later settings fail, report the saved partial header rather than creating it again. No sequence, asset or barcode record is created.
- `10.05.010.100.100.200` Assign depreciation books to the group — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.100.100.300` View a fixed asset group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a asset activity code in Dynamics 365 Finance (10.05.010.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Asset activity codes
- Menu item: AssetActivityCode
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Asset activity codes profile to create and configure a asset activity code in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.110.100` View asset activity code — Perform the profile-supported operation: View asset activity code. Do not infer continuation beyond captured controls.

#### Create and configure a fixed asset condition in Dynamics 365 Finance (10.05.010.100.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Fixed asset conditions
- Menu item: AssetConditions
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Fixed asset conditions profile to create and configure a fixed asset condition in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.120.100` View fixed asset condition — Perform the profile-supported operation: View fixed asset condition. Do not infer continuation beyond captured controls.

#### Create and configure a fixed assets provision type in Dynamics 365 Finance (10.05.010.100.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Fixed asset provision types
- Menu item: AssetReserveType
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Fixed assets provision types profile to create and configure a fixed assets provision type in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.130.100` View fixed assets provision type — Perform the profile-supported operation: View fixed assets provision type. Do not infer continuation beyond captured controls.

#### Create and configure a major type in Dynamics 365 Finance (10.05.010.100.140)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Major types
- Menu item: AssetMajorType
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Major types profile to create and configure a major type in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.140.100` View major type — Perform the profile-supported operation: View major type. Do not infer continuation beyond captured controls.

#### Create and configure a property group in Dynamics 365 Finance (10.05.010.100.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Property groups
- Menu item: AssetPropertyGroup
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Property groups profile to create and configure a property group in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.150.100` View property group — Perform the profile-supported operation: View property group. Do not infer continuation beyond captured controls.

#### Create and configure a sorting in Dynamics 365 Finance (10.05.010.100.160)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Sorting
- Menu item: AssetSorting
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Sorting profile to create and configure a sorting in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.160.100` View sorting — Perform the profile-supported operation: View sorting. Do not infer continuation beyond captured controls.
- `10.05.010.100.160.200` Create a sorting definition — Define a named value for an explicitly chosen fixed-asset sorting field and independently verify that same field and identification.

#### Create and configure a fixed asset group in Dynamics 365 Finance (10.05.010.100.170)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset groups
- Menu item: AssetGroup
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Fixed asset groups profile to create and configure a fixed asset group in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.170.100` Create fixed asset group — Perform the profile-supported operation: Create fixed asset group. Do not infer continuation beyond captured controls.
- `10.05.010.100.170.200` Update fixed asset group — Perform the profile-supported operation: Update fixed asset group. Do not infer continuation beyond captured controls.
- `10.05.010.100.170.300` View fixed asset group — Perform the profile-supported operation: View fixed asset group. Do not infer continuation beyond captured controls.
- `10.05.010.100.170.400` Books — Perform the profile-supported operation: Books. Do not infer continuation beyond captured controls.
- `10.05.010.100.170.500` Upload new image — Perform the profile-supported operation: Upload new image. Do not infer continuation beyond captured controls.

#### Create and configure a fixed asset statement row in Dynamics 365 Finance (10.05.010.100.180)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset statement > Fixed asset statement rows
- Menu item: AssetStatementRow
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Fixed asset statement rows profile to create and configure a fixed asset statement row in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.010.100.180.100` View fixed asset statement row — Perform the profile-supported operation: View fixed asset statement row. Do not infer continuation beyond captured controls.
- `10.05.010.100.180.200` Down — Perform the profile-supported operation: Down. Do not infer continuation beyond captured controls.

#### Create and configure a fixed asset determination rule in Dynamics 365 Finance (10.05.010.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Fixed assets > Business rules for fixed assets determination
- Menu item: &mi=Display:AssetRule
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create the rule header and select its organization-wide identifier. During discovery, ask how rule names, identifiers, and descriptions map to capitalization policy and who governs changes. Listen for overlapping rules, unclear ownership, and inconsistent organization-wide classifications.

Test cases:

- `10.05.010.100.200.100` Create a fixed asset determination rule — Use only the captured New, header fields, and Save controls.

#### Add procurement categories to a fixed asset determination rule in Dynamics 365 Finance (10.05.010.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Fixed assets > Business rules for fixed assets determination
- Menu item: &mi=Display:AssetRule
- Functional area: Functional areas > Finance > Accounting > Asset financials

Add a captured procurement-category child row to an existing determination rule. During discovery, ask which category branches the rule owns and how overlap is prevented. Listen for duplicate category coverage, parent-child ambiguity, and categories without accountable owners.

Test cases:

- `10.05.010.100.300.100` Add a procurement category to a fixed asset determination rule — Select the supplied rule, open the captured Procurement categories surface, invoke Add, enter the category, and invoke Save.

#### Create and configure fixed assets location in Dynamics 365 Finance (10.05.010.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Fixed asset locations
- Menu item: AssetLocation
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the captured Fixed assets locations setup surface to configure setup data for Classify fixed assets in Dynamics 365 Finance.

Test cases:

- `10.05.010.100.310.100` View fixed assets location — Validate view fixed assets location using the profiled setup surface.
- `10.05.010.100.310.200` Clear — Validate clear using the profiled setup surface.
- `10.05.010.100.310.300` Map — Validate map using the profiled setup surface.
- `10.05.010.100.310.400` Open in Microsoft Office — Validate open in microsoft office using the profiled setup surface.

#### Add capitalization thresholds to a fixed asset determination rule in Dynamics 365 Finance (10.05.010.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Fixed assets > Business rules for fixed assets determination
- Menu item: &mi=Display:AssetRule
- Functional area: Functional areas > Finance > Accounting > Asset financials

Add a captured organization-wide capitalization threshold to an existing determination rule. During discovery, ask which currencies, effective dates, and threshold bands apply and who approves changes. Listen for overlapping dates, missing currencies, expired thresholds, and policy exceptions.

Test cases:

- `10.05.010.100.400.100` Add a capitalization threshold to a fixed asset determination rule — Select the supplied rule, open the captured Organization-wide rule surface, invoke Add threshold, enter captured threshold values, and invoke Save.

#### Create and configure acquisition method in Dynamics 365 Finance (10.05.010.100.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Acquisition methods
- Menu item: AssetAcquisitionMethod
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the captured Acquisition methods surface to create and configure acquisition method in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.05.010.100.610.100` Create acquisition method — Prerequisite: open the cached Acquisition methods page and perform one profile-supported objective: Create acquisition method. Do not infer continuation beyond captured controls.
- `10.05.010.100.610.200` Delete acquisition method — Prerequisite: open the cached Acquisition methods page and perform one profile-supported objective: Delete acquisition method. Do not infer continuation beyond captured controls.
- `10.05.010.100.610.300` View an acquisition method — Review the identifier and description of an existing acquisition classification without changing assets or acquisition transactions.

#### Maintain fixed asset location in Dynamics 365 Finance (10.05.010.100.920)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset attributes > Fixed asset locations
- Menu item: AssetLocation
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Fixed assets locations profile to maintain the fixed asset location setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `10.05.010.100.920.100` Update fixed asset location — Perform the profile-supported operation 'Update fixed asset location' for Fixed assets locations. Do not infer continuation beyond captured controls.
- `10.05.010.100.920.200` View fixed asset location — Perform the profile-supported operation 'View fixed asset location' for Fixed assets locations. Do not infer continuation beyond captured controls.
- `10.05.010.100.920.300` Map — Perform the profile-supported operation 'Map' for Fixed assets locations. Do not infer continuation beyond captured controls.

### Classify fixed assets in Dynamics 365 Business Central (10.05.010.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/fa-how-setup-general

### Classify asset leases in Dynamics 365 Finance (10.05.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease groups
- Menu item: $mi=AssetLeaseGroupTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Classifying asset leases in Dynamics 365 Finance involves identifying assets under lease agreements and assigning them to lease-specific asset groups. The system supports both finance and operating leases, with configuration of lease terms, payment schedules, and accounting treatment. Lease classification enables automated recognition of right-of-use assets, calculation of lease liabilities, and compliance with standards such as IFRS 16 and ASC 842. Leased assets are tracked separately from owned assets for reporting and audit purposes.

#### Set up lease groups to classify asset leases in Dynamics 365 Finance (10.05.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease groups
- Menu item: $mi=AssetLeaseGroupTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease groups page, create the lease groups used to classify asset leases so that leases inherit consistent posting and default accounting behavior. Lease groups are referenced when a lease book is created.

Test cases:

- `10.05.010.200.100.100` Create a lease group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.200.100.200` View a lease group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure expense type in Dynamics 365 Finance (10.05.010.200.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Finance
- Menu path: Asset leasing > Setup > Expense types
- Menu item: AssetLeaseExpenseTypeTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the captured Expense types surface to create and configure expense type in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.05.010.200.610.100` View expense type — Prerequisite: open the cached Expense types page and perform one profile-supported objective: View expense type. Do not infer continuation beyond captured controls.

### Classify assets in Dynamics 365 Supply Chain Management (10.05.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Asset types
- Menu item: $mi=EntAssetObjectType
- Functional area: Functional areas > Finance > Accounting > Asset financials

In Dynamics 365 Supply Chain Management, asset classification extends to operational assets such as equipment, tools, and machinery used in production, logistics, and maintenance. Assets are categorized by type, location, and usage, supporting inventory management, maintenance scheduling, and operational reporting. Classification enables integration with asset maintenance, procurement, and inventory modules, ensuring accurate tracking and lifecycle management.

#### Set up asset types to classify maintenance assets in Dynamics 365 Supply Chain Management (10.05.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Asset types
- Menu item: $mi=EntAssetObjectType
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Asset types page in Asset management, create the asset types that classify maintenance assets and carry default maintenance job types, counters, attribute types, condition assessments, and manufacturers/models.

Test cases:

- `10.05.010.300.100.100` Create an asset type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.300.100.200` Assign default maintenance job types — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.010.300.100.300` View an asset type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain asset type default in Dynamics 365 Supply Chain Management (10.05.010.300.510)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset types > Asset type defaults
- Menu item: EntAssetObjectTypeDefault
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create, review, update, or remove asset type default setup using the captured Asset type defaults page. Asset type defaults define reusable maintenance defaults for combinations of asset type, manufacturer, and model. They help newly created or maintained assets inherit the appropriate warranty context, spare parts, and maintenance plans instead of requiring those relationships to be assembled separately for every asset.

Create only the combinations needed by the equipment population, using the General section to establish the asset type, manufacturer, model, and vendor warranty relationship. Maintain the Spare parts and Maintenance plans sections with approved defaults, and use the combination-creation function carefully when generating multiple records. Prerequisites include asset types, manufacturers and models, warranty setup, released spare-part items, and maintenance plans.

The defaults are consumed when the matching equipment context is used, supporting consistent maintenance planning and parts selection. Validate with representative manufacturer and model combinations: confirm the intended warranty, spare parts, and plans are available for the matching asset and that unrelated defaults do not appear. Review combinations when equipment models, vendor warranties, recommended spare parts, or preventive-maintenance strategies change, and retire obsolete defaults without removing historical context needed for existing assets.

Test cases:

- `10.05.010.300.510.100` Create asset type default — Perform the profile-supported operation **Create asset type default** on the cached Asset type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.510.200` Update asset type default — Perform the profile-supported operation **Update asset type default** on the cached Asset type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.510.300` View asset type default — Perform the profile-supported operation **View asset type default** on the cached Asset type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.510.400` Create combinations — Perform the profile-supported operation **Create combinations** on the cached Asset type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.510.500` Delete asset type default — Perform the profile-supported operation **Delete asset type default** on the cached Asset type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain asset type in Dynamics 365 Supply Chain Management (10.05.010.300.520)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset types > Asset types
- Menu item: EntAssetObjectType
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create, review, update, or remove asset type setup using the captured Asset types page. Asset types provide the primary classification for maintainable assets and determine which maintenance structures can be used with them. Every asset requires an asset type, making this configuration the organizing layer for lifecycle behavior, maintenance job types, counters, attributes, condition assessments, manufacturers, and models.

Define stable asset-type names that reflect meaningful equipment categories, then associate the approved asset lifecycle model. Configure the Maintenance job types, Counters, Attribute types, Condition assessments, and Manufacturers and models sections for each category. Coordinate these relationships with asset type defaults, warranties, spare parts, and maintenance plans. Avoid types that are either so broad that controls lose meaning or so narrow that each asset becomes its own category.

Asset types are consumed during asset creation and constrain the maintenance data and activities available for that asset. The deliverable graph confirms them as prerequisites for asset setup, preventive maintenance, mobile maintenance, and related operational scenarios. Validate by creating representative assets for each type and confirming lifecycle states, job types, counters, attributes, condition templates, manufacturers, and models are available as designed. Review types when the equipment portfolio or maintenance strategy changes.

Test cases:

- `10.05.010.300.520.100` Create asset type — Perform the profile-supported operation **Create asset type** on the cached Asset types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.520.200` Update asset type — Perform the profile-supported operation **Update asset type** on the cached Asset types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.520.300` View asset type — Perform the profile-supported operation **View asset type** on the cached Asset types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.520.400` Manufacturers and models — Perform the profile-supported operation **Manufacturers and models** on the cached Asset types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.010.300.520.500` Asset type defaults — Perform the profile-supported operation **Asset type defaults** on the cached Asset types page. Stay within captured controls and stop at uninspected dialog boundaries.

### Classify assets in Dynamics 365 Field Service (10.05.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Service operations > Service delivery

## Define leasing policies (10.05.030.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- APQC: 10.1.1.3 Determine build, buy, or lease decision
- Functional area: Business process catalog > Acquire to dispose

Leasing policies in Dynamics 365 finance and operations apps govern the acquisition, management, and accounting of leased assets. The system supports both finance and operating leases, allowing configuration of lease terms, payment schedules, and accounting treatments in compliance with standards like IFRS 16 and ASC 842. Policies define approval workflows, lease classification, recognition of right-of-use assets, and automated posting of lease liabilities and expenses.

### Define lease books for GAAP in Dynamics 365 Finance (10.05.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Lease books contain the accounting policies that determine how a lease is accounted for.  When creating a lease book, select Generally Accepted Accounting Principles in the United States (US GAAP) as the Accounting Framework.

#### Define lease books for US GAAP (ASC 842) in Dynamics 365 Finance (10.05.030.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book that applies US GAAP (ASC 842) classification and posting for an asset lease, including book type, currency, lease group, fair value, useful life, and implicit rate.

Test cases:

- `10.05.030.100.100.100` Create a US GAAP (ASC 842) lease book — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.030.100.100.200` View a US GAAP (ASC 842) lease book — From the Dynamics 365 home page, open Asset leasing > Setup > Lease books. In the already approved active legal entity @company, select the existing Book type @bookType assigned to US GAAP (ASC 842). Expand General and compare Accounting framework with the approved @expectedAccountingFramework. This is a read-only setup review.

#### Configure an asset leasing book in Dynamics 365 Finance (10.05.030.100.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset leasing
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Books surface to configure an asset leasing book in Dynamics 365 Finance. Stay within captured controls and stop at uninspected dialog boundaries.

Test cases:

- `10.05.030.100.510.100` View lease book — From the Dynamics 365 home page, open Asset leasing > Setup > Lease books. Select the existing Book type @bookType in the already approved active legal entity @company. Compare its Description and General policy fields with the approved book configuration. Read existing settings only; do not create a lease, change book policies or run accounting.

### Define lease books for IFRS in Dynamics 365 Finance (10.05.030.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Lease books contain the accounting policies that determine how a lease is accounted for.  When creating a lease book, select International Financial Reporting Standard 16 (IFRS 16) as the Accounting Framework.

#### Define lease books for IFRS 16 in Dynamics 365 Finance (10.05.030.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book that applies IFRS 16 classification and posting for an asset lease, including book type, currency, lease group, fair value, useful life, and implicit rate.

Test cases:

- `10.05.030.200.100.100` Create a IFRS 16 lease book — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.030.200.100.200` View a IFRS 16 lease book — From the Dynamics 365 home page, open Asset leasing > Setup > Lease books. In the already approved active legal entity @company, select the existing Book type @bookType assigned to IFRS 16. Expand General and compare Accounting framework with the approved @expectedAccountingFramework. This is a read-only setup review.

### Define leasing policies in Dynamics 365 Finance (10.05.030.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

Defining leasing policies in Dynamics 365 Finance involves establishing organizational rules for lease classification, approval, recognition, and accounting. Policies cover finance and operating leases, lease term definitions, payment schedules, and compliance with standards such as GAAP. The system supports automated workflows for lease approval, buyout, renewal, and termination, and ensures consistent application of accounting treatments across all entities.

#### Configure asset leasing parameters in Dynamics 365 Finance (10.05.030.300.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset leasing
- Products: Finance
- Menu path: Asset leasing > Setup > Asset leasing parameters
- Menu item: &mi=Display:AssetLeasePostingAccounts
- Functional area: Functional areas > Finance > Accounting > Asset financials
- References: https://learn.microsoft.com/dynamics365/finance/asset-leasing/config-lease-parameters; https://learn.microsoft.com/dynamics365/finance/asset-leasing/lease-posting-types; https://learn.microsoft.com/dynamics365/finance/asset-leasing/leasing-number-sequences; https://learn.microsoft.com/dynamics365/finance/asset-leasing/set-up-lease-journal-names; https://learn.microsoft.com/dynamics365/finance/asset-leasing/set-up-lease-posting-accts; https://learn.microsoft.com/dynamics365/finance/general-ledger/pstg-prfles-ovrvw; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles

Configure and maintain Asset leasing > Setup > Asset leasing parameters for the parent scenario.

Test cases:

- `10.05.030.300.030.100` View asset leasing parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.030.300.030.200` Update asset leasing parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.030.300.030.300` Attempt to update asset leasing parameters without required journal names — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure asset lease number sequences in Dynamics 365 Finance (10.05.030.300.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset leasing
- Products: Finance
- Menu path: Asset leasing > Setup > Asset leasing parameters > Number sequences
- Menu item: &mi=Display:AssetLeasePostingAccounts
- Functional area: Functional areas > Finance > Accounting > Asset financials
- References: https://learn.microsoft.com/dynamics365/finance/asset-leasing/config-lease-parameters; https://learn.microsoft.com/dynamics365/finance/asset-leasing/lease-posting-types; https://learn.microsoft.com/dynamics365/finance/asset-leasing/leasing-number-sequences; https://learn.microsoft.com/dynamics365/finance/asset-leasing/set-up-lease-journal-names; https://learn.microsoft.com/dynamics365/finance/asset-leasing/set-up-lease-posting-accts; https://learn.microsoft.com/dynamics365/finance/general-ledger/pstg-prfles-ovrvw; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles

Configure and maintain Number sequences: Lease for the parent scenario.

Test cases:

- `10.05.030.300.040.100` View asset lease number sequences — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.030.300.040.200` Update asset lease number sequences — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Define leasing policies through lease book defaults in Dynamics 365 Finance (10.05.030.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, set the leasing policy defaults (book type, leasing convention, transfer of ownership, thresholds for short-term and low-value leases) that govern how asset leases are classified and posted.

Test cases:

- `10.05.030.300.100.100` Create a the organization's leasing policy lease book — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.030.300.100.200` View a the organization's leasing policy lease book — From the Dynamics 365 home page, open Asset leasing > Setup > Lease books. In the already approved active legal entity @company, select the existing Book type @bookType assigned to the organization's approved leasing policy. Expand General and compare Accounting framework with the approved @expectedAccountingFramework. This is a read-only setup review.

#### Create and configure location detail in Dynamics 365 Finance (10.05.030.300.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset leasing
- Products: Finance
- Menu path: Asset leasing > Setup > Location details
- Menu item: AssetLeaseCentreDetails
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the captured Location details surface to create and configure location detail in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.05.030.300.610.100` View location detail — Prerequisite: open the cached Location details page and perform one profile-supported objective: View location detail. Do not infer continuation beyond captured controls.

#### Create and configure a lease payment amount type in Dynamics 365 Finance (10.05.030.300.620)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Asset leasing
- Products: Finance
- Menu path: Asset leasing > Setup > Payment amount types
- Menu item: AssetLeasePaymentAmountTypes
- Functional area: Functional areas > Finance > Accounting > Asset financials

Define a payment amount type with its code, Description and requested Used for IFRS16 index revaluation setting on the Payment amount types page. This task maintains the definition only; it does not change payment schedules, create leases or execute index revaluation.

Test cases:

- `10.05.030.300.620.100` View lease payment amount type — Review one exact existing payment amount type and compare its Description and requested IFRS16 designation without changing the definition or running lease processing.
- `10.05.030.300.620.200` Create lease payment amount type — Create one explicitly approved basic payment amount type through observed root New, then Save, Refresh and independently reopen its exact code. Optional existing-record Update/Delete and revaluation execution are outside this case.

## Define asset accounting books (10.05.060.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.1.1 Develop property strategy and long term vision
- Functional area: Business process catalog > Acquire to dispose

Only used for configurations

### Create fixed asset books and posting policies in Dynamics 365 Finance (10.05.060.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Books
- Menu item: $mi=AssetBookTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

#### Create fixed asset books and posting policies in Dynamics 365 Finance (10.05.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Books
- Menu item: $mi=AssetBookTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Books page, create the depreciation books (for example CURRENT, TAX) that record fixed asset values, and set the posting layer and derived books that drive how transactions post to the ledger.

Test cases:

- `10.05.060.100.100.100` Create a fixed asset book — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.060.100.100.200` Add a derived book — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.060.100.100.300` View a fixed asset book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a fixed asset posting profile in Dynamics 365 Finance (10.05.060.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed asset posting profiles
- Menu item: $mi=AssetPosting
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create the posting-profile identity that governs fixed-asset ledger mappings and confirm the captured profile list. Ask which books, transaction types, grouping levels, main accounts, and offset accounts are required, how disposal mappings differ, and who approves account changes. Listen for missing book coverage, conflicting account relations, over-specific mappings, manual voucher corrections, or reconciliation differences between fixed assets and the general ledger. During discovery, ask how Description, Posting profile, and Groupings should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.060.100.200.100` Create fixed asset posting profile — Create one fixed asset posting profiles record using only captured fields and commands.
- `10.05.060.100.200.200` View fixed asset posting profiles — Open the captured Fixed asset posting profiles surface and confirm its reviewed labels.

#### Create and configure a book in Dynamics 365 Finance (10.05.060.100.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Books
- Menu item: AssetBookTable
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Books profile to create and configure a book in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.060.100.810.100` Create book — Perform the profile-supported operation: Create book. Do not infer continuation beyond captured controls.
- `10.05.060.100.810.200` Update book — Perform the profile-supported operation: Update book. Do not infer continuation beyond captured controls.
- `10.05.060.100.810.300` View book — Perform the profile-supported operation: View book. Do not infer continuation beyond captured controls.
- `10.05.060.100.810.400` Fixed asset groups — Perform the profile-supported operation: Fixed asset groups. Do not infer continuation beyond captured controls.
- `10.05.060.100.810.500` Delete book — Perform the profile-supported operation: Delete book. Do not infer continuation beyond captured controls.

### Create fixed asset books and posting policies in Dynamics 365 Business Central (10.05.060.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/fa-how-setup-general

### Create asset lease books and posting policies in Dynamics 365 Finance (10.05.060.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

In Dynamics 365 Finance, creating asset lease books and posting policies is essential for managing leased assets in compliance with accounting standards such as IFRS and GAAP. Lease books define how leased assets are valued, depreciated, and reported across different accounting frameworks. Posting policies govern how transactions related to leases—such as initial recognition, periodic amortization, and interest expense—are posted to the general ledger. This configuration ensures accurate financial reporting and supports automation of lease accounting processes.

#### Create asset lease books and posting policies in Dynamics 365 Finance (10.05.060.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Asset leasing > Setup > Lease books
- Menu item: $mi=AssetLeaseBookMaster
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Lease books page, create the lease book and set the posting policy (posting accounts and thresholds) that determine how right-of-use assets and lease liabilities post to the ledger.

Test cases:

- `10.05.060.200.100.100` Create a the lease posting policy lease book — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.060.200.100.200` View a the lease posting policy lease book — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Define depreciation and amortization policies (10.05.080.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.1.1 Develop property strategy and long term vision
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports multiple depreciation and amortization methods, including straight-line, declining balance, sum-of-years-digits, usage-based, and bonus depreciation. Schedules are configured per asset or asset group, with automated calculation and posting. The system handles revaluations, accelerated depreciation, and compliance with tax and statutory requirements.

### Calculate depreciation for an asset that is acquired with a negative value in Dynamics 365 Finance (10.05.080.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Depreciation transactions associated with a fixed asset which is acquired with a negative value will display a credit to the depreciation transaction based on the logic of the depreciation proposal.

#### Configure depreciation for an asset acquired with a negative value in Dynamics 365 Finance (10.05.080.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create a depreciation profile and schedule that correctly amortizes an asset acquired with a negative (credit) value, so the profile applies the intended straight-line write-off over the service life.

Test cases:

- `10.05.080.100.100.100` Create a depreciation profile using the Straight line service life method — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.080.100.100.200` View the depreciation profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a depreciation profile in Dynamics 365 Finance (10.05.080.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Depreciation profiles profile to create and configure a depreciation profile in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.080.100.110.100` Create depreciation profile — Perform the profile-supported operation: Create depreciation profile. Do not infer continuation beyond captured controls.
- `10.05.080.100.110.200` Update depreciation profile — Perform the profile-supported operation: Update depreciation profile. Do not infer continuation beyond captured controls.
- `10.05.080.100.110.300` View depreciation profile — Perform the profile-supported operation: View depreciation profile. Do not infer continuation beyond captured controls.
- `10.05.080.100.110.400` Delete depreciation profile — Perform the profile-supported operation: Delete depreciation profile. Do not infer continuation beyond captured controls.

### Define depreciation methods and parameters in Dynamics 365 Business Central (10.05.080.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/fa-depreciation-methods

Depreciation transactions associated with a fixed asset which is acquired with a negative value will display a credit to the depreciation transaction based on the setup of the depreciation posting.

### Calculate depreciation for an asset that is revalued in Dynamics 365 Finance (10.05.080.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Any asset which is revalued will take the updated revalued FBV and calculate any future depreciation transactions utilizing the revalued asset's FBV.

#### Configure depreciation for an asset that is revalued in Dynamics 365 Finance (10.05.080.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create a depreciation profile whose method recalculates depreciation over the remaining service life after a revaluation adjusts the net book value.

Test cases:

- `10.05.080.200.100.100` Create a depreciation profile using the Reducing balance method — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.080.200.100.200` View the depreciation profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Calculate depreciation for an asset that is revalued in Dynamics 365 Business Central (10.05.080.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

Any asset which is revalued will take the updated revalued FBV and calculate any future depreciation transactions utilizing the revalued asset's FBV.

### Calculate depreciation for an asset that loses value over time at a constant rate in Dynamics 365 Finance (10.05.080.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Depreciation transactions for an asset which loses value at a constant rate over a set period of time will automatically be populated with the fixed rate if the corresponding straight-line life remaining depreciation profile is assigned to the asset's book.

#### Configure depreciation for an asset that loses value at a constant rate in Dynamics 365 Finance (10.05.080.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create a straight-line depreciation profile so an asset loses an equal amount of value in each period across its service life.

Test cases:

- `10.05.080.400.100.100` Create a depreciation profile using the Straight line service life method — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.080.400.100.200` View the depreciation profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Calculate depreciation for an asset that loses value over time at a constant rate in Dynamics 365 Business Central (10.05.080.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

### Calculate depreciation for an asset to write off depreciation cost earlier & minimize tax exposure in Dynamics 365 Finance (10.05.080.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Determining the depreciation method for a fixed asset record is a critical step when creating a fixed asset record. Some methods allow the user to write off depreciation cost earlier within the asset's service life in order to minimize tax exposure incurred when utilizing the asset.

#### Configure accelerated depreciation to write off cost earlier in Dynamics 365 Finance (10.05.080.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create a reducing-balance (declining) depreciation profile so more cost is written off in the early years, minimizing near-term tax exposure.

Test cases:

- `10.05.080.500.100.100` Create a depreciation profile using the Reducing balance method — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.080.500.100.200` View the depreciation profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Calculate depreciation for assets that are eligible for additional first-year deprecation in Dynamics 365 Finance (10.05.080.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Special depreciation allowance
- Menu item: $mi=AssetBonus
- Functional area: Functional areas > Finance > Accounting > Asset financials

Assets that are eligible for additional first-year depreciation can configured to have a special depreciation allowance. These depreciation allowances must be captured prior to any depreciation balances be posted against the fixed asset book.

#### Set up a special depreciation allowance for eligible assets in Dynamics 365 Finance (10.05.080.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Special depreciation allowance
- Menu item: $mi=AssetBonus
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Special depreciation allowance page, create the allowance (bonus depreciation) that grants an additional first-year deduction on eligible assets, defined by a percentage or fixed amount.

Test cases:

- `10.05.080.600.100.100` Create a special depreciation allowance — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.080.600.100.200` View the special depreciation allowance — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a special depreciation allowance in Dynamics 365 Finance (10.05.080.600.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Special depreciation allowance
- Menu item: AssetBonus
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Special depreciation allowance profile to create and configure a special depreciation allowance in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.080.600.110.100` Create special depreciation allowance — Perform the profile-supported operation: Create special depreciation allowance. Do not infer continuation beyond captured controls.
- `10.05.080.600.110.200` Update special depreciation allowance — Perform the profile-supported operation: Update special depreciation allowance. Do not infer continuation beyond captured controls.
- `10.05.080.600.110.300` View special depreciation allowance — Perform the profile-supported operation: View special depreciation allowance. Do not infer continuation beyond captured controls.
- `10.05.080.600.110.400` Delete special depreciation allowance — Perform the profile-supported operation: Delete special depreciation allowance. Do not infer continuation beyond captured controls.

### Calculate depreciation for assets that lose value equivalent to a certain percentage of the acquisition price in Dynamics 365 Finance (10.05.080.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Depreciation transactions for an asset which loses value equivalent to a certain percentage of the acquisition price will automatically be populated with the depreciation balances based on the Reducing balance depreciation profile is assigned to the asset's book.

#### Configure depreciation as a percentage of acquisition price in Dynamics 365 Finance (10.05.080.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create a reducing-balance depreciation profile whose percentage causes an asset to lose value equal to a fixed percentage of the acquisition price each period.

Test cases:

- `10.05.080.700.100.100` Create a depreciation profile using the Reducing balance method — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.080.700.100.200` View the depreciation profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Calculate depreciation for assets whose value is determined based on how much it is used and not on its lifespan in Dynamics 365 Finance (10.05.080.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Depreciation transactions for an asset whose value is determined base on use and not lifespan will automatically be populated with the transaction amount if the corresponding consumption  depreciation profile is assigned to the asset's book.

#### Configure consumption-based depreciation for usage-driven assets in Dynamics 365 Finance (10.05.080.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Fixed assets > Setup > Depreciation profiles
- Menu item: $mi=AssetDepreciationProfile
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create a depreciation profile whose method depreciates by consumption (units of usage) rather than time, so an asset's value is driven by usage recorded against it.

Test cases:

- `10.05.080.800.100.100` Create a depreciation profile using the Consumption method — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.080.800.100.200` View the depreciation profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a consumption unit in Dynamics 365 Finance (10.05.080.800.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Consumption depreciation > Consumption units
- Menu item: AssetConsumptionUnit
- Functional area: Functional areas > Finance > Accounting > Asset financials

Use the cached Consumption units profile to create and configure a consumption unit in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `10.05.080.800.110.100` View consumption unit — Perform the profile-supported operation: View consumption unit. Do not infer continuation beyond captured controls.

#### Create and configure a consumption factor in Dynamics 365 Finance (10.05.080.800.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Consumption depreciation > Consumption factors
- Menu item: $mi=AssetConsumptionFactor
- Functional area: Functional areas > Finance > Accounting > Asset financials

Create the consumption-factor identity and review its captured dated factor columns for usage-based depreciation. Ask how usage is measured, whether quantity or percentage drives each threshold, who supplies meter data, and when expected capacity is revised. Listen for overlapping ranges, missing readings, inconsistent units, manual depreciation adjustments, or factors that no longer match approved asset life assumptions. During discovery, ask how Percentage, Quantity, and End date should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Percentage, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.080.800.200.100` Create consumption factor — Create one consumption factors record using only captured fields and commands.
- `10.05.080.800.200.200` View consumption factors — Open the captured Consumption factors surface and confirm its reviewed labels.

### Calculate depreciation for an asset that is acquired with a negative value in Dynamics 365 Business Central (10.05.080.801)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/fa-how-setup-depreciation

## Develop maintenance strategy (10.05.100.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.3.1.1 Develop maintenance strategies
- Functional area: Business process catalog > Acquire to dispose

Maintenance strategy in Dynamics 365 finance and operations apps involves defining preventive and corrective maintenance plans for assets. The system supports scheduling, work order management, maintenance history tracking, and integration with asset records. Maintenance strategies can be tailored by asset type, usage, and criticality, supporting compliance and asset longevity.

### Define asset maintenance strategy in Dynamics 365 Supply Chain Management (10.05.100.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance plans
- Menu item: $mi=EntAssetMaintenancePlan
- Functional area: Functional areas > Operations > Production > Maintenance

In Dynamics 365 Supply Chain Management, defining an asset maintenance strategy involves configuring the Asset Management module to support preventive and corrective maintenance processes. This includes setting up maintenance plans, work order types, and maintenance job templates to ensure assets are serviced regularly and efficiently. The strategy integrates with inventory management for spare parts, procurement for service contracts, and production for minimizing downtime. It also supports tracking asset health, cost analysis, and compliance with operational standards.

#### Create and configure an asset lifecycle state in Dynamics 365 Supply Chain Management (10.05.100.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Lifecycle states
- Menu item: $mi=EntAssetObjectLifecycleState
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a asset lifecycle state using only the controls captured on the pinned Asset management form. During discovery, ask how Name and Lifecycle state should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Name, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.010.100` Create an asset lifecycle state — Use the captured New and Save actions to enter the supplied asset lifecycle state values.

#### Create and configure an asset manufacturer in Dynamics 365 Supply Chain Management (10.05.100.100.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Manufacturers and models
- Menu item: $mi=EntAssetProduct
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a manufacturer using only the controls captured on the pinned Asset management form. During discovery, ask how Manufacturer, Description, and Model should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Manufacturer, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.020.100` Create an asset manufacturer — Use the captured New and Save actions to enter the supplied manufacturer values.

#### Configure a spare parts item group for asset management in Dynamics 365 Supply Chain Management (10.05.100.100.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Spare parts item groups
- Menu item: $mi=EntAssetStandardSparePartsItemGroup
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a spare parts item group using only the controls captured on the pinned Asset management form. During discovery, ask how Item group should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Item group, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.030.100` Add a spare parts item group — Use the captured New and Save actions to enter the supplied spare parts item group values.

#### Create and configure an asset warranty in Dynamics 365 Supply Chain Management (10.05.100.100.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Warranty
- Menu item: $mi=EntAssetWarranty
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a warranty header using only the controls captured on the pinned Asset management form. During discovery, ask how Name and Warranty should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Name, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.040.100` Create an asset warranty header — Use the captured New and Save actions to enter the supplied warranty header values.

#### Create and configure an asset fault area in Dynamics 365 Supply Chain Management (10.05.100.100.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Fault > Fault areas
- Menu item: $mi=EntAssetFaultArea
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a fault area using only the controls captured on the pinned Asset management form. During discovery, ask how Description and Fault area should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.050.100` Create an asset fault area — Use the captured New and Save actions to enter the supplied fault area values.

#### Create and configure a fault cause in Dynamics 365 Supply Chain Management (10.05.100.100.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Fault > Fault causes
- Menu item: $mi=EntAssetFaultCause
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a fault cause using the captured New, Fault cause, Description, and Save controls. Discovery questions: Ask which distinctions maintenance teams must make between causes, symptoms, types, and remedies, and who approves additions or retirements. Listening indicators: Listen for overlapping codes, generic catch-all causes, inconsistent technician selection, and reliability reporting needs. During discovery, ask how Description and Fault cause should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.060.100` Create a fault cause — Prerequisite: use an approved, unique Fault cause value and have access to Fault cause. Use New and Save to enter only the supplied Fault cause and Description values.

#### Create and configure a fault remedy in Dynamics 365 Supply Chain Management (10.05.100.100.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Fault > Fault remedies
- Menu item: $mi=EntAssetFaultRemedy
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a fault remedy using the captured New, Fault remedy, Description, and Save controls. Discovery questions: Ask how corrective actions are distinguished from diagnosed causes and who governs reusable remedy wording. Listening indicators: Listen for duplicate remedies, overly broad repair labels, changing maintenance standards, and historical reporting concerns. During discovery, ask how Description and Fault remedy should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.070.100` Create a fault remedy — Prerequisite: use an approved, unique Fault remedy value and have access to Fault remedy. Use New and Save to enter only the supplied Fault remedy and Description values.

#### Create and configure a fault symptom in Dynamics 365 Supply Chain Management (10.05.100.100.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Fault > Fault symptoms
- Menu item: $mi=EntAssetFaultSymptom
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a fault symptom using the captured New, Fault symptom, Description, and Save controls. Discovery questions: Ask which observable conditions technicians must distinguish before a diagnosis is known and who governs the vocabulary. Listening indicators: Listen for diagnostic language presented as symptoms, ambiguous observations, inconsistent reporting, and equipment-specific terminology. During discovery, ask how Description and Fault symptom should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.080.100` Create a fault symptom — Prerequisite: use an approved, unique Fault symptom value and have access to Fault symptom. Use New and Save to enter only the supplied Fault symptom and Description values.

#### Create and configure a fault type in Dynamics 365 Supply Chain Management (10.05.100.100.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Fault > Fault types
- Menu item: $mi=EntAssetFaultType
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a fault type using the captured New, Fault type, Description, and Save controls. Discovery questions: Ask which fault classifications must remain distinct across equipment families and who approves taxonomy changes. Listening indicators: Listen for overlapping types, excessive granularity, technician ambiguity, and reliability-analysis requirements. During discovery, ask how Description and Fault type should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.090.100` Create a fault type — Prerequisite: use an approved, unique Fault type value and have access to Fault types. Use New and Save to enter only the supplied Fault type and Description values.

#### Define a maintenance plan strategy in Dynamics 365 Supply Chain Management (10.05.100.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance plans
- Menu item: $mi=EntAssetMaintenancePlan
- Functional area: Functional areas > Operations > Production > Maintenance

On the Maintenance plans page in Asset management, create the maintenance plan that schedules preventive maintenance for assets, asset types, or functional locations, with plan lines that generate maintenance requests.

Test cases:

- `10.05.100.100.100.100` Create a maintenance plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.100.100.100.200` Add plan lines — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.05.100.100.100.300` Assign the plan to assets or asset types — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a functional location type in Dynamics 365 Supply Chain Management (10.05.100.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Functional locations > Functional location types
- Menu item: $mi=EntAssetFunctionalLocationType
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a functional location type using the captured New, Functional location type, Name, and Save controls. Discovery questions: Ask how location categories should constrain installed asset types and hierarchy relationships, and who approves shared type changes. Listening indicators: Listen for broad multipurpose types, copied rules that need exceptions, facility-specific standards, and impacts on existing locations. During discovery, ask how Functional location type, Name, and Asset type should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Functional location type, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.110.100` Create a functional location type — Prerequisite: use an approved, unique Functional location type value and have access to Functional location types. Use New and Save to enter only the supplied Functional location type and Name values.

#### Create and configure a functional location lifecycle model in Dynamics 365 Supply Chain Management (10.05.100.100.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Functional locations > Lifecycle models
- Menu item: $mi=EntAssetFunctionalLocationLifecycleModel
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a functional location lifecycle model using the captured New, Lifecycle model, Name, and Save controls. During discovery, ask how functional location states should progress, which transitions require governance, and who owns lifecycle model changes. Listen for state-transition exceptions, approval boundaries, retired-state handling, and reporting dependencies. During discovery, ask how Lifecycle model and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Lifecycle model, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.120.100` Create a functional location lifecycle model — Prerequisite: use approved values and have access to Functional location lifecycle models. Use New and Save to enter only Lifecycle model and Name.

#### Create and configure a functional location lifecycle state in Dynamics 365 Supply Chain Management (10.05.100.100.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Functional locations > Lifecycle states
- Menu item: $mi=EntAssetFunctionalLocationLifecycleState
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a functional location lifecycle state using the captured New, Lifecycle state, Name, and Save controls. During discovery, ask how each functional location lifecycle state is used and which teams own state definitions. Listen for duplicate meanings, inconsistent naming, transition prerequisites, and downstream reporting dependencies. During discovery, ask how Lifecycle state and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Lifecycle state, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.130.100` Create a functional location lifecycle state — Prerequisite: use approved values and have access to Functional location lifecycle states. Use New and Save to enter only Lifecycle state and Name.

#### Create and configure a maintenance job trade in Dynamics 365 Supply Chain Management (10.05.100.100.140)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job trade
- Menu item: $mi=EntAssetJobTrade
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a maintenance job trade using the captured New, Description, Trade, and Save controls. During discovery, ask how maintenance trades align to workforce skills and certificate requirements and who owns trade definitions. Listen for overlapping trades, qualification gaps, naming inconsistencies, and scheduling or compliance dependencies. During discovery, ask how Description and Trade should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.140.100` Create a maintenance job trade — Prerequisite: use approved values and have access to Maintenance job trade. Use New and Save to enter only Description and Trade.

#### Create and configure a maintenance job type category in Dynamics 365 Supply Chain Management (10.05.100.100.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job type categories
- Menu item: $mi=EntAssetJobGroup
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a maintenance job type category using the captured New, Maintenance job type category, Name, and Save controls. During discovery, ask how maintenance job types should be grouped and which planning or reporting decisions depend on the categories. Listen for overlapping categories, inconsistent naming, ownership gaps, and classification requirements. During discovery, ask how Maintenance job type category, Name, and Job types should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Maintenance job type category, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.150.100` Create a maintenance job type category — Prerequisite: use approved values and have access to Maintenance job type categories. Use New and Save to enter only Maintenance job type category and Name.

#### Create and configure a maintenance checklist template in Dynamics 365 Supply Chain Management (10.05.100.100.160)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance checklists > Maintenance checklist templates
- Menu item: $mi=EntAssetChecklistTemplate
- Functional area: Functional areas > Operations > Production > Maintenance

Create a reusable maintenance checklist template header and maintain its ordered Maintenance checklist lines using the documented Text, Header, Template, Variable and Measurement content. Keep approved line wording, type-specific evidence and order explicit; reuse existing variables/templates/counters where required. Referencing job defaults and work-order completion are downstream consumers, not results of saving this template.

Test cases:

- `10.05.100.100.160.100` Create a maintenance checklist template — Open EntAssetChecklistTemplate in @company, select New, read and retain the automatically assigned Maintenance Checklist template identifier, enter approved Name, then select Save. Do not overwrite the assigned ID from a caller expectation. This creates a header only; continue the separately proposed ordered-line maintenance procedure for a content-bearing template. Header Save does not establish checklist lines, template expansion or work-order completion.
- `10.05.100.100.160.200` Maintain ordered maintenance checklist template lines — Select the exact existing @checklistTemplateId in @company. On Maintenance checklist lines, add the approved @lines in order using Add, the documented line number and type-specific fields; change only caller-approved content. Use existing referenced templates/variables/counters, preserving their ownership and rejecting circular template references. Save once and independently reopen to compare each line/order and the documented Checks total. Do not create a work order, register a counter result or certify execution.

#### Create and configure a maintenance checklist variable in Dynamics 365 Supply Chain Management (10.05.100.100.170)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance checklists > Maintenance checklist variables
- Menu item: $mi=EntAssetChecklistVariable
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a maintenance checklist variable using the captured New, Variable, Name, and Save controls. During discovery, ask which reusable variables checklist designers need, how values and results are governed, and who owns variable definitions. Listen for duplicate variables, ambiguous names, uncontrolled value sets, and reporting or technician interpretation needs. During discovery, ask how Variable, Name, and Line number should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Variable, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `10.05.100.100.170.100` Create a maintenance checklist variable — Prerequisite: use approved values and have access to Maintenance checklist variables. Use New and Save to enter only Variable and Name.

#### Create and configure a maintenance request lifecycle model in Dynamics 365 Supply Chain Management (10.05.100.100.180)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance requests > Lifecycle models
- Menu item: $mi=EntAssetRequestLifecycleModel
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a maintenance request lifecycle model using the captured New, Lifecycle model, Name, and Save controls. During discovery, ask which request states belong in each model, which transitions require governance, and who owns changes. Listen for triage exceptions, conversion boundaries, closure rules, and reporting dependencies.

Test cases:

- `10.05.100.100.180.100` Create a maintenance request lifecycle model — Use New and Save to enter only Lifecycle model and Name.

#### Create and configure a maintenance request lifecycle state in Dynamics 365 Supply Chain Management (10.05.100.100.190)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance requests > Lifecycle states
- Menu item: $mi=EntAssetRequestLifecycleState
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a maintenance request lifecycle state using New, Lifecycle state, Name, and Save. During discovery, ask which request milestones require distinct states, who owns their definitions, and how closure is represented. Listen for duplicate meanings, conversion boundaries, escalation states, and reporting impacts.

Test cases:

- `10.05.100.100.190.100` Create a maintenance request lifecycle state — Use New and Save to enter only Lifecycle state and Name.

#### Create and configure an asset document association in Dynamics 365 Supply Chain Management (10.05.100.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset documents
- Menu item: $mi=EntAssetObjectDocument
- Functional area: Functional areas > Operations > Production > Maintenance

Create an asset document association for the narrowest captured maintenance and asset context. Ask which approved document must be available, where applicability should begin and end, and who governs revisions; listen for overlapping asset, model, and job criteria that could expose obsolete or irrelevant guidance.

Test cases:

- `10.05.100.100.200.100` Create an asset document association — Test type: Create. From the Dynamics 365 home page, use the captured New and Save actions and populate one captured applicability field per step.

#### Configure Sensor Data Intelligence scenarios in Dynamics 365 Supply Chain Management (10.05.100.100.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Sensor Data Intelligence > Scenarios
- Menu item: $mi=IoTIntCoreScenarioManagement
- Functional area: Functional areas > Operations > Production > Maintenance

Initiate the captured Configure and Scenario parameters setup actions on Scenario management. During discovery, ask which supported equipment scenarios are in scope, who owns their parameters, and what telemetry is available. Listen for signal-mapping gaps, scenario ownership boundaries, response-process dependencies, and validation evidence.

Test cases:

- `10.05.100.100.210.100` Configure a Sensor Data Intelligence scenario — Open Scenario management and click the captured Configure action; stop before the uncaptured continuation.
- `10.05.100.100.210.200` Open Sensor Data Intelligence scenario parameters — Open Scenario management and click the captured Scenario parameters action; stop before the uncaptured continuation.

#### Create and configure a work order description in Dynamics 365 Supply Chain Management (10.05.100.100.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Descriptions
- Menu item: $mi=EntAssetWorkOrderStandardDescription
- Functional area: Functional areas > Operations > Production > Maintenance

Create a reusable work order description using New, Description, and Save. During discovery, ask which recurring work categories require controlled descriptions, who owns the naming convention, and how obsolete values are governed. Listen for overlapping descriptions, local terminology conflicts, searchability needs, and downstream planning dependencies.

Test cases:

- `10.05.100.100.220.100` Create a work order description — Use New and Save to enter only Description.

#### Create and configure a work order lifecycle model in Dynamics 365 Supply Chain Management (10.05.100.100.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Lifecycle models
- Menu item: $mi=EntAssetWorkOrderLifecycleModel
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a work order lifecycle model using New, Lifecycle model, Name, and Save. During discovery, ask which work order states belong in each model, which transitions require governance, and who owns changes. Listen for process variants, scheduling boundaries, project-stage dependencies, and premature-completion risks.

Test cases:

- `10.05.100.100.230.100` Create a work order lifecycle model — Use New and Save to enter only Lifecycle model and Name.

#### Create and configure a work order lifecycle state in Dynamics 365 Supply Chain Management (10.05.100.100.240)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Lifecycle states
- Menu item: $mi=EntAssetWorkOrderLifecycleState
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a work order lifecycle state using New, Lifecycle state, Name, and Save. During discovery, ask which operational milestones require distinct states, who owns them, and how they align with project stages. Listen for ambiguous state meanings, automatic-update dependencies, security boundaries, and reporting impacts.

Test cases:

- `10.05.100.100.240.100` Create a work order lifecycle state — Use New and Save to enter only Lifecycle state and Name.

#### Create and configure maintenance downtime reason codes in Dynamics 365 Supply Chain Management (10.05.100.100.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Maintenance downtime reason codes
- Menu item: $mi=EntAssetProductionStopType
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure maintenance downtime reason codes using the captured New, Maintenance downtime reason code, Name, KPI include, and Save controls. During discovery, ask which downtime categories are needed, who owns the code list, and whether each code contributes to KPI analysis. Listen for duplicate classifications, planned-versus-unplanned distinctions, reporting dependencies, and retirement governance.

Test cases:

- `10.05.100.100.250.100` Create a maintenance downtime reason code — Use the captured New and Save controls and enter only supplied values in captured fields.

#### Create and configure a work order service level in Dynamics 365 Supply Chain Management (10.05.100.100.260)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Service level
- Menu item: $mi=EntAssetWorkOrderServiceLevel
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a work order service level using the captured New, Service level, Name, Work orders, scheduling-window fields, and Save controls. During discovery, ask how service commitments map to urgency, start and end windows, calendars, and planning ownership. Listen for overlapping levels, unsupported commitments, escalation expectations, and scheduling-rule dependencies.

Test cases:

- `10.05.100.100.260.100` Create a work order service level — Use the captured New and Save controls and enter only supplied values in captured fields.

#### Create and configure a maintenance worker group in Dynamics 365 Supply Chain Management (10.05.100.100.270)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Maintenance worker groups
- Menu item: $mi=EntAssetWorkerGroup
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a maintenance worker group using the captured New, Maintenance worker group, Name, and Save controls. During discovery, ask whether groups represent teams, trades, locations, shifts, or another scheduling responsibility and who owns membership. Listen for overlapping pools, expiration policies, resource-group alignment, scheduling dependencies, and stale-membership risks.

Test cases:

- `10.05.100.100.270.100` Create a maintenance worker group — Use the captured New and Save controls and enter only supplied values in captured fields.

#### Create and configure a preferred maintenance worker rule in Dynamics 365 Supply Chain Management (10.05.100.100.280)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Preferred maintenance workers
- Menu item: $mi=EntAssetWorkerPreferred
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a preferred maintenance worker rule using the captured New, rule-dimension fields, preferred worker or group fields, and Save controls. During discovery, ask how specific and general preferences should be prioritized and who maintains the rules. Listen for prerequisite worker setup, conflicting preferences, fallback behavior, scheduling dependencies, and stale assignments.

Test cases:

- `10.05.100.100.280.100` Create a preferred maintenance worker rule — Use the captured New and Save controls and enter only supplied values in captured fields.

#### Create and configure a responsible maintenance worker rule in Dynamics 365 Supply Chain Management (10.05.100.100.290)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Responsible maintenance workers
- Menu item: $mi=EntAssetWorkerResponsible
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a responsible maintenance worker rule using the captured New, responsibility-dimension fields, responsible worker or group fields, and Save controls. During discovery, ask how responsibility should be derived, which rule dimensions take precedence, and who owns escalation changes. Listen for prerequisite worker setup, conflicting ownership, lifecycle dependencies, functional-location coverage, and stale assignments.

Test cases:

- `10.05.100.100.290.100` Create a responsible maintenance worker rule — Use the captured New and Save controls and enter only supplied values in captured fields.

#### Create and configure an asset service level in Dynamics 365 Supply Chain Management (10.05.100.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset service levels
- Menu item: $mi=EntAssetObjectServiceLevel
- Functional area: Functional areas > Operations > Production > Maintenance

Create an asset service-level rule for the captured maintenance context dimensions and service level.

Test cases:

- `10.05.100.100.300.100` Create an asset service level — Use New and the seven captured grid columns, then save the service-level rule.

#### Create and configure asset management parameter in Dynamics 365 Supply Chain Management (10.05.100.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset management parameters
- Menu item: EntAssetParameters
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Asset management parameters setup surface to configure setup data for Define asset maintenance strategy in Dynamics 365 Supply Chain Management.

Test cases:

- `10.05.100.100.310.100` View asset management parameter — ### View asset management parameter  Menu path: `Asset management > Setup > Asset management parameters` Menu item: `EntAssetParameters`  Expected result: The selected row and every supplied expected field have an explicit actual-versus-expected comparison, without modification.  - 1. Open `EntAssetParameters` through `Asset management > Setup > Asset management parameters` and confirm the company equals `@dataAreaId` before selecting or changing configuration. - 2. Select the requested row by its complete supplied identity or applicability tuple and require an unambiguous match. - 3. Read **Maintenance request type** and compare it exactly with supplied expected `@maintenanceRequestType`; report the actual value and any difference without changing it. - 4. Read **Product language source** and compare it exactly with supplied expected `@productLanguageSource`; report the actual value and any difference without changing it. - 5. Read **Related work order mask** and compare it exactly with supplied expected `@relatedWorkOrderMask`; report the actual value and any difference without changing it. - 6. Read **Standard calendar** and compare it exactly with supplied expected `@standardCalendar`; report the actual value and any difference without changing it. - 7. Read **Copy faults** and compare it exactly with supplied expected `@copyFaults`; report the actual value and any difference without changing it. - 8. Read **Level** and compare it exactly with supplied expected `@level`; report the actual value and any difference without changing it. - 9. Read **Model** and compare it exactly with supplied expected `@model`; report the actual value and any difference without changing it. - 10. Read **Functional location** and compare it exactly with supplied expected `@functionalLocation`; report the actual value and any difference without changing it. - 11. Read **View** and compare it exactly with supplied expected `@view`; report the actual value and any difference without changing it. - 12. Read **Maintenance forecast project** and compare it exactly with supplied expected `@maintenanceForecastProject`; report the actual value and any difference without changing it. - 13. Read **Copy description** and compare it exactly with supplied expected `@copyDescription`; report the actual value and any difference without changing it. - 14. Record the selected identity, company and actual-versus-expected field comparisons; do not save or launch a setup action during this read.
- `10.05.100.100.310.200` Create data wizard — ### Create data wizard  Menu path: `Asset management > Setup > Asset management parameters` Menu item: `EntAssetParameters`  Expected result: The requested parent identity and visible fields are recorded with their comparisons; child navigation or a removal review does not certify configuration effects.  - 1. Open `EntAssetParameters` through `Asset management > Setup > Asset management parameters` and confirm the company equals `@dataAreaId` before selecting or changing configuration. - 2. Identify the approved parent configuration by its supplied identity and compare the visible parent fields before launching a child action. - 3. Select **Create data wizard** (`EntAssetDataWizard`) only for that selected parent and record the actual opened surface; this is a navigation result, not a configuration-success receipt. - 4. Use the child surface's separately grounded field, selection and confirmation procedure for any change. Retain the parent identity and proposed business values; do not translate a launch into completed setup or authorize generated combinations implicitly.

#### Create and configure maintenance request lifecycle state in Dynamics 365 Supply Chain Management (10.05.100.100.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance requests > Lifecycle states
- Menu item: EntAssetRequestLifecycleState
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Maintenance request lifecycle states setup surface to configure setup data for Define asset maintenance strategy in Dynamics 365 Supply Chain Management.

Test cases:

- `10.05.100.100.320.100` Create maintenance request lifecycle state — Validate create maintenance request lifecycle state using the profiled setup surface.
- `10.05.100.100.320.200` View maintenance request lifecycle state — Validate view maintenance request lifecycle state using the profiled setup surface.
- `10.05.100.100.320.300` Delete maintenance request lifecycle state — Validate delete maintenance request lifecycle state using the profiled setup surface.

#### Create and configure work order lifecycle state in Dynamics 365 Supply Chain Management (10.05.100.100.330)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Lifecycle states
- Menu item: EntAssetWorkOrderLifecycleState
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Work order lifecycle state setup surface to configure setup data for Define asset maintenance strategy in Dynamics 365 Supply Chain Management.

Test cases:

- `10.05.100.100.330.100` Create work order lifecycle state — Validate create work order lifecycle state using the profiled setup surface.
- `10.05.100.100.330.200` View work order lifecycle state — Validate view work order lifecycle state using the profiled setup surface.
- `10.05.100.100.330.300` Delete work order lifecycle state — Validate delete work order lifecycle state using the profiled setup surface.

#### Create and configure maintenance worker group in Dynamics 365 Supply Chain Management (10.05.100.100.340)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Maintenance worker groups
- Menu item: EntAssetWorkerGroup
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Maintenance worker groups setup surface to configure setup data for Define asset maintenance strategy in Dynamics 365 Supply Chain Management.

Test cases:

- `10.05.100.100.340.100` Create maintenance worker group — Validate create maintenance worker group using the profiled setup surface.
- `10.05.100.100.340.200` Record info — Validate record info using the profiled setup surface.
- `10.05.100.100.340.300` Read mode — Validate read mode using the profiled setup surface.
- `10.05.100.100.340.400` Revert — Validate revert using the profiled setup surface.
- `10.05.100.100.340.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure preferred maintenance worker in Dynamics 365 Supply Chain Management (10.05.100.100.350)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Preferred maintenance workers
- Menu item: EntAssetWorkerPreferred
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Preferred maintenance workers setup surface to configure setup data for Define asset maintenance strategy in Dynamics 365 Supply Chain Management.

Test cases:

- `10.05.100.100.350.100` Create preferred maintenance worker — Validate create preferred maintenance worker using the profiled setup surface.
- `10.05.100.100.350.200` View preferred maintenance worker — Validate view preferred maintenance worker using the profiled setup surface.
- `10.05.100.100.350.300` Delete preferred maintenance worker — Validate delete preferred maintenance worker using the profiled setup surface.

#### Create and configure a maintenance worker in Dynamics 365 Supply Chain Management (10.05.100.100.360)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Workers
- Menu item: $mi=EntAssetWorker
- Functional area: Functional areas > Operations > Production > Maintenance

Create and configure a maintenance worker using the captured New, Worker, Personnel number, Active, and Save controls. During discovery, ask which workers are eligible for maintenance, who owns activation changes, and how worker setup aligns with groups and locations. Listen for prerequisite worker records, inactive resources, scheduling dependencies, location coverage, and offboarding governance.

Test cases:

- `10.05.100.100.360.100` Create a maintenance worker — Use the captured New and Save controls and enter only supplied values in captured fields.

#### Create and configure a condition assessment template in Dynamics 365 Supply Chain Management (10.05.100.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset types > Condition assesment templates
- Menu item: $mi=EntAssetConditionTemplate
- Functional area: Functional areas > Operations > Production > Maintenance

Create the condition assessment template header using the captured Template and Name columns.

Test cases:

- `10.05.100.100.400.100` Create a condition assessment template — Use New to enter the captured template identifier and name, then save.

#### Add condition assessment lines to a template in Dynamics 365 Supply Chain Management (10.05.100.100.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset types > Condition assesment templates
- Menu item: $mi=EntAssetConditionTemplate
- Functional area: Functional areas > Operations > Production > Maintenance

Add a condition assessment line with the captured line, name, description, data type, and unit fields.

Test cases:

- `10.05.100.100.500.100` Add a condition assessment line — Select a template, expand Condition assessment lines, click Add, enter the five captured line values, and save.

#### Create and maintain attribute type in Dynamics 365 Supply Chain Management (10.05.100.100.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Attribute types
- Menu item: EntAssetAttributeType
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove attribute type setup using the captured Attribute types page. Attribute types define reusable characteristics for functional locations, functional location types, asset types, and assets. They provide a governed way to capture technical or physical properties, such as capacity, dimensions, or operating characteristics, so equipment and locations can be described and compared consistently.

For each attribute type, define a clear identifier and description, select the appropriate data type and unit, and maintain controlled values where a bounded list is required. The page also supports creating product dimensions and reviewing the functional location types and asset types that use an attribute. Agree naming, units, and value ownership before assigning attributes broadly; near-duplicate attributes or inconsistent units weaken search and analysis.

Attribute types are consumed when implementation teams define attribute requirements and enter values for locations and assets. Validate each design with a representative asset type and functional location type, confirming that users can enter only meaningful values in the intended unit or value set. Review changes when engineering standards, measurement conventions, or equipment classifications change, and assess existing usage before deleting or redefining an attribute.

Test cases:

- `10.05.100.100.510.100` Create attribute type — Perform the profile-supported operation **Create attribute type** on the cached Attribute types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.510.200` Update attribute type — Perform the profile-supported operation **Update attribute type** on the cached Attribute types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.510.300` View attribute type — Perform the profile-supported operation **View attribute type** on the cached Attribute types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.510.400` Create product dimensions — Perform the profile-supported operation **Create product dimensions** on the cached Attribute types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.510.500` Values — Perform the profile-supported operation **Values** on the cached Attribute types page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain fault designer in Dynamics 365 Supply Chain Management (10.05.100.100.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Fault > Fault designer
- Menu item: EntAssetFaultDesigner
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove fault designer setup using the captured Fault designer page. The fault designer defines which fault symptoms, areas, and types are valid for each asset type. It turns separate fault vocabularies into an equipment-specific diagnostic structure so technicians can register meaningful combinations and maintenance teams can compare fault patterns across similar assets.

Establish the symptom, area, and type lists first, then select an asset type and add the combinations that can reasonably occur for that equipment. The page supports creating combinations and copying a design from another asset type, which can accelerate standardization but should be reviewed for equipment-specific differences. Maintenance engineering and reliability owners should agree the taxonomy and avoid combinations that are technically impossible or too vague to support diagnosis.

The configured combinations guide fault registration for assets and complement fault causes and remedies recorded during maintenance processing. Validate the design by registering representative faults for multiple asset types and confirming that valid combinations are available while irrelevant choices are excluded. Review copied and inherited designs when equipment families, diagnostic standards, or reliability reporting requirements change, because inconsistent combinations reduce the quality of fault history and trend analysis.

Test cases:

- `10.05.100.100.520.100` Update fault designer — Perform the profile-supported operation **Update fault designer** on the cached Fault designer page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.520.200` View fault designer — Perform the profile-supported operation **View fault designer** on the cached Fault designer page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.520.300` Create fault combinations — Perform the profile-supported operation **Create fault combinations** on the cached Fault designer page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.520.400` Copy from asset type — Perform the profile-supported operation **Copy from asset type** on the cached Fault designer page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.520.500` Add line — Perform the profile-supported operation **Add line** on the cached Fault designer page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain maintenance request lifecycle model in Dynamics 365 Supply Chain Management (10.05.100.100.530)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance requests > Lifecycle models
- Menu item: EntAssetRequestLifecycleModel
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove maintenance request lifecycle model setup using the captured Maintenance request lifecycle models page. Maintenance request lifecycle models organize request lifecycle states into the approved flow used for different kinds of maintenance requests. They provide consistent control from initial registration through active handling and closure, while allowing different request categories to follow different status models where needed.

Create a lifecycle model and name, add the relevant maintenance request lifecycle states, and configure permitted lifecycle state updates. Establish the state definitions first, then agree transition policy with maintenance intake, planning, and operations owners. The selected model is associated with maintenance request types, so its transitions should match how those requests are triaged, converted to work, and closed. Avoid paths that bypass required review or leave completed requests active.

The model governs status changes for maintenance requests using the related request type. Validate it by creating a representative request and moving it through every approved transition, including conversion to a work order where applicable, while confirming that invalid transitions are unavailable. Review models when intake, triage, approval, conversion, or closure practices change. Test all request types using a modified model because transition changes can alter operational queues and lifecycle reporting.

Test cases:

- `10.05.100.100.530.100` Create maintenance request lifecycle model — Perform the profile-supported operation **Create maintenance request lifecycle model** on the cached Maintenance request lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.530.200` Update maintenance request lifecycle model — Perform the profile-supported operation **Update maintenance request lifecycle model** on the cached Maintenance request lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.530.300` View maintenance request lifecycle model — Perform the profile-supported operation **View maintenance request lifecycle model** on the cached Maintenance request lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.530.400` Lifecycle state updates — Perform the profile-supported operation **Lifecycle state updates** on the cached Maintenance request lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.530.500` Remove — Perform the profile-supported operation **Remove** on the cached Maintenance request lifecycle models page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain responsible maintenance worker in Dynamics 365 Supply Chain Management (10.05.100.100.540)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Responsible maintenance workers
- Menu item: EntAssetWorkerResponsible
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove responsible maintenance worker setup using the captured Responsible maintenance workers page. Responsible maintenance worker rules identify the worker or worker group expected to oversee maintenance requests or work orders for defined maintenance contexts. Responsibility can be related to asset types, individual assets, functional locations, maintenance job categories, job types, variants, or trades, and is distinct from the workers actually scheduled to perform the work.

Set up maintenance workers and worker groups first. Agree how responsibility should be derived, which relationships take precedence, and who maintains assignments as assets and teams change. Keep responsibility rules aligned with operational ownership and escalation practices, while using preferred-worker rules separately for scheduling preferences.

The responsible worker can be used on maintenance requests and work orders and may change as a request or work order moves through its lifecycle. Validate representative asset, location, trade, and job-type combinations, confirming that the intended responsible person or group is identified and that lifecycle updates behave as designed. Review the rules when organizational ownership, worker groups, asset structures, functional locations, maintenance processes, or lifecycle automation changes. Incomplete or conflicting rules can leave oversight unclear even when execution resources are successfully scheduled.

Test cases:

- `10.05.100.100.540.100` Create responsible maintenance worker — Perform the profile-supported operation **Create responsible maintenance worker** on the cached Responsible maintenance workers page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.540.200` Update responsible maintenance worker — Perform the profile-supported operation **Update responsible maintenance worker** on the cached Responsible maintenance workers page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.540.300` View responsible maintenance worker — Perform the profile-supported operation **View responsible maintenance worker** on the cached Responsible maintenance workers page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.05.100.100.540.400` Delete responsible maintenance worker — Perform the profile-supported operation **Delete responsible maintenance worker** on the cached Responsible maintenance workers page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and configure an asset counter in Dynamics 365 Supply Chain Management (10.05.100.100.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset types > Counters
- Menu item: $mi=EntAssetCounterType
- Functional area: Functional areas > Operations > Production > Maintenance

Create an asset counter and configure the captured aggregation, update, inheritance, unit, and deviation settings.

Test cases:

- `10.05.100.100.600.100` Create an asset counter — Use New, complete the captured General settings, and save.

#### Create and configure an asset criticality type in Dynamics 365 Supply Chain Management (10.05.100.100.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Criticality types
- Menu item: $mi=EntAssetCriticality
- Functional area: Functional areas > Operations > Production > Maintenance

Create an asset criticality type with its captured criticality, name, and factor values.

Test cases:

- `10.05.100.100.700.100` Create an asset criticality type — Use New to enter the three captured grid values and save.

#### Create and configure an asset item association in Dynamics 365 Supply Chain Management (10.05.100.100.800)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Items
- Menu item: $mi=EntAssetObjectItem
- Functional area: Functional areas > Operations > Production > Maintenance

Associate an item with the captured asset type, manufacturer, and model context.

Test cases:

- `10.05.100.100.800.100` Create an asset item association — Use New to select the item and captured General context, then save.

#### Create and configure an asset lifecycle model in Dynamics 365 Supply Chain Management (10.05.100.100.900)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Assets > Lifecycle models
- Menu item: $mi=EntAssetObjectLifecycleModel
- Functional area: Functional areas > Operations > Production > Maintenance

Create the lifecycle model header using the captured model identifier and name.

Test cases:

- `10.05.100.100.900.100` Create an asset lifecycle model — Use New to enter the captured lifecycle model and name, then save.

#### Maintain asset management parameter in Dynamics 365 Supply Chain Management (10.05.100.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset management parameters
- Menu item: EntAssetParameters
- Functional area: Functional areas > Operations > Production > Maintenance

Use the cached Asset management parameters profile to maintain the asset management parameter setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `10.05.100.100.910.100` Update asset management parameter — Perform the profile-supported operation 'Update asset management parameter' for Asset management parameters. Do not infer continuation beyond captured controls.
- `10.05.100.100.910.200` View asset management parameter — Perform the profile-supported operation 'View asset management parameter' for Asset management parameters. Do not infer continuation beyond captured controls.
- `10.05.100.100.910.300` Create data wizard — Perform the profile-supported operation 'Create data wizard' for Asset management parameters. Do not infer continuation beyond captured controls.
- `10.05.100.100.910.400` Update reviewed asset and work-order parameter defaults — Update reviewed asset and work-order parameter defaults. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

### Define maintenance strategy in Dynamics 365 Field Service (10.05.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance
