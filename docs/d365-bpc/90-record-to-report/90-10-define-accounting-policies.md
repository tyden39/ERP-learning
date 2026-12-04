# Define accounting policies (90.10.000.000)

End-to-end process: **Record to report** (90.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1 Perform planning and management accounting
- Functional area: Business process catalog > Record to report
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/report-to-record-define-financial-structure-organizational-accounting-policies

In a Dynamics 365 implementation, definition of the financial structure and definition of organizational policies are crucial steps that significantly affect the success of the implementation and the overall efficiency of the business processes. In Dynamics 365 Finance, the chart of accounts, financial dimensions, and many General ledger parameters and configurations are used in downstream processes. Because Dynamics 365 Finance is a double-entry system that integrates directly with Dynamics 365 Commerce, Project Operations, and Supply Chain Management, all entries that are posted to a subledger are also posted to the general ledger.

By defining the financial structure early and clearly in your implementation, you help ensure accurate financial reporting, compliance, data consistency, and cost allocations. The financial structure in a Dynamics 365 Finance implementation includes the chart of accounts, cost centers, profit centers, financial reporting structures, tax codes, and more.

Organizational accounting policies include things such as the legal entity or company structure, elimination and consolidation rules, and intercompany accounting configuration, including centralized payments. They also define how you handle currency conversion and revaluation of your financial data throughout the system. In addition, if you use the Fixed assets or Asset leasing module, it covers the asset-related company policies. If you use the Cash and bank management module, it covers the banking policies and configurations. It's important to design your processes so that they are streamlined and efficient, to help reduce manual intervention and minimize errors. When you define your organizational accounting policies, you should consider standardizing them across companies and departments. By implementing consistent business processes across the organization, you help ensure uniformity and reduce confusion among employees. This standardization is especially important when different geographies, departments, or companies are involved. Although Dynamics 365 Finance supports flexible configuration across legal entities, the more processes you can standardize, the smoother your implementation is.

Many other areas rely on or are affected by the decisions that are made in the define financial structure and organizational accounting policies area. Therefore, the business processes in this area should be defined as early as possible in the overall implementation project.


## Develop company structure (90.10.010.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.2 Perform cost accounting and control
- Functional area: Business process catalog > Record to report

Define the legal-entity and organizational structure that underpins Record to report: legal entities, operating units, intercompany relationships, consolidation and elimination companies, and organization hierarchies.

### Configure intercompany relationships in Dynamics 365 Finance (90.10.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Intercompany accounting
- Menu item: $mi=LedgerInterCompany
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configuring Intercompany relationships involves setting up companies that need to transact with one another and defining the rules around intercompany transactions., including how they are managed in terms of financials, accounting, and reporting. Intercompany relationships allow you to define the companies that will engage in intercompany transactions.

#### Set up an intercompany accounting pair in Dynamics 365 Finance (90.10.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Intercompany accounting
- Menu item: $mi=LedgerInterCompany
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Intercompany accounting page, create an originating/destination company pair and specify the Debit and Credit accounts for each side that route balancing entries between the two legal entities.

Test cases:

- `90.10.010.100.100.100` Create an intercompany accounting pair — From the Dynamics 365 home page, open General ledger > Posting setup > Intercompany accounting. Create an approved unused directional pair of existing @originatingCompany and @destinationCompany. Select the required existing destination @journal and four independently approved company-scoped account/dimension inputs: @origDebit, @origCredit, @destDebit and @destCredit. Use the field lookups, not a direct setter for lookup-required controls. Save without an unresolved error, reopen the page, select the complete pair and compare its two keys, journal and four account assignments. Intercompany setup is shared: the current navigation company is not an originating-company default. This operation does not create journals, accounts, a reciprocal pair, centralized-payment settings or fixed-asset transfers.
- `90.10.010.100.100.200` Create reciprocal intercompany pair — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.100.100.300` View an intercompany accounting pair — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.100.100.400` Update the posting accounts for an intercompany pair — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.100.100.500` Delete an intercompany accounting pair — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.100.100.600` Attempt to save a pair without posting accounts — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure intercompany accounting relationships in Dynamics 365 Finance (90.10.010.100.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Intercompany accounting
- Menu item: IntercompanyAccounting
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Intercompany accounting surface to create and configure intercompany accounting relationships in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.010.100.210.100` Create intercompany accounting — Prerequisite: open the cached Intercompany accounting page and perform one profile-supported objective: Create intercompany accounting. Do not infer continuation beyond captured controls.
- `90.10.010.100.210.200` View intercompany accounting — Prerequisite: open the cached Intercompany accounting page and perform one profile-supported objective: View intercompany accounting. Do not infer continuation beyond captured controls.
- `90.10.010.100.210.300` Create reciprocal relationship — Prerequisite: open the cached Intercompany accounting page and perform one profile-supported objective: Create reciprocal relationship. Do not infer continuation beyond captured controls.
- `90.10.010.100.210.400` Delete intercompany accounting — Prerequisite: open the cached Intercompany accounting page and perform one profile-supported objective: Delete intercompany accounting. Do not infer continuation beyond captured controls.

#### Maintain centralized payment settings for intercompany accounting in Dynamics 365 Finance (90.10.010.100.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Intercompany accounting
- Menu item: IntercompanyAccounting
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Intercompany accounting surface to maintain centralized payment settings for intercompany accounting in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.010.100.220.100` Update centralized payments settings — Prerequisite: open the cached Intercompany accounting page and perform one profile-supported objective: Update centralized payments settings. Do not infer continuation beyond captured controls.

#### Maintain fixed asset intercompany transfer settings in Dynamics 365 Finance (90.10.010.100.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Intercompany accounting
- Menu item: IntercompanyAccounting
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Intercompany accounting surface to maintain fixed asset intercompany transfer settings in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.010.100.230.100` Update fixed assets intercompany transfer (preview) settings — Prerequisite: open the cached Intercompany accounting page and perform one profile-supported objective: Update fixed assets intercompany transfer (preview) settings. Do not infer continuation beyond captured controls.

### Configure intercompany relationships in Dynamics 365 Business Central (90.10.010.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configure intercompany relationships

### Create and manage companies (legal entities) in Dynamics 365 Finance (90.10.010.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Number sequences > Number sequences; Organization administration > Organizations > Legal entities
- Menu item: $mi=NumberSequenceTableListPage; $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create and maintain legal entities and their addresses, contacts, tax and regulatory attributes, registration IDs, bank information, and number sequences. Decomposed into multiple system processes per the form's FastTabs and buttons.

#### Create and configure a legal entity in Dynamics 365 Finance (90.10.010.200.050)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create a legal entity through the Create legal entity dialog (Name, Company identifier, Country/region) and maintain its core details.

Test cases:

- `90.10.010.200.050.100` Create legal entity — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.200.050.200` View legal entity — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.200.050.300` Update legal entity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.200.050.400` Delete legal entity — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.200.050.500` Attempt to create a legal entity without a company identifier — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Add addresses to a legal entity in Dynamics 365 Finance (90.10.010.200.055)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Addresses FastTab of the Legal entities page, add and maintain postal addresses for the legal entity.

Test cases:

- `90.10.010.200.055.100` Add address to a legal entity — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.200.055.200` View legal entity addresses — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Add contact information to a legal entity in Dynamics 365 Finance (90.10.010.200.058)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Contact information FastTab of the Legal entities page, add phone, email, and other communication details.

Test cases:

- `90.10.010.200.058.100` Add contact information to a legal entity — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain tax and regulatory attributes for a legal entity in Dynamics 365 Finance (90.10.010.200.060)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Tax registration, Additional registration, Registration numbers, and Tax information FastTabs, maintain the statutory and regulatory attributes required for compliance.

Test cases:

- `90.10.010.200.060.100` Maintain tax registration details — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Manage registration IDs for a legal entity in Dynamics 365 Finance (90.10.010.200.065)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

From the Registration IDs button on the Legal entities page, add and maintain registration IDs on the dedicated registration IDs page.

Test cases:

- `90.10.010.200.065.100` Add a registration ID for a legal entity — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain bank account information for a legal entity in Dynamics 365 Finance (90.10.010.200.070)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Bank account information FastTab of the Legal entities page, record the legal entity's default bank details for reporting and payments.

Test cases:

- `90.10.010.200.070.100` Maintain bank account information for a legal entity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure number sequences for organization records in Dynamics 365 Finance (90.10.010.200.080)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Number sequences > Number sequences
- Menu item: $mi=NumberSequenceTableListPage
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Number sequences page, use the wizard to define the sequences that generate identifiers for organization records.

Test cases:

- `90.10.010.200.080.100` Create a number sequence for organization records — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

#### Manage legal entities' LATAM tax and legal attributes (90.10.010.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Existing published L5 preserved from source (LATAM tax/legal attributes). Not modified.

Test cases:

- `90.10.010.200.100.100` Add a legal entity´s LATAM tax and legal attributes — Managing legal entity tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `90.10.010.200.100.200` Edit a legal entity´s LATAM tax and legal attributes — Managing legal entity tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

### Create and manage companies (legal entities) in Dynamics 365 Business Central (90.10.010.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create and manage companies (legal entities)

### Create and manage companies (business units) in Dynamics 365 Sales (90.10.010.202)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Sales
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/en-us/power-platform/admin/create-edit-business-units

Create and maintain non-root business units in Dynamics 365 Sales to reflect approved organizational divisions and support role-based access boundaries. Define an approved parent, maintain contact details and billing/shipping addresses, and verify saved configuration. Business units are not legal entities. User/team changes, security-role assignments and bulk record reassignment are governed separately.

#### Create and configure a business unit in Dynamics 365 Sales (90.10.010.202.010)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Products: Sales
- Menu path: Power Platform Environment Settings > Security (Preview) > Business units > existing verified Settings redirect > More commands > New business unit; Sales Hub > Business Units > Information (view/update/negative cases)
- Menu item: &pagetype=entitylist&etn=businessunit
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/en-us/power-platform/admin/create-edit-business-units

Create a non-root business unit through the verified Power Platform Environment Settings creation panel, then maintain its identity, approved parent and general contact details using the Sales Hub Information form. Questions to ask include how departments decide their access boundaries, who approves a new unit and its parent, and which contact details must remain consistent when responsibilities change. Listen for indicators such as overlapping data-access boundaries, unclear ownership of contact details, and requests to treat a business unit as a separate legal company.

Test cases:

- `90.10.010.202.010.010` Create a business unit in Dynamics 365 Sales — Prerequisites: System Administrator or assigned equivalent Business Unit Create, Read and applicable association permissions; approved sandbox, collision-free @businessUnitName, reviewed @parentBusinessUnit and GUID, fresh before-images and exact one-Save execution approval. Open @environmentSettingsUrl. Use the explicitly accepted @verifiedBusinessUnitsSettingsUrl for the same organization; the automatic popup handoff was not observed. Confirm the preselected parent is uniquely bound to @parentBusinessUnitId before entry; stop if it differs rather than selecting another parent. Enter only Name; leave all optional fields untouched and the billing-copy checkbox unchecked. Save once and reopen the saved details/Edit panel for read-only checks, then Cancel without another Save. City inputs are absent from this panel; address entry remains in the separate Sales Hub update case. Historical fixture/action approvals are consumed and do not authorize a new execution or reuse of its name.
- `90.10.010.202.010.020` View a business unit in Dynamics 365 Sales — Prerequisites: System Administrator or an assigned role with equivalent operation-specific Business Unit permissions; Read for viewing, Create for creation, Write for updates, and applicable lookup association privileges. A separately approved disposable non-root fixture with known expected values and before-images; never modify the root. Resolve @salesHubAppUrl, @businessUnitsUrl, @runId, unique fixture names and an approved existing @parentBusinessUnit before execution. Runtime field rendering is currently blocked; do not execute while controls are absent.
- `90.10.010.202.010.030` Update business-unit contact details in Dynamics 365 Sales — Prerequisites: System Administrator or an assigned role with equivalent operation-specific Business Unit permissions; Read for viewing, Create for creation, Write for updates, and applicable lookup association privileges. A separately approved disposable non-root fixture with known expected values and before-images; never modify the root. Reviewed contact values differ from the before-images; Name and Parent Business are preserved. Resolve @salesHubAppUrl, @businessUnitsUrl, @runId, unique fixture names and an approved existing @parentBusinessUnit before execution. Runtime field rendering is currently blocked; do not execute while controls are absent.
- `90.10.010.202.010.040` Attempt to create a business unit without Name — Prerequisites: System Administrator or an assigned role with equivalent operation-specific Business Unit permissions; Read for viewing, Create for creation, Write for updates, and applicable lookup association privileges. An approved parent and a fresh unsaved form; no duplicate or lifecycle override. Resolve @salesHubAppUrl, @businessUnitsUrl, @runId, unique fixture names and an approved existing @parentBusinessUnit before execution. Runtime field rendering is currently blocked; do not execute while controls are absent.

#### Maintain addresses for a business unit in Dynamics 365 Sales (90.10.010.202.020)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Products: Sales
- Menu path: Sales Hub > Business Units (verified direct route; no sitemap entry)
- Menu item: &pagetype=entitylist&etn=businessunit
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/en-us/power-platform/admin/create-edit-business-units

Maintain the Bill To Address and Ship To Address groups on the business unit Information form. These are embedded fields of the business unit, not separately created address records. Questions to ask include where billing and delivery correspondence should be directed, how differences between those locations are approved, and who corrects incomplete postal details. Listen for indicators such as separate office and delivery locations, repeated postal corrections, and uncertainty over responsibility for address changes.

Test cases:

- `90.10.010.202.020.010` View business-unit addresses in Dynamics 365 Sales — Prerequisites: System Administrator or an assigned role with equivalent operation-specific Business Unit permissions; Read for viewing, Create for creation, Write for updates, and applicable lookup association privileges. A separately approved disposable non-root fixture with known expected values and before-images; never modify the root. Resolve @salesHubAppUrl, @businessUnitsUrl, @runId, unique fixture names and an approved existing @parentBusinessUnit before execution. Runtime field rendering is currently blocked; do not execute while controls are absent.
- `90.10.010.202.020.020` Update business-unit addresses in Dynamics 365 Sales — Prerequisites: System Administrator or an assigned role with equivalent operation-specific Business Unit permissions; Read for viewing, Create for creation, Write for updates, and applicable lookup association privileges. A separately approved disposable non-root fixture with known expected values and before-images; never modify the root. Reviewed address values differ from before-images and do not alter identity or parent. Resolve @salesHubAppUrl, @businessUnitsUrl, @runId, unique fixture names and an approved existing @parentBusinessUnit before execution. Runtime field rendering is currently blocked; do not execute while controls are absent.

### Create and manage companies (legal entities) with Invoicing 365 in Dynamics 365 (90.10.010.203)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Accounting > Organization structure
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### Manage Invoicing 365 for legal entities (90.10.010.203.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Accounting > Organization structure
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `90.10.010.203.100.100` Enable Invoicing 365 for a legal entity — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.
- `90.10.010.203.100.200` Disable Invoicing 365 for a legal entity — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

### Create and manage operating units (business units, departments, cost centers) in Dynamics 365 Finance (90.10.010.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Operating units
- Menu item: $mi=OMOperatingUnit
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create and maintain operating units (cost centers, departments, business units, value streams, retail channels).

#### Create and maintain operating units in Dynamics 365 Finance (90.10.010.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Operating units
- Menu item: $mi=OMOperatingUnit
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Operating units page, create operating units of a selected type through the Create operating unit dialog.

Test cases:

- `90.10.010.300.100.100` Create operating unit — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.300.100.200` View operating units — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.300.100.300` Delete an operating unit — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.300.100.400` Attempt to create an operating unit without a name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Retail and Commerce > Channel setup > Business units (90.10.010.300.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Business units
- Menu item: &mi=Display:OMBusinessUnit
- Functional area: Functional areas > Finance > Accounting > Organization structure

Read-only inspection of Retail and Commerce > Channel setup > Business units through &mi=Display:OMBusinessUnit. Exact accepted operating/business-unit definition; not a channel-navigation consumer. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `90.10.010.300.110.100` Read Retail and Commerce > Channel setup > Business units — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:OMBusinessUnit` in the explicit authorized context; do not substitute a sibling shared-form menu. - 2. Open accepted OMBusinessUnit; actual form OMOperatingUnit/Operating unit. Resolve caller's existing unit using Grid/OMOperatingUnit_Number_Grid, compare _Name_Grid and _OMOperatingUnitType_Grid. - 3. Read GeneralTab/OMOperatingUnit_Memo MultilineInput and Manager explicitly readonly lookup-capable ReferenceGroup/Link-only name. Do not query worker records or treat Manager as a writable RecID. - 4. Return exact unit-number/name/type and exposed general observations, preserving accepted Business unit menu context. Native type enum/key-entry dialog was not returned, so do not equate any unit type/code with Business unit solely from shared form. - 5. NewCommandButton, ViewHierarchy and registration-ID search exist but were not invoked; Addresses/Contact information remain unexpanded/unproven. - 6. Compare only explicitly requested values on the same uniquely identified context; report wrong menu, ambiguous/nonvisible key or unresolved parent/reference scope precisely. Leave configuration unchanged and do not invoke the retained action intent.

#### Create and configure configurator of access permission in Dynamics 365 Finance (90.10.010.300.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Business document management > Manage access permissions to edit templates
- Menu item: ERBDRowLevelSecurityAccessEditor
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Configurator of access permissions surface to create and configure configurator of access permission in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.010.300.810.100` View configurator of access permission — Prerequisite: open the cached Configurator of access permissions page and perform one profile-supported objective: View configurator of access permission. Do not infer continuation beyond captured controls.
- `90.10.010.300.810.200` Access permissions settings — Prerequisite: open the cached Configurator of access permissions page and perform one profile-supported objective: Access permissions settings. Do not infer continuation beyond captured controls.

#### Create and configure operating unit in Dynamics 365 Finance (90.10.010.300.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Operating units
- Menu item: OMOperatingUnit
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Operating unit surface to create and configure operating unit in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.010.300.820.100` Create operating unit — Prerequisite: open the cached Operating unit page and perform one profile-supported objective: Create operating unit. Do not infer continuation beyond captured controls.
- `90.10.010.300.820.200` Delete operating unit — Prerequisite: open the cached Operating unit page and perform one profile-supported objective: Delete operating unit. Do not infer continuation beyond captured controls.

### Create and manage operating units (business units, departments, cost centers) in Dynamics 365 Business Central (90.10.010.301)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create and manage operating units (business units, departments, cost centers)

### Define consolidation companies in Dynamics 365 Finance (90.10.010.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Consolidations > Setup > Consolidation online template setup; Organization administration > Organizations > Legal entities
- Menu item: $mi=ConsolidateTemplate; $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Designate a consolidation legal entity and configure the consolidation online template.

#### Configure additional consolidation accounts in Dynamics 365 Finance (90.10.010.400.030)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Additional consolidation accounts
- Menu item: &mi=Display:AdditionalConsolidationAccounts
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configure and maintain Consolidations > Setup > Additional consolidation accounts for the parent scenario.

Test cases:

- `90.10.010.400.030.100` Create additional consolidation account — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.400.030.200` View additional consolidation account — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.400.030.300` Update additional consolidation account — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.400.030.400` Delete additional consolidation account — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.400.030.500` Attempt to create additional consolidation account without consolidation account — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure consolidation account groups in Dynamics 365 Finance (90.10.010.400.040)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Consolidation account groups
- Menu item: &mi=Display:ConsolidationAccountGroups
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configure and maintain Consolidations > Setup > Consolidation account groups for the parent scenario.

Test cases:

- `90.10.010.400.040.100` Create consolidation account group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.400.040.200` View consolidation account group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.400.040.300` Update consolidation account group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.400.040.400` Delete consolidation account group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure consolidation account groups in the chart of accounts in Dynamics 365 Finance (90.10.010.400.050)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Accounts > Consolidation account groups
- Menu item: &mi=Display:ConsolidateAccountGroup
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configure and maintain General Ledger > Chart of accounts > Accounts > Consolidation account groups for the parent scenario.

Test cases:

- `90.10.010.400.050.100` View consolidation account group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Designate a consolidation legal entity in Dynamics 365 Finance (90.10.010.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Legal entities page, designate the legal entity that receives consolidated balances (for example Contoso Group / GLCO).

Test cases:

- `90.10.010.400.100.100` Designate a legal entity as a consolidation company — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Set up a consolidation online template in Dynamics 365 Finance (90.10.010.400.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Consolidation online template setup
- Menu item: $mi=ConsolidateTemplate
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Consolidation online template setup page, define the subsidiaries, mapping, and currency translation.

Test cases:

- `90.10.010.400.200.100` Create a consolidation online template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Define consolidation companies in Dynamics 365 Business Central (90.10.010.401)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

Define consolidation companies

### Define elimination companies in Dynamics 365 Finance (90.10.010.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Elimination rule
- Menu item: $mi=LedgerEliminationRule
- Functional area: Functional areas > Finance > Accounting > Organization structure

In Dynamics 365 Finance, elimination companies are used during the consolidation process to handle intercompany transactions and balances that need to be eliminated to avoid double-counting in consolidated financial statements. Elimination companies are essential for ensuring that the consolidated financial data accurately reflects the financial position and performance of the entire organization without internal distortions.

#### Create elimination rules in Dynamics 365 Finance (90.10.010.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Elimination rule
- Menu item: $mi=LedgerEliminationRule
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Ledger elimination rule page, create the rules that generate elimination entries during consolidation. The Destination company on each rule is the elimination legal entity (a standard legal entity from Create legal entities) where the elimination journal is posted. There is no separate 'elimination company' flag; the designation is the rule's Destination company.

Test cases:

- `90.10.010.500.100.100` Create an elimination rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.500.100.200` View an elimination rule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.500.100.300` Delete an elimination rule — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a elimination rule in Dynamics 365 Finance (90.10.010.500.510)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Elimination rule
- Menu item: EliminationRule
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create and configure an elimination rule in Dynamics 365 Finance. Define the legal entity, journal name and elimination rule lines that determine which intercompany balances are eliminated during consolidation.

Test cases:

- `90.10.010.500.510.100` Create elimination rule — Perform the profile-supported objective "Create elimination rule" on the cached Elimination rule surface. Do not infer continuation beyond captured controls.
- `90.10.010.500.510.200` View elimination rule — Perform the profile-supported objective "View elimination rule" on the cached Elimination rule surface. Do not infer continuation beyond captured controls.
- `90.10.010.500.510.300` Delete elimination rule — Perform the profile-supported objective "Delete elimination rule" on the cached Elimination rule surface. Do not infer continuation beyond captured controls.
- `90.10.010.500.510.400` Attempt to create elimination rule without Destination company — Perform the profile-supported objective "Attempt to create elimination rule without Destination company" on the cached Elimination rule surface. Do not infer continuation beyond captured controls.

### Define elimination companies in Dynamics 365 Business Central (90.10.010.501)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

Define elimination companies

### Plan and create the organization hierarchy in Dynamics 365 Finance (90.10.010.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Organization hierarchies; Organization administration > Organizations > Organization hierarchy purposes
- Menu item: $mi=OMHierarchyList; $mi=OMHIerarchyPurposeAssociation
- Functional area: Functional areas > Finance > Accounting > Organization structure

Planning and creating an organization hierarchy in Dynamics 365 Finance is a crucial step for effectively managing and structuring the operations of a business. An organization hierarchy represents the relationships between different entities within the organization, such as legal entities, departments, cost centers, and business units.

#### Create and publish an organization hierarchy in Dynamics 365 Finance (90.10.010.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Organization hierarchies
- Menu item: $mi=OMHierarchyList
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Organization hierarchies page, create a hierarchy, assign its purpose, add organizations in the designer, and publish.

Test cases:

- `90.10.010.600.100.100` Create an organization hierarchy — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.600.100.200` Assign a purpose to an organization hierarchy — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.600.100.300` Publish an organization hierarchy — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Assign an organization hierarchy purpose in Dynamics 365 Finance (90.10.010.600.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Organization hierarchy purposes
- Menu item: $mi=OMHIerarchyPurposeAssociation
- Functional area: Functional areas > Finance > Accounting > Organization structure

On the Organization hierarchy purposes page, associate a published hierarchy with a purpose so it drives the intended behavior.

Test cases:

- `90.10.010.600.200.100` Associate a hierarchy with a purpose — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.600.200.200` View organization hierarchy purpose assignments — Test type: Read. Review captured purpose, default, assigned-hierarchy, and tab labels without changing an assignment.

#### Create and configure internal organization in Dynamics 365 Finance (90.10.010.600.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organization> Internal organizations
- Menu item: OMInternalOrganizations
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Internal organizations surface to create and configure internal organization in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.010.600.810.100` Create internal organization — Prerequisite: open the cached Internal organizations page and perform one profile-supported objective: Create internal organization. Do not infer continuation beyond captured controls.
- `90.10.010.600.810.200` Edit — Prerequisite: open the cached Internal organizations page and perform one profile-supported objective: Edit. Do not infer continuation beyond captured controls.
- `90.10.010.600.810.300` Delete internal organization — Prerequisite: open the cached Internal organizations page and perform one profile-supported objective: Delete internal organization. Do not infer continuation beyond captured controls.

#### Create and configure organization hierarchy in Dynamics 365 Finance (90.10.010.600.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Organization hierarchies
- Menu item: OMHierarchyList
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Organization hierarchies surface to create and configure organization hierarchy in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.010.600.820.100` Create organization hierarchy — Prerequisite: open the cached Organization hierarchies page and perform one profile-supported objective: Create organization hierarchy. Do not infer continuation beyond captured controls.
- `90.10.010.600.820.200` View — Prerequisite: open the cached Organization hierarchies page and perform one profile-supported objective: View. Do not infer continuation beyond captured controls.
- `90.10.010.600.820.300` Assign purpose — Prerequisite: open the cached Organization hierarchies page and perform one profile-supported objective: Assign purpose. Do not infer continuation beyond captured controls.
- `90.10.010.600.820.400` Delete organization hierarchy — Prerequisite: open the cached Organization hierarchies page and perform one profile-supported objective: Delete organization hierarchy. Do not infer continuation beyond captured controls.

### Plan and create the organization hierarchy in Dynamics 365 Business Central (90.10.010.601)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

Plan and create the organization hierarchy

### Acquire or start new companies with Dynamics 365 Finance (90.10.010.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Dynamics 365 Finance supports the acquisition or creation of new companies by enabling rapid setup of legal entities, operating units, and integration with existing structures. The system facilitates onboarding, data migration, and compliance configuration for new entities.

#### Onboard a new legal entity in Dynamics 365 Finance (90.10.010.700.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Create a new legal entity and copy baseline configuration to bring the acquired or new company online.

Test cases:

- `90.10.010.700.100.100` Create the new legal entity — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Acquire or start new companies with Dynamics 365 Business Central (90.10.010.701)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

### Dissolve a company with Dynamics 365 Finance (90.10.010.725)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Dissolving a company in Dynamics 365 Finance involves deactivating legal entities, archiving data, and ensuring compliance with regulatory requirements. The process includes finalizing financials, settling intercompany balances, and updating organizational hierarchies.

#### Deactivate and archive a legal entity in Dynamics 365 Finance (90.10.010.725.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Finalize financials, settle intercompany balances, and deactivate a legal entity while retaining records.

Test cases:

- `90.10.010.725.100.100` Deactivate the legal entity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Dissolve a company with Dynamics 365 Business Central (90.10.010.726)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Organization structure

### Merge two or more companies with Dynamics 365 Finance (90.10.010.750)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Merging companies in Dynamics 365 Finance involves combining legal entities, consolidating financials, and integrating master data. The process supports regulatory compliance, data migration, and updating organizational hierarchies.

#### Consolidate legal entities via data migration in Dynamics 365 Finance (90.10.010.750.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Combine legal entities by migrating master data and balances into a surviving entity through Data management.

Test cases:

- `90.10.010.750.100.100` Migrate data into the surviving entity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Split a company into two or more companies with Dynamics 365 Finance (90.10.010.775)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Splitting a company in Dynamics 365 Finance involves dividing legal entities, reallocating assets and liabilities, and updating organizational structures. The system supports data migration, compliance, and reporting for newly created entities.

#### Separate a legal entity via data migration in Dynamics 365 Finance (90.10.010.775.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Finance > Accounting > Organization structure

Divide a legal entity by creating new entities and reallocating master data through Data management.

Test cases:

- `90.10.010.775.100.100` Create the target entity — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.010.775.100.200` Reallocate master data and balances — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

## Develop financial period strategy (90.10.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.1 Perform planning/budgeting/forecasting
- Functional area: Business process catalog > Record to report

Define fiscal calendars, financial periods, period statuses, and date intervals that support closing, reporting, and compliance. Process type: Setup (configuration of the period framework).

### Create fiscal calendars with monthly periods in Dynamics 365 Finance (90.10.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Calendars > Fiscal calendars
- Menu item: $mi=FiscalCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

Creating fiscal calendars with monthly periods is an essential step for financial reporting, budgeting, and period-based processing. A fiscal calendar help organize the fiscal year, define periods, and provide a structure for accounting entries. A fiscal calendar contains one or more fiscal years, and each year fiscal years contains multiple periods. Fiscal periods are typically defined as months, quarters, or semesters.

#### Create a fiscal calendar with monthly periods in Dynamics 365 Finance (90.10.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Calendars > Fiscal calendars
- Menu item: $mi=FiscalCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Fiscal calendars page, create a calendar and its fiscal year with a monthly period unit so the year is divided into month periods.

Test cases:

- `90.10.020.100.100.100` Create a fiscal calendar with monthly periods — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.100.100.200` View a fiscal calendar and its periods — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.100.100.300` Rename a fiscal year — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.100.100.400` Delete a fiscal calendar — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.100.100.500` Attempt to create a calendar without a calendar ID — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

### Create fiscal calendars with monthly periods in Dynamics 365 Business Central (90.10.020.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Create fiscal calendars with monthly periods

### Create fiscal calendars with weekly periods (4-4-5, 5-4-4, 4-5-4, Straights 4's) in Dynamics 365 Finance (90.10.020.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Calendars > Fiscal calendars
- Menu item: $mi=FiscalCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

A 4-4-5 fiscal calendar is a method for organizing accounting periods that divides a year into four 13-week quarters. Each quarter is made up of two 4-week periods and one 5-week period. The 5-week period can be the first, second, or third unit in the quarter. A 4-4-5 and 5-4-4 calendar is common calendar structure for industries like retail and manufacturing. A 4-5-4 is common calendar structure for retail. hospitality, publishing and manufacturing.

#### Create a fiscal calendar with 4-4-5 weekly periods in Dynamics 365 Finance (90.10.020.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Calendars > Fiscal calendars
- Menu item: $mi=FiscalCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Fiscal calendars page, create a calendar using a weekly period unit and adjust the period end dates to a 4-4-5 (13-week quarter) pattern.

Test cases:

- `90.10.020.200.100.100` Create a fiscal calendar with a 4-4-5 pattern — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.200.100.200` View the 4-4-5 periods — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.200.100.300` Delete the fiscal calendar — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create historical annual periods in Dynamics 365 Finance (90.10.020.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Calendars > Fiscal calendars
- Menu item: $mi=FiscalCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance allows organizations to create historical annual periods, enabling the import and management of prior years’ financial data. This supports comparative reporting, audit requirements, and continuity in financial analysis. Historical periods can be configured to match legacy systems, ensuring seamless transition and data integrity.

#### Add historical fiscal years to a calendar in Dynamics 365 Finance (90.10.020.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Calendars > Fiscal calendars
- Menu item: $mi=FiscalCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Fiscal calendars page, use New year to add prior fiscal years (with their periods) to an existing calendar for historical data.

Test cases:

- `90.10.020.300.100.100` Add a historical fiscal year — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.300.100.200` View the fiscal years — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.300.100.300` Delete a fiscal year — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create historical annual periods in Dynamics 365 Business Central (90.10.020.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Create historical annual periods

### Define dynamic financial periods or date ranges in Dynamics 365 Finance (90.10.020.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Date intervals
- Menu item: $mi=LedgerPeriodCode
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamic financial periods or date changes refer to situations where the periods or date might not follow a rigid, pre-defined structure but instead adapt based on specific conditions, business requirements, or configurations. These adjustments are necessary when business have flexibility around how they manage their financial periods or how date changes are handled.

#### Define dynamic date intervals in Dynamics 365 Finance (90.10.020.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Date intervals
- Menu item: $mi=LedgerPeriodCode
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Date intervals page, create date interval codes whose start and end are relative to the current period/year (for example Current year, Previous period), so ranges adjust automatically.

Test cases:

- `90.10.020.400.100.100` Create a dynamic date interval — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.400.100.200` View a date interval — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.400.100.300` Update a date interval — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.400.100.400` Delete a date interval — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define dynamic financial periods or date ranges in Dynamics 365 Business Central (90.10.020.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamic financial periods or date changes refer to situations where the periods or date might not follow a rigid, pre-defined structure but instead adapt based on specific conditions, business requirements, or configurations. These adjustments are necessary when business have flexibility around how they manage their financial periods or how date changes are handled.

### Add new date intervals in Dynamics 365 Finance (90.10.020.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Date intervals
- Menu item: $mi=LedgerPeriodCode
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance enables users to add new date intervals, supporting the creation of custom reporting periods, operational cycles, or compliance windows. Date intervals can be used for financial analysis, budgeting, and performance tracking, and are fully integrated with the system’s reporting and workflow capabilities.

#### Add a date interval in Dynamics 365 Finance (90.10.020.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Date intervals
- Menu item: $mi=LedgerPeriodCode
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Date intervals page, add a custom date interval code with its range for use in financial reports and analysis. Shares the Date intervals form with dynamic date ranges (.400).

Test cases:

- `90.10.020.500.100.100` Add a date interval — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.020.500.100.200` View date intervals — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure date interval in Dynamics 365 Finance (90.10.020.500.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Date intervals
- Menu item: DateIntervals
- Functional area: Functional areas > Finance > Accounting > Accounting

Define a date interval code, description and start and end date rules for the intended financial reporting period.

Test cases:

- `90.10.020.500.210.100` Create date interval — Prerequisite: open the cached Date intervals page and perform one profile-supported objective: Create date interval. Do not infer continuation beyond captured controls.
- `90.10.020.500.210.200` Delete date interval — Prerequisite: open the cached Date intervals page and perform one profile-supported objective: Delete date interval. Do not infer continuation beyond captured controls.

### Change the fiscal calendar for a company in Dynamics 365 Finance (90.10.020.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance allows organizations to change the fiscal calendar for a company, supporting mergers, acquisitions, regulatory changes, or strategic shifts. The system manages the transition, ensuring data integrity, compliance, and continuity in financial reporting.

#### Assign a fiscal calendar to the ledger in Dynamics 365 Finance (90.10.020.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger page, set the Fiscal calendar for the legal entity's ledger so postings use the intended period framework.

Test cases:

- `90.10.020.600.100.100` Change the ledger's fiscal calendar — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Change the fiscal calendar for a company in Dynamics 365 Business Central (90.10.020.601)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

## Define posting policies (90.10.035.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.1 Manage financial policies and procedures
- Functional area: Business process catalog > Record to report

Defining posting policies in Dynamics 365 finance and operations apps establishes the rules and controls for posting financial transactions to the general ledger. This includes configuring approval workflows, segregation of duties, posting restrictions, and audit trails. Posting policies ensure that only authorized transactions are recorded, supporting compliance and internal controls.

### Create posting definitions for the Public Sector in Dynamics 365 Finance (90.10.035.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Posting definitions in Dynamics 365 Finance for the Public Sector allow organizations to define complex accounting rules for financial transactions, ensuring compliance with governmental and fund accounting requirements. These definitions automate the creation of multiple accounting entries based on transaction types, funding sources, and other criteria.

### Configure accounts for automatic transactions in Dynamics 365 Finance (90.10.035.110)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance enables configuration of accounts for automatic transactions, such as tax, discounts, rounding, and other system-generated entries. This ensures that all automated postings are directed to the correct accounts, supporting accurate financial reporting and compliance.

#### Configure accounts for automatic transactions in Dynamics 365 Finance (90.10.035.110.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Posting setup > Accounts for automatic transactions
- Menu item: &mi=Display:AccountsForAutomaticTransactions
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain General Ledger > Posting setup > Accounts for automatic transactions for the parent scenario.

Test cases:

- `90.10.035.110.010.100` View account for automatic transactions — Review an approved existing automatic posting-type/main-account relationship on Accounts for automatic transactions. Open the requested company context, identify the exact posting type in Grid and compare its main account and derived name. An empty or ambiguous result is reported without creating default types or assigning an account.

### Configure accounts for automatic transactions in Dynamics 365 Business Central (90.10.035.111)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Configure general journal names in Dynamics 365 Finance (90.10.035.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Journal names
- Menu item: &mi=LedgerJournalSetup
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/finance-insights/external-data-in-cash-flow; https://learn.microsoft.com/dynamics365/finance/general-ledger/general-journal-processing; https://learn.microsoft.com/dynamics365/finance/general-ledger/ledger-journal-types; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher-faq; https://learn.microsoft.com/dynamics365/finance/general-ledger/subledger-transfer; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-advanced-rules-journals; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books

General journal names in Dynamics 365 Finance allow organizations to categorize and control different types of journal entries, such as accruals, adjustments, and recurring entries. This configuration supports workflow routing, approval processes, and reporting.

#### Configure allowed LATAM payment document type actions for journals (90.10.035.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Journal names
- Menu item: &mi=LedgerJournalSetup
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-journal-name-configuration; https://learn.microsoft.com/dynamics365/finance/finance-insights/external-data-in-cash-flow; https://learn.microsoft.com/dynamics365/finance/general-ledger/general-journal-processing; https://learn.microsoft.com/dynamics365/finance/general-ledger/ledger-journal-types; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher-faq; https://learn.microsoft.com/dynamics365/finance/general-ledger/subledger-transfer; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-advanced-rules-journals; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books

This process enables the creation and configuration of journals required to record transactions across different modules. It also incorporates LATAM-specific capabilities to define the allowed payment and collection methods for each journal, ensuring proper control over how transactions are registered.

Test cases:

- `90.10.035.200.100.100` Add allowed actions to a journal — This process enables the creation and configuration of journals required to record transactions across different modules. It also incorporates LATAM-specific capabilities to define the allowed payment and collection methods for each journal, ensuring proper control over how transactions are registered.
- `90.10.035.200.100.200` Edit allowed actions to a journal — This process enables the creation and configuration of journals required to record transactions across different modules. It also incorporates LATAM-specific capabilities to define the allowed payment and collection methods for each journal, ensuring proper control over how transactions are registered.
- `90.10.035.200.100.300` Remove allowed actions to a journal — This process enables the creation and configuration of journals required to record transactions across different modules. It also incorporates LATAM-specific capabilities to define the allowed payment and collection methods for each journal, ensuring proper control over how transactions are registered.

#### Configure default LATAM document classes for journal account types (90.10.035.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Journal names
- Menu item: &mi=LedgerJournalSetup
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-journal-name-configuration; https://learn.microsoft.com/dynamics365/finance/finance-insights/external-data-in-cash-flow; https://learn.microsoft.com/dynamics365/finance/general-ledger/general-journal-processing; https://learn.microsoft.com/dynamics365/finance/general-ledger/ledger-journal-types; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher-faq; https://learn.microsoft.com/dynamics365/finance/general-ledger/subledger-transfer; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-advanced-rules-journals; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books

This process enables the creation and configuration of journals required to record transactions across different modules. It also incorporates LATAM-specific capabilities to define the allowed payment and collection methods for each journal, ensuring proper control over how transactions are registered.

Test cases:

- `90.10.035.200.200.100` Add a default document class for a journal account type — This process enables the creation and configuration of journals required to record transactions across different modules. It also incorporates LATAM-specific capabilities to define the allowed payment and collection methods for each journal, ensuring proper control over how transactions are registered.
- `90.10.035.200.200.200` Remove a default document class for a journal account type — This process enables the creation and configuration of journals required to record transactions across different modules. It also incorporates LATAM-specific capabilities to define the allowed payment and collection methods for each journal, ensuring proper control over how transactions are registered.

#### Create and configure journal description in Dynamics 365 Finance (90.10.035.200.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Journal setup > Journal descriptions
- Menu item: JournalDescriptions
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain journal description identifiers, search names and descriptions for consistent journal entry text.

Test cases:

- `90.10.035.200.210.100` Create journal description — Prerequisite: open the cached Journal descriptions page and perform one profile-supported objective: Create journal description. Do not infer continuation beyond captured controls.
- `90.10.035.200.210.200` View journal description — Prerequisite: open the cached Journal descriptions page and perform one profile-supported objective: View journal description. Do not infer continuation beyond captured controls.
- `90.10.035.200.210.300` Delete journal description — Prerequisite: open the cached Journal descriptions page and perform one profile-supported objective: Delete journal description. Do not infer continuation beyond captured controls.

#### Maintain journal names in Dynamics 365 Finance (90.10.035.200.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Journal setup > Journal names
- Menu item: ACOJournalName_BR
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Journal names surface to perform the profile-supported setup and maintenance actions for journal names. Steps stay within cached form controls and stop at any uninspected continuation boundary.

Test cases:

- `90.10.035.200.310.100` Review journal names — Prerequisite: open the cached Journal names surface. Verify one concrete objective: review journal names using only captured controls and fields.

### Configure general journal names in Dynamics 365 Business Central (90.10.035.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Configure posting definitions for the Public Sector in Dynamics 365 Finance (90.10.035.210)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

### Define general journal number sequences in Dynamics 365 Finance (90.10.035.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Number sequences in Dynamics 365 Finance ensure that each general journal entry is assigned a unique identifier, supporting auditability, traceability, and compliance. Organizations can configure number sequences for different journal types and entities.

#### Configure general ledger number sequences in Dynamics 365 Finance (90.10.035.300.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters > Number sequences
- Menu item: &mi=Display:LedgerParameters
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/example-balanced-journals-interunit-accounting; https://learn.microsoft.com/dynamics365/finance/general-ledger/global-withholding-tax-overview; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher; https://learn.microsoft.com/dynamics365/finance/general-ledger/one-voucher-faq; https://learn.microsoft.com/dynamics365/finance/general-ledger/posting-definitions; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/close-fiscal-year; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/journalize-posted-journal-entries; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-negative-debits-credits; https://learn.microsoft.com/dynamics365/finance/localizations/china/set-up-chinese-vouchers; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-exchange-rate-adjustments; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-vat-exchange-rate; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-adjustment-inflation-declaration-report; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-electronic-ledger-accounting-statements; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-japan-consumption-tax-report; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00007-self-billed-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00010-gst-gaf-files-required-format; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-saf-pd-implementation-details; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-saf-pd-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-saf-pd-setup; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-standard-audit-file-saf; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-standard-audit-file-saf-fa; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-standard-audit-file-saf-kr; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-standard-audit-file-saf-mag; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-standard-audit-file-saf-pd; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-standard-audit-file-saf-vat; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-standard-audit-file-saf-wb; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-vdek; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-vdek-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-vdek-scenarios; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-vdek-setup; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-cash-discount-applied-invoice; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-reverse-charge-vat-item-groups; https://learn.microsoft.com/dynamics365/finance/public-sector/advanced-ledger-entries-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/general-ledger-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/posting-definitions-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/settlement-priority-public-sector

Configure and maintain Number sequences: General Ledger for the parent scenario.

Test cases:

- `90.10.035.300.010.100` View general ledger number sequences — From the Dynamics 365 home page, open General ledger parameters in the approved company and NumberSeqTab. Resolve each requested existing Reference and compare its Description and nested number-sequence code with the approved mapping. This is Read only: do not create references, change assignments, Save, generate numbers or run financial processing.
- `90.10.035.300.010.200` Update general ledger number sequences — Update only an approved existing General ledger reference-to-number-sequence mapping in the authorized company. Read the before-image, use the actual code lookup, compare the returned parent reference/code, Save once and independently Refresh/reopen the Number sequences tab. References are system-defined and cannot be created here; existing-code assignment is not generic number-sequence creation, reset or generation.

### Define general journal number sequences in Dynamics 365 Business Central (90.10.035.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Define financial reason codes in Dynamics 365 Finance (90.10.035.310)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Financial reason codes in Dynamics 365 Finance allow organizations to capture the rationale for journal entries, adjustments, and corrections. This supports auditability, compliance, and transparency in financial operations.

#### Configure ledger reasons (90.10.035.310.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Ledger reasons
- Menu item: &mi=Display:LedgerReasons
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/accounts-receivables-set-up-overview; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/letter-guarantee-transaction; https://learn.microsoft.com/dynamics365/finance/localizations/czech-republic/emea-cze-credit-note-cash-discount

Configure and maintain General Ledger > Journal setup > Ledger reasons for the parent scenario.

Test cases:

- `90.10.035.310.010.100` Create ledger reason — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.035.310.010.200` View ledger reason — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.035.310.010.300` Delete ledger reason — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure financial reasons for general ledger journals in Dynamics 365 Finance (90.10.035.310.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Journal setup > Financial reasons
- Menu item: &mi=Display:FinancialReasons
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain General Ledger > Journal setup > Financial reasons for the parent scenario.

Test cases:

- `90.10.035.310.020.100` Create financial reason — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.035.310.020.200` View financial reason — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.035.310.020.300` Update financial reason — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.035.310.020.400` Delete financial reason — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.035.310.020.500` Attempt to create financial reason without default comment — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

### Set up general journal parameters in Dynamics 365 Finance (90.10.035.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

General journal parameters in Dynamics 365 Finance control how journals are created, posted, and approved. Parameters include default values, posting restrictions, approval requirements, and integration with workflows.

### Set up general journal parameters in Dynamics 365 Business Central (90.10.035.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Define posting profiles in Dynamics 365 Finance (90.10.035.410)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Posting profiles in Dynamics 365 Finance determine how transactions from subledgers (AP, AR, inventory, etc.) are posted to the general ledger. Organizations can configure profiles for different transaction types, customers, vendors, and products.

### Configure journal validation and approval rules in Dynamics 365 Finance (90.10.035.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Journal validation and approval rules in Dynamics 365 Finance allow organizations to enforce controls over journal entry creation, review, and posting. Rules can require specific approvals, validate data, and restrict posting based on criteria.

### Set up posting definitions in Dynamics 365 Finance (90.10.035.510)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Posting definitions automate the creation of accounting entries for complex transactions, supporting regulatory requirements and fund accounting. Dynamics 365 Finance allows organizations to define rules for how transactions are posted based on transaction type and account combinations.

#### Create and configure a posting definition in Dynamics 365 Finance (90.10.035.510.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Posting setup > Posting definitions
- Menu item: JournalizingDefinition
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Posting definitions surface to create and configure a posting definition in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.035.510.210.100` Create a new version of a posting definition — Use the New version action for an existing posting definition to prepare a separately effective version. A version can take effect in a future fiscal period. This test case is distinct from creating a new posting-definition identity.
- `90.10.035.510.210.200` View posting definition — Prerequisite: open the cached Posting definitions page and perform one profile-supported objective: View posting definition. Do not infer continuation beyond captured controls.
- `90.10.035.510.210.300` Transaction posting definitions — Prerequisite: open the cached Posting definitions page and perform one profile-supported objective: Transaction posting definitions. Do not infer continuation beyond captured controls.
- `90.10.035.510.210.400` Posting definition — Prerequisite: open the cached Posting definitions page and perform one profile-supported objective: Posting definition. Do not infer continuation beyond captured controls.
- `90.10.035.510.210.500` View posting definition versions as of a date — Use As of date on Posting definitions to apply an approved date and explicit Display all records choice, then review the intended definition versions. Current-date absence does not establish all-version absence. Refresh or reopening can reset the view choice; confirm it before interpreting the results.
- `90.10.035.510.210.600` Create a posting definition header — Create a new posting-definition identity through New, not New version. Enter the approved definition code, Description and Module, verify its intended effective and expiration dates, Save and review the saved header in the approved company. Stop on unexpected version-date changes. Match/generated entries, activation, posting tests and transaction assignments are separate operations.

#### Maintain entries for a posting definition in Dynamics 365 Finance (90.10.035.510.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Posting setup > Posting definitions
- Menu item: PostingDefinitions
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Posting definitions surface to maintain entries for a posting definition in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.035.510.220.100` View entries — Prerequisite: open the cached Posting definitions page and perform one profile-supported objective: View entries. Do not infer continuation beyond captured controls.

#### Maintain linked definitions for a posting definition in Dynamics 365 Finance (90.10.035.510.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Posting setup > Posting definitions
- Menu item: PostingDefinitions
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Posting definitions surface to maintain linked definitions for a posting definition in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.035.510.230.100` View linked definitions — Prerequisite: open the cached Posting definitions page and perform one profile-supported objective: View linked definitions. Do not infer continuation beyond captured controls.

### Set up posting definitions in Dynamics 365 Business Central (90.10.035.511)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Manually approve journals outside the system (90.10.035.600)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Manual approval of journals outside Dynamics 365 Finance refers to processes where journal entries are reviewed and approved using external tools or offline methods before being entered or posted in the system.

### Set up subledger to ledger transfer rules in Dynamics 365 Finance (90.10.035.610)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Subledger to ledger transfer rules in Dynamics 365 Finance control how transactions from subledgers are posted to the general ledger, ensuring accurate mapping, timing, and reconciliation.

### Use Power Automate flows with Business events to approve journals in Dynamics 365 Finance (90.10.035.700)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Power Automate flows integrated with business events in Dynamics 365 Finance enable automated approval workflows for journal entries, leveraging notifications, conditional logic, and integration with external systems.

### Use Power Automate flows with Business events to approve journals in Dynamics 365 Business Central (90.10.035.701)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Define fleet posting policies in Dynamics 365 Supply Chain Management (90.10.035.702)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Finance > Accounting > Accounting

### Define rental revenue posting policies in Dynamics 365 Supply Chain Management (90.10.035.703)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Finance > Accounting > Accounting

### Use Workflows to approve journals in Dynamics 365 Finance (90.10.035.800)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance supports configurable workflows for journal entry approval, enabling organizations to enforce segregation of duties, multi-level approvals, and audit trails.

### Use Workflows to approve journals in Dynamics 365 Business Central (90.10.035.801)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Configure the Financial period close workspace for period end in Dynamics 365 Finance (90.10.035.900)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

The Financial period close workspace in Dynamics 365 Finance provides a centralized dashboard for managing, tracking, and coordinating all activities required to close financial periods. It enables assignment of tasks, monitoring of completion status, collaboration among stakeholders, and visibility into bottlenecks or delays.

### Configure the Financial period close workspace for Quarter end process in Dynamics 365 Finance (90.10.035.910)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

The Financial period close workspace in Dynamics 365 Finance can be configured to support quarter-end close activities, including task assignment, progress tracking, and collaboration among stakeholders.

### Configure the Financial period close workspace for Year end process in Dynamics 365 Finance (90.10.035.920)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

### Use basic approvals for journal entries in Dynamics 365 Finance (90.10.035.930)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Basic approval workflows in Dynamics 365 Finance allow organizations to require simple, single-level approval for journal entries before posting, supporting segregation of duties and auditability.

### Manage LATAM parameters for posting policies in Dynamics 365 Finance (90.10.035.940)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Functionalities; Organization administration > Setup > LATAM  > LATAM parameters > Mandatory document class in journal; Organization administration > Setup > LATAM  > LATAM parameters > Values
- Menu item: &mi=LTMParametersAccountTypeSetupPageLTM; &mi=LTMParametersFunctionalitiesTpageLTM; &mi=LTMParametersTPageValuesLTM
- Functional area: Functional areas > Finance > Accounting > Accounting

This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

#### Configure LATAM mandatory document classes in journals (90.10.035.940.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Mandatory document class in journal
- Menu item: &mi=LTMParametersAccountTypeSetupPageLTM
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters

Test cases:

- `90.10.035.940.100.100` Enable a mandatory document class in a journal — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.
- `90.10.035.940.100.200` Disable a mandatory document class in a journal — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

#### Configure LATAM posting functionalities (90.10.035.940.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Functionalities
- Menu item: &mi=LTMParametersFunctionalitiesTpageLTM
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters

Test cases:

- `90.10.035.940.200.100` Enable a LATAM posting functionality — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.
- `90.10.035.940.200.200` Disable a LATAM posting functionality — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

#### Configure payment transaction values and behavior settings (90.10.035.940.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Values
- Menu item: &mi=LTMParametersTPageValuesLTM
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters

Test cases:

- `90.10.035.940.300.100` Set a payment transaction value parameter — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.
- `90.10.035.940.300.200` Edit a payment transaction value parameter — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

## Develop chart of accounts strategy (90.10.040.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.1 Maintain chart of accounts
- Functional area: Business process catalog > Record to report

Design the chart of accounts: main accounts, financial dimensions, financial tags, and account structures that support reporting, analysis, and compliance. Process type: Setup.

### Configure financial dimension defaults and integrations in Dynamics 365 Finance (90.10.040.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Accounting

#### Configure financial dimensions for integrating applications in Dynamics 365 Finance (90.10.040.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Dimensions > Financial dimension configuration for integrating applications
- Menu item: &mi=Display:FinancialDimensionConfigIntegApp
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain General Ledger > Chart of accounts > Dimensions > Financial dimension configuration for integrating applications for the parent scenario.

Test cases:

- `90.10.040.010.010.100` Add financial dimension integration configuration — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.010.200` View financial dimension integration configuration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.010.300` Update financial dimension integration configuration — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.010.400` Delete financial dimension integration configuration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.010.500` Attempt to add financial dimension integration configuration without dimension format name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure financial dimension default templates in Dynamics 365 Finance (90.10.040.010.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Dimensions > Financial dimension default templates
- Menu item: &mi=Display:FinancialDimensionDefaultTemplate
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/maintain-financial-dimension-default-templates

Configure and maintain General Ledger > Chart of accounts > Dimensions > Financial dimension default templates for the parent scenario.

Test cases:

- `90.10.040.010.020.100` Create financial dimension default template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.200` View financial dimension default template — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.300` Update financial dimension default template — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.400` Delete financial dimension default template — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.500` Add distribution percentage to financial dimension default template — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.600` Remove distribution percentage from financial dimension default template — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.700` Validate financial dimension default template data integrity — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.800` Attempt to create a financial dimension default template without a template ID — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.020.900` Attempt to add a distribution percentage without a percent — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure financial dimension service parameters in Dynamics 365 Finance (90.10.040.010.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Dimensions > Financial dimension service parameters
- Menu item: &mi=Display:FinancialDimensionServiceIntegrationParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain General Ledger > Chart of accounts > Dimensions > Financial dimension service parameters for the parent scenario.

Test cases:

- `90.10.040.010.030.100` Add financial dimension service configuration — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.030.200` View financial dimension service configuration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.030.300` Update financial dimension service configuration — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.030.400` Delete financial dimension service configuration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.010.030.500` Attempt to add financial dimension service configuration without dimension format name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure financial dimension set in Dynamics 365 Finance (90.10.040.010.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Dimensions > Financial dimension sets
- Menu item: FinancialDimensionSets
- Functional area: Functional areas > Finance > Accounting > Accounting

Define a financial dimension set with an identifier and name, and review its balance status for ledger balance inquiries.

Test cases:

- `90.10.040.010.210.100` Create financial dimension set — Prerequisite: open the cached Financial dimension sets page and perform one profile-supported objective: Create financial dimension set. Do not infer continuation beyond captured controls.
- `90.10.040.010.210.200` View financial dimension set — Prerequisite: open the cached Financial dimension sets page and perform one profile-supported objective: View financial dimension set. Do not infer continuation beyond captured controls.
- `90.10.040.010.210.300` Balance status — Prerequisite: open the cached Financial dimension sets page and perform one profile-supported objective: Balance status. Do not infer continuation beyond captured controls.
- `90.10.040.010.210.400` Disable balances — Prerequisite: open the cached Financial dimension sets page and perform one profile-supported objective: Disable balances. Do not infer continuation beyond captured controls.
- `90.10.040.010.210.500` Delete financial dimension set — Prerequisite: open the cached Financial dimension sets page and perform one profile-supported objective: Delete financial dimension set. Do not infer continuation beyond captured controls.

#### Add financial dimensions to a financial dimension set in Dynamics 365 Finance (90.10.040.010.220)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Dimensions > Financial dimension sets
- Menu item: FinancialDimensionSets
- Functional area: Functional areas > Finance > Accounting > Accounting

Add the required financial dimensions to a financial dimension set in the order used to summarize ledger balances.

Test cases:

- `90.10.040.010.220.100` Add financial dimension — Prerequisite: open the cached Financial dimension sets page and perform one profile-supported objective: Add financial dimension. Do not infer continuation beyond captured controls.
- `90.10.040.010.220.200` Remove financial dimension — Prerequisite: open the cached Financial dimension sets page and perform one profile-supported objective: Remove financial dimension. Do not infer continuation beyond captured controls.

### Configure the ledger for a single company in Dynamics 365 Finance (90.10.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

Configuring the ledger for single company refers to process of setting up the financial accounting system specifically for one legal entity (a company) within the ERP system. A legal entity in system refers to an independent company or organization that has its own financial book, such as balance sheet, profit & loss statement, and general ledger. when you configure a ledger for single company, you're essentially defining how that particular company's financial transactions will be managed and processed within the system, including it's accounting structure, chart of accounts, fiscal periods, currencies, and other essential financial configuration.

#### Configure balance control accounts in Dynamics 365 Finance (90.10.040.100.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Accounts > Balance control accounts
- Menu item: &mi=Display:BalanceControlAccounts
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain General Ledger > Chart of accounts > Accounts > Balance control accounts for the parent scenario.

Test cases:

- `90.10.040.100.050.100` Create balance control account — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.050.200` View balance control account — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.050.300` Delete balance control account — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure ledger account aliases in Dynamics 365 Finance (90.10.040.100.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Accounts > Ledger account alias
- Menu item: &mi=Display:LedgerAccountAlias
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/set-up-ledger-account-alias

Configure and maintain General Ledger > Chart of accounts > Accounts > Ledger account alias for the parent scenario.

Test cases:

- `90.10.040.100.060.100` Create ledger account alias — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.060.200` View ledger account alias — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.060.300` Update ledger account alias — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.060.400` Delete ledger account alias — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.060.500` Attempt to create a ledger account alias without a ledger account alias — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.060.600` Attempt to create a ledger account alias without a ledger account alias definition — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the ledger core settings in Dynamics 365 Finance (90.10.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger page for the legal entity, set the mandatory core settings: chart of accounts, accounting currency and its exchange rate type, fiscal calendar, and the optional reporting currency and balancing financial dimension.

Test cases:

- `90.10.040.100.100.100` Configure the ledger core settings — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.100.200` View the ledger core settings — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.100.300` Attempt to change the accounting currency after it is in use — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Assign account structures to the ledger in Dynamics 365 Finance (90.10.040.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger page, add or remove the account structures assigned to the legal entity's ledger so that valid account and dimension combinations can be used in postings.

Test cases:

- `90.10.040.100.200.100` Add an account structure to the ledger — From the Dynamics 365 home page, open the ledger for @company. In Account structures, add the approved active @accountStructure using Add, the selection list and Select, then save the change. Use a structure with no overlapping account/dimension combinations in this ledger. Wait for the current ledger change and unposted-transaction synchronization to finish before changing an account structure in another legal entity.
- `90.10.040.100.200.200` Remove an account structure from the ledger — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure cash control configuration in Dynamics 365 Finance (90.10.040.100.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Cash control configuration
- Menu item: PSNCashControlConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain cash control participation and thresholds for the legal entity's cash accounts.

Test cases:

- `90.10.040.100.210.100` Create cash control configuration — Prerequisite: open the cached Cash control configuration page and perform one profile-supported objective: Create cash control configuration. Do not infer continuation beyond captured controls.
- `90.10.040.100.210.200` View cash control configuration — Prerequisite: open the cached Cash control configuration page and perform one profile-supported objective: View cash control configuration. Do not infer continuation beyond captured controls.
- `90.10.040.100.210.300` Delete cash control configuration — Prerequisite: open the cached Cash control configuration page and perform one profile-supported objective: Delete cash control configuration. Do not infer continuation beyond captured controls.

#### Create and configure process automation in Dynamics 365 Finance (90.10.040.100.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Process automations
- Menu item: LedgerSettlementsProcessScheduleSeries
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Process automations surface to create and configure process automation in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.040.100.220.100` View process automation — From the Dynamics 365 home page, open General ledger > Ledger setup > Process automations. Select the existing scheduled series identified by its Name, Type and Company, then compare its displayed schedule and enabled state with the approved series configuration. This is a read-only review; do not create, edit, initialize, disable or run the series.
- `90.10.040.100.220.200` Create new process automation — Create the requested Ledger settlements process-automation series from the Dynamics 365 home page in the approved legal entity. Choose its exact type, verify company, and configure the General wizard and Ledger settlements criteria from supplied policy. Required main-account and posting-layer matching means equal transaction values, not a separate posting-layer input. Do not substitute automatic-netting rules, modify ledger parameters, initialize types, create occurrences or run settlement.
- `90.10.040.100.220.300` Initialize process automations — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Initialize process automations. Do not infer continuation beyond captured controls.
- `90.10.040.100.220.400` Edit — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Edit. Do not infer continuation beyond captured controls.
- `90.10.040.100.220.500` View occurrences — Prerequisite: open the cached Process automations page and perform one profile-supported objective: View occurrences. Do not infer continuation beyond captured controls.

#### Configure currency valuation accounts for the ledger in Dynamics 365 Finance (90.10.040.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger page, set the main accounts used to post currency valuation (revaluation) differences: realized and unrealized gain and loss accounts. These accounts are consumed later by the Revalue currency process (90.60.060).

Test cases:

- `90.10.040.100.300.100` Set the currency valuation accounts — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.100.300.200` View the currency valuation accounts — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create a transaction posting definition assignment in Dynamics 365 Finance (90.10.040.100.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Transaction posting definitions
- Menu item: &mi=Display:JournalizingDefinitionTrans
- Functional area: Functional areas > Finance > Accounting > Accounting

Assign an approved posting definition to a transaction category on the captured module tab. Ask which transaction types require specialized posting logic and who approves the accounting pattern; listen for manual reclassification, duplicate assignments, and differing fund or event treatment.

Test cases:

- `90.10.040.100.500.100` Create a purchasing transaction posting definition assignment — Test type: Create. Use New on the captured Purchasing tab and enter only project-supplied grid values.

### Configure the ledger for a single company in Dynamics 365 Business Central (90.10.040.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure the ledger for a single company

### Define country-specific chart of accounts in Dynamics 365 Finance (90.10.040.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Main accounts
- Menu item: $mi=MainAccountDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Define country specific chart of account means configuring chart of account (COA) in a way that it adheres to the specific accounting rules, standards, and requirements of a particular country or region. The chart of accounts is a structured list of all accounts used by an organization for financial reporting and recording transactions.  A country specific chart of account typically involves configuring account structure to ensure that it reflects the requirements of specific country or region.

#### Create country-specific main accounts in Dynamics 365 Finance (90.10.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Main accounts
- Menu item: $mi=MainAccountDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Main accounts page, create the main accounts required by the country's statutory chart of accounts, with the correct type and category.

Test cases:

- `90.10.040.200.100.100` Create a main account — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.200.100.200` View a main account — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain charts of accounts - all in Dynamics 365 Finance (90.10.040.200.310)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Accounts > Chart of accounts
- Menu item: LedgerChartOfAccounts
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Charts of accounts - all surface to perform the profile-supported setup and maintenance actions for charts of accounts - all. Steps stay within cached form controls and stop at any uninspected continuation boundary.

Test cases:

- `90.10.040.200.310.100` Automatic account type selection for charts of accounts - all — Prerequisite: open the cached Charts of accounts - all surface. Verify one concrete objective: automatic account type selection for charts of accounts - all using only captured controls and fields.
- `90.10.040.200.310.200` Create charts of accounts - all — Prerequisite: open the cached Charts of accounts - all surface. Verify one concrete objective: create charts of accounts - all using only captured controls and fields.

### Define country-specific chart of accounts in Dynamics 365 Business Central (90.10.040.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Define country-specific chart of accounts

### Share your chart of accounts across companies in Dynamics 365 Finance (90.10.040.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

Sharing the chart of accounts across multiple companies (legal entities) in Dynamics 365 Finance and Operations offers a powerful way to ensure consistency in financial reporting while still allowing for the flexibility needed for local compliance and reporting requirements. By using a global chart of accounts and linking it to individual legal entities, you can achieve streamlined accounting across subsidiaries or branches in different regions while simplifying consolidation, reporting and compliance. Sharing a chart of accounts across multiple companies allows you to maintain a consistent accounting structure while still catering to the individual needs of each legal entity.

#### Assign a shared chart of accounts to multiple ledgers in Dynamics 365 Finance (90.10.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger
- Menu item: $mi=Ledger
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger page for each legal entity, assign the same shared chart of accounts so companies share one account structure.

Test cases:

- `90.10.040.300.100.100` Assign the shared chart of accounts — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure main account category in Dynamics 365 Finance (90.10.040.300.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Accounts > Main account categories
- Menu item: MainAccountCategory
- Functional area: Functional areas > Finance > Accounting > Accounting

Create a main account category with its description and main account type, then link the main accounts that belong to that reporting classification.

Test cases:

- `90.10.040.300.210.100` Create main account category — Prerequisite: open the cached Main account categories page and perform one profile-supported objective: Create main account category. Do not infer continuation beyond captured controls.
- `90.10.040.300.210.200` View main account category — Prerequisite: open the cached Main account categories page and perform one profile-supported objective: View main account category. Do not infer continuation beyond captured controls.
- `90.10.040.300.210.300` Link main accounts — Prerequisite: open the cached Main account categories page and perform one profile-supported objective: Link main accounts. Do not infer continuation beyond captured controls.

### Share your chart of accounts across companies in Dynamics 365 Business Central (90.10.040.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Share your chart of accounts across companies

### Define cost accounting ledgers in Dynamics 365 Finance (90.10.040.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Ledger setup > Cost accounting ledgers
- Menu item: $mi=CAMCostAccountingLedger
- Functional area: Functional areas > Finance > Accounting > Accounting

Defining cost accounting ledgers in Dynamics 365 Finance allows organizations to track, allocate, and analyze costs independently from the financial ledger, supporting management accounting and operational decision-making.

#### Define a cost accounting ledger in Dynamics 365 Finance (90.10.040.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Ledger setup > Cost accounting ledgers
- Menu item: $mi=CAMCostAccountingLedger
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Cost accounting ledgers page, create a cost accounting ledger with its name and cost element dimension to support management accounting.

Test cases:

- `90.10.040.400.100.100` Define a cost accounting ledger — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.400.100.200` View a cost accounting ledger — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Review cost accounting ledger setup in Dynamics 365 Finance (90.10.040.400.210)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Ledger setup > Cost accounting ledgers
- Menu item: CAMCostAcountingLedger
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the cached Cost accounting ledger details surface to review cost accounting ledger setup in Dynamics 365 Finance. Follow captured controls only.

Test cases:

- `90.10.040.400.210.100` View cost accounting ledger details — Starting from the Cost accounting ledger details page, perform the profile-supported operation: View cost accounting ledger details.

#### Manage control units for a cost accounting ledger in Dynamics 365 Finance (90.10.040.400.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Ledger setup > Cost accounting ledgers
- Menu item: CAMCostAcountingLedger
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the cached Cost accounting ledger details surface to manage control units for a cost accounting ledger in Dynamics 365 Finance. Follow captured controls only.

Test cases:

- `90.10.040.400.220.100` Open control units — Starting from the Cost accounting ledger details page, perform the profile-supported operation: Open control units.

#### Maintain data connector system instance in Dynamics 365 Finance (90.10.040.400.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Setup > Data connector system instances
- Menu item: CAMDataConnectorSystemInstance
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the cached Data connector system instances profile to maintain the data connector system instance setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `90.10.040.400.910.100` Update data connector system instance — Perform the profile-supported operation 'Update data connector system instance' for Data connector system instances. Do not infer continuation beyond captured controls.
- `90.10.040.400.910.200` View data connector system instance — Perform the profile-supported operation 'View data connector system instance' for Data connector system instances. Do not infer continuation beyond captured controls.

### Define global inventory accounting ledgers in Dynamics 365 Finance (90.10.040.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Inventory accounting > Global inventory accounting ledgers
- Menu item: $mi=CostConfigurationLedger
- Functional area: Functional areas > Finance > Accounting > Accounting

Global inventory accounting ledgers in Dynamics 365 Finance enable organizations to track inventory values, costs, and movements across multiple entities and jurisdictions, supporting global operations and compliance.

#### Configure global inventory accounting ledger calendars (90.10.040.500.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Global inventory accounting > Setup > Calendars > Global inventory accounting ledger calendars
- Menu item: &mi=Display:CostAccountingLedgerCalendar
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain Global inventory accounting > Setup > Calendars > Global inventory accounting ledger calendars for the parent scenario.

Test cases:

- `90.10.040.500.040.100` View global inventory accounting ledger calendar — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure global inventory accounting ledgers in Dynamics 365 Supply Chain Management (90.10.040.500.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Global inventory accounting > Setup > Global inventory accounting ledgers
- Menu item: &mi=Display:CostConfigurationLedger
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain Global inventory accounting > Setup > Global inventory accounting ledgers for the parent scenario.

Test cases:

- `90.10.040.500.050.010` Create global inventory accounting ledger — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.500.050.020` View global inventory accounting ledger — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.500.050.030` Update global inventory accounting ledger — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.500.050.040` Delete global inventory accounting ledger — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.500.050.050` Configure global inventory accounting ledger calendars — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.

#### Configure global inventory accounting parameters in Dynamics 365 Supply Chain Management (90.10.040.500.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Global inventory accounting > Setup > Global inventory accounting parameters
- Menu item: &mi=Display:CostUICostAccountingServiceParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain Global inventory accounting > Setup > Global inventory accounting parameters for the parent scenario.

Test cases:

- `90.10.040.500.060.010` View global inventory accounting parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.500.060.020` Update global inventory accounting parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Define a global inventory accounting ledger in Dynamics 365 Finance (90.10.040.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Inventory accounting > Global inventory accounting ledgers
- Menu item: $mi=CostConfigurationLedger
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Global inventory accounting ledgers page, create an inventory accounting ledger to value inventory across entities.

Test cases:

- `90.10.040.500.100.100` Define a global inventory accounting ledger — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Create a financial tag in Dynamics 365 Finance (90.10.040.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Financial tags > Financial tags
- Menu item: $mi=FinancialTags
- Functional area: Functional areas > Finance > Accounting > Accounting

Financial tags in Dynamics 365 Finance allow organizations to add custom identifiers to transactions for enhanced tracking, reporting, and analysis beyond standard dimensions.

#### Create a financial tag in Dynamics 365 Finance (90.10.040.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Financial tags > Financial tags
- Menu item: $mi=FinancialTags
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Financial tags page, create a financial tag with a value type and (optionally) a backing entity, then activate it.

Test cases:

- `90.10.040.600.100.100` Create a financial tag — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.600.100.200` Activate a financial tag — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain financial tags in Dynamics 365 Finance (90.10.040.600.310)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Financial tags > Financial tags
- Menu item: FinTagConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain financial tag definitions, value types and activation state for the legal entity.

Test cases:

- `90.10.040.600.310.100` Create financial tags — Prerequisite: open the cached Financial tags surface. Verify one concrete objective: create financial tags using only captured controls and fields.
- `90.10.040.600.310.200` Activate or deactivate tags for financial tags — Prerequisite: open the cached Financial tags surface. Verify one concrete objective: activate or deactivate tags for financial tags using only captured controls and fields.
- `90.10.040.600.310.300` Financial tag rules for financial tags — Prerequisite: open the cached Financial tags surface. Verify one concrete objective: financial tag rules for financial tags using only captured controls and fields.

### Create custom financial dimensions in Dynamics 365 Finance (90.10.040.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: $mi=DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Custom financial dimensions in Dynamics 365 Finance enable organizations to track financial data by user-defined categories, such as projects, regions, or product lines, supporting granular analysis and reporting.

#### Create a custom financial dimension in Dynamics 365 Finance (90.10.040.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: $mi=DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Financial dimensions page, create a custom dimension (Use values from = Custom dimension), add its values, and activate it.

Test cases:

- `90.10.040.700.100.100` Create a custom financial dimension — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.700.100.200` Add values to the custom dimension — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.700.100.300` Activate the financial dimension — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain financial dimensions in Dynamics 365 Finance (90.10.040.700.310)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain financial dimension definitions and review the dimension values and activation state used for accounting.

Test cases:

- `90.10.040.700.310.100` Create financial dimensions — Prerequisite: open the cached Financial dimensions surface. Verify one concrete objective: create financial dimensions using only captured controls and fields.
- `90.10.040.700.310.200` Delete financial dimensions — Prerequisite: open the cached Financial dimensions surface. Verify one concrete objective: delete financial dimensions using only captured controls and fields.
- `90.10.040.700.310.300` Activate all for financial dimensions — Prerequisite: open the cached Financial dimensions surface. Verify one concrete objective: activate all for financial dimensions using only captured controls and fields.
- `90.10.040.700.310.400` Dimension values for financial dimensions — Prerequisite: open the cached Financial dimensions surface. Verify one concrete objective: dimension values for financial dimensions using only captured controls and fields.
- `90.10.040.700.310.500` Set up hierarchies for financial dimensions — Prerequisite: open the cached Financial dimensions surface. Verify one concrete objective: set up hierarchies for financial dimensions using only captured controls and fields.
- `90.10.040.700.310.600` Translations for financial dimensions — Prerequisite: open the cached Financial dimensions surface. Verify one concrete objective: translations for financial dimensions using only captured controls and fields.

#### Create and configure financial dimension in Dynamics 365 Finance (90.10.040.700.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: &mi=Display:DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Financial dimensions define the business attributes used with main accounts to classify transactions for management, statutory, operational, and analytical reporting. A dimension must be created and activated before it can participate in account structures or be consumed on transactions.

Select the appropriate source for each dimension, establish a clear name and ownership model, and review the available dimension values before activation. Coordinate the design with account structures, advanced rules, default dimensions, value security, hierarchies, translations, and integrations. Use Activate all only after the complete design has been reviewed, because activation updates the dimension framework and makes the dimensions available to dependent configuration. Avoid dimensions that duplicate information already represented by another governed attribute.

Activated dimensions are consumed across journals, subledgers, budgets, projects, assets, allocations, and reporting. Validate by adding the dimension to an account structure, posting representative combinations, and confirming inquiry and report results. Questions to ask include which business decisions require separate analysis, where values originate, and who owns their lifecycle. Listen for indicators such as dimensions created only to fix one report, uncontrolled value lists, duplicate analytical meanings, or posting combinations that users cannot interpret.

Access this configuration from multiple menu locations, including General Ledger > Chart of accounts > Dimensions > Financial dimensions; General ledger > Chart of accounts > Dimensions > Financial dimensions. These navigation paths operate on the same underlying configuration and should be implemented and reviewed once.

Test cases:

- `90.10.040.700.320.100` Create financial dimension — Perform the profile-confirmed objective 'Create financial dimension' on the captured Financial dimensions surface and stop at any uncaptured boundary.
- `90.10.040.700.320.200` View financial dimension — Perform the profile-confirmed objective 'View financial dimension' on the captured Financial dimensions surface and stop at any uncaptured boundary.
- `90.10.040.700.320.300` Activate all — Perform the profile-confirmed objective 'Activate all' on the captured Financial dimensions surface and stop at any uncaptured boundary.
- `90.10.040.700.320.400` Dimension values — Perform the profile-confirmed objective 'Dimension values' on the captured Financial dimensions surface and stop at any uncaptured boundary.
- `90.10.040.700.320.500` Set up hierarchies — Perform the profile-confirmed objective 'Set up hierarchies' on the captured Financial dimensions surface and stop at any uncaptured boundary.
- `90.10.040.700.320.600` Translations — Perform the profile-confirmed objective 'Translations' on the captured Financial dimensions surface and stop at any uncaptured boundary.

#### Create and configure associate derived financial hierarchy in Dynamics 365 Finance (90.10.040.700.610)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Associate financial hierarchies
- Menu item: AssociateFinancialHierarchies
- Functional area: Functional areas > Finance > Accounting > Accounting

Review the legal entity and its associated derived financial hierarchy for financial reporting.

Test cases:

- `90.10.040.700.610.100` View associate derived financial hierarchy — Prerequisite: open the cached Associate derived financial hierarchies page and perform one profile-supported objective: View associate derived financial hierarchy. Do not infer continuation beyond captured controls.

### Create custom financial dimensions in Dynamics 365 Business Central (90.10.040.701)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Create entity backed financial dimensions in Dynamics 365 Finance (90.10.040.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: $mi=DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Entity backed financial dimensions in Dynamics 365 Finance link financial dimensions to master data entities (e.g., customers, vendors), enabling automated and consistent tagging of transactions.

#### Create an entity-backed financial dimension in Dynamics 365 Finance (90.10.040.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: $mi=DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Financial dimensions page, create a dimension whose Use values from is an entity (for example Customers), then activate it.

Test cases:

- `90.10.040.800.100.100` Create an entity-backed financial dimension — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.800.100.200` Activate the entity-backed dimension — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Add main accounts to an existing chart of accounts in Dynamics 365 Finance (90.10.040.825)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Main accounts
- Menu item: $mi=MainAccountDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Adding main accounts to an existing chart of accounts in Dynamics 365 Finance allows organizations to expand their account structure to accommodate new business needs, regulatory changes, or operational requirements.

#### Add a main account to an existing chart of accounts in Dynamics 365 Finance (90.10.040.825.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Main accounts
- Menu item: $mi=MainAccountDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Main accounts page, add a new main account to the existing chart of accounts with the correct type and category.

Test cases:

- `90.10.040.825.100.100` Add a main account — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure main account template in Dynamics 365 Finance (90.10.040.825.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Accounts > Main account templates
- Menu item: MainAccountTemplates
- Functional area: Functional areas > Finance > Accounting > Accounting

Define a reusable main account template and its description, and maintain the template settings used when creating main accounts.

Test cases:

- `90.10.040.825.210.100` Create main account template — Prerequisite: open the cached Main account templates page and perform one profile-supported objective: Create main account template. Do not infer continuation beyond captured controls.
- `90.10.040.825.210.200` Name Translations — Prerequisite: open the cached Main account templates page and perform one profile-supported objective: Name Translations. Do not infer continuation beyond captured controls.
- `90.10.040.825.210.300` Delete main account template — Prerequisite: open the cached Main account templates page and perform one profile-supported objective: Delete main account template. Do not infer continuation beyond captured controls.

#### Maintain main accounts in Dynamics 365 Finance (90.10.040.825.310)

- Work item type: System process
- Type: Master data
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Main accounts
- Menu item: MainAccountDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain main account numbers, names, account types and reporting categories, and review whether each account is available for posting.

Test cases:

- `90.10.040.825.310.100` Create main accounts — Prerequisite: open the cached Main accounts surface. Verify one concrete objective: create main accounts using only captured controls and fields.
- `90.10.040.825.310.200` Delete main accounts — Prerequisite: open the cached Main accounts surface. Verify one concrete objective: delete main accounts using only captured controls and fields.
- `90.10.040.825.310.300` Update main accounts — Prerequisite: open the cached Main accounts surface. Verify one concrete objective: update main accounts using only captured controls and fields.

### Add main accounts to an existing chart of accounts in Dynamics 365 Business Central (90.10.040.826)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Disable an account for use in Dynamics 365 Finance (90.10.040.850)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Main accounts
- Menu item: $mi=MainAccountDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Disabling an account in Dynamics 365 Finance prevents further use of the account in transactions, supporting compliance and control over account usage.

#### Suspend a main account to disable it in Dynamics 365 Finance (90.10.040.850.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Main accounts
- Menu item: $mi=MainAccountDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Main accounts page, set the Suspended option on a main account to prevent all postings to it.

Test cases:

- `90.10.040.850.100.100` Suspend a main account — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Disable an account for use in Dynamics 365 Business Central (90.10.040.851)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Update account and dimension combinations in the account structure in Dynamics 365 Finance (90.10.040.875)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Structures > Configure account structures
- Menu item: $mi=DimensionConfigureAccountStructure
- Functional area: Functional areas > Finance > Accounting > Accounting

Updating account and dimension combinations in Dynamics 365 Finance allows organizations to refine which accounts can be used with which dimensions, supporting accurate transaction entry and reporting.

#### Update account and dimension combinations in an account structure in Dynamics 365 Finance (90.10.040.875.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Structures > Configure account structures
- Menu item: $mi=DimensionConfigureAccountStructure
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Configure account structures page, edit a structure's segments and allowed values, then activate to apply the changes.

Test cases:

- `90.10.040.875.100.100` Update allowed account/dimension combinations — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure account structures in Dynamics 365 Finance (90.10.040.875.310)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Structures > Configure account structures
- Menu item: DimensionConfigureAccountStructure
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure main account and financial dimension segments and allowed combinations in an account structure, and review its activation state.

Test cases:

- `90.10.040.875.310.100` Create configure account structures — Prerequisite: open the cached Configure account structures surface. Verify one concrete objective: create configure account structures using only captured controls and fields.
- `90.10.040.875.310.200` Advanced rules for configure account structures — Prerequisite: open the cached Configure account structures surface. Verify one concrete objective: advanced rules for configure account structures using only captured controls and fields.
- `90.10.040.875.310.300` Duplicate for configure account structures — Prerequisite: open the cached Configure account structures surface. Verify one concrete objective: duplicate for configure account structures using only captured controls and fields.
- `90.10.040.875.310.400` Activation status for configure account structures — Prerequisite: open the cached Configure account structures surface. Verify one concrete objective: activation status for configure account structures using only captured controls and fields.
- `90.10.040.875.310.500` Update configure account structures — Prerequisite: open the cached Configure account structures surface. Verify one concrete objective: update configure account structures using only captured controls and fields.

### Update account and dimension combinations in the account structure in Dynamics 365 Business Central (90.10.040.876)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Add or update allowed combinations of financial dimensions in Dynamics 365 Finance (90.10.040.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Structures > Configure account structures
- Menu item: $mi=DimensionConfigureAccountStructure
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance enables organizations to define and update allowed combinations of financial dimensions, ensuring transactions are recorded with valid and meaningful dimension values.

#### Define advanced rules for allowed dimension combinations in Dynamics 365 Finance (90.10.040.900.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Structures > Configure account structures
- Menu item: $mi=DimensionConfigureAccountStructure
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Configure account structures page, use Advanced rules to add conditional allowed combinations of financial dimensions, then activate.

Test cases:

- `90.10.040.900.100.100` Add an advanced rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain advanced rule structures in Dynamics 365 Finance (90.10.040.900.310)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Structures > Advanced rule structures
- Menu item: DimensionConfigureAccountRuleStructure
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain the segments and allowed values of advanced rule structures and review their activation state.

Test cases:

- `90.10.040.900.310.100` Edit for advanced rule structures — Prerequisite: open the cached Advanced rule structures surface. Verify one concrete objective: edit for advanced rule structures using only captured controls and fields.
- `90.10.040.900.310.200` Create advanced rule structures — Prerequisite: open the cached Advanced rule structures surface. Verify one concrete objective: create advanced rule structures using only captured controls and fields.
- `90.10.040.900.310.300` Delete advanced rule structures — Prerequisite: open the cached Advanced rule structures surface. Verify one concrete objective: delete advanced rule structures using only captured controls and fields.
- `90.10.040.900.310.400` Duplicate for advanced rule structures — Prerequisite: open the cached Advanced rule structures surface. Verify one concrete objective: duplicate for advanced rule structures using only captured controls and fields.
- `90.10.040.900.310.500` View activation status for advanced rule structures — Prerequisite: open the cached Advanced rule structures surface. Verify one concrete objective: view activation status for advanced rule structures using only captured controls and fields.

#### Maintain derived financial hierarchy filters in Dynamics 365 Finance (90.10.040.900.810)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Derived financial hierarchies
- Menu item: LedgerDerivedFinHierarchies
- Functional area: Functional areas > Finance > Accounting > Accounting

Review derived financial hierarchies and refresh filter results using the all-hierarchies update action when that broader refresh is intended.

Test cases:

- `90.10.040.900.810.100` Update derived financial hierarchy filter results — Verify one concrete objective: update derived financial hierarchy filter results using only captured controls and fields.

#### Validate dimension data integrity in Dynamics 365 Finance (90.10.040.900.820)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Dimension data validation
- Menu item: DimensionDataIntegrityObjectValidation
- Functional area: Functional areas > Finance > Accounting > Accounting

Validate existing dimension data for the selected context and review the validity result and detailed findings.

Test cases:

- `90.10.040.900.820.100` View detailed dimension validation results — Verify one concrete objective: view detailed dimension validation results using only captured controls and fields.
- `90.10.040.900.820.200` Run dimension data validation — Verify one concrete objective: run dimension data validation using only captured controls and fields.

### Add or update allowed combinations of financial dimensions in Dynamics 365 Business Central (90.10.040.901)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Add or update existing financial dimensions in Dynamics 365 Finance (90.10.040.925)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: $mi=DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

Organizations can add or update financial dimensions in Dynamics 365 Finance to reflect changes in business structure, reporting requirements, or operational needs.

#### Update an existing financial dimension in Dynamics 365 Finance (90.10.040.925.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Dimensions > Financial dimensions
- Menu item: $mi=DimensionDetails
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Financial dimensions page, add values to or edit an existing dimension, then Activate all to apply the change.

Test cases:

- `90.10.040.925.100.100` Add a value to an existing dimension — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.040.925.100.200` Activate the change — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Add or update existing financial dimensions in Dynamics 365 Business Central (90.10.040.926)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Add or update existing financial tags in Dynamics 365 Finance (90.10.040.950)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Financial tags > Financial tags
- Menu item: $mi=FinancialTags
- Functional area: Functional areas > Finance > Accounting > Accounting

Financial tags in Dynamics 365 Finance can be added or updated to support new reporting and analysis requirements, providing additional flexibility in transaction tracking.

#### Update an existing financial tag in Dynamics 365 Finance (90.10.040.950.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Financial tags > Financial tags
- Menu item: $mi=FinancialTags
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Financial tags page, edit an existing financial tag or add a new one (up to 20), then activate.

Test cases:

- `90.10.040.950.100.100` Update a financial tag — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use dimensions and financial tags to analyze financial data in Dynamics 365 Finance (90.10.040.975)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance enables organizations to use dimensions and financial tags for advanced analysis of financial data, supporting decision-making and strategic planning.

### Manage LATAM dimension allocation parameters in Dynamics 365 Finance (90.10.040.990)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Dimension allocations
- Menu item: &mi=LTMParametersTPageThirdPartyLTM
- Functional area: Functional areas > Finance > Accounting > Accounting

This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

#### Configure third-party dimension allocation parameters (90.10.040.990.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Dimension allocations
- Menu item: &mi=LTMParametersTPageThirdPartyLTM
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters

Test cases:

- `90.10.040.990.100.100` Set a third-party dimension allocation parameter — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.
- `90.10.040.990.100.200` Edit a third-party dimension allocation parameter — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

## Develop budgeting strategy (90.10.045.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.1.1 Develope and maintain budget polices and procedures
- Functional area: Business process catalog > Record to report

Developing a budgeting strategy in Dynamics 365 finance and operations apps includes configuring budget models, workflows, and controls to support planning, forecasting, and variance analysis. Dynamics 365 provides tools for budget creation, approval, monitoring, and integration with financial reporting. The system supports multiple budget versions, scenarios, and hierarchical approvals.

### Configure budget control in Dynamics 365 Finance (90.10.045.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Budget control in Dynamics 365 Finance enables organizations to monitor and enforce spending limits across financial dimensions, departments, projects, and funds. It provides real-time validation of transactions against budget thresholds, supports encumbrance accounting, and offers automated alerts and workflow approvals to prevent overspending. Budget control can be tailored to different levels of granularity and integrates with procurement, expense, and general ledger modules.

### Configure budget planning in Dynamics 365 Finance (90.10.045.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Budget planning for fund accounting in Dynamics 365 Finance allows organizations to create, manage, and approve budgets for specific funds or grants. It supports multi-year planning, fund restrictions, and compliance with regulatory requirements. The module enables collaborative budget development, scenario modeling, and integrates with budget control to ensure funds are used appropriately.

#### Add proposed assets to budget plan attributes in Dynamics 365 Finance (90.10.045.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budget plan attributes
- Menu item: $mi=BudgetPlanAttributes
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Add a proposed asset and description for budget planning before an operational fixed asset exists. Confirm naming ownership and retirement criteria so reviewers can distinguish active proposals from abandoned or converted investments.

Test cases:

- `90.10.045.200.100.100` Add a proposed asset — Test type: Add. Open the Proposed assets tab, use the captured Add action, enter each captured field separately, and save.

#### Maintain budgeting parameters in Dynamics 365 Finance (90.10.045.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budgeting parameters
- Menu item: $mi=BudgetParameters
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Maintain the captured budgeting defaults and controls across budget, revenue, transfer, regulatory, encumbrance, prior-year correction, workspace, and number-sequence settings. Agree each supplied value with budget owners and finance control stakeholders before saving.

Test cases:

- `90.10.045.200.200.100` Update budgeting parameters — Test type: Update. Open each captured FastTab, change only the supplied captured fields one control at a time, and Save.

#### Create and configure a justification document template in Dynamics 365 Finance (90.10.045.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Justification document templates
- Menu item: $mi=BudgetPlanJustificationTemplate
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Create a justification document template with a distinct display name and description so budget owners and approvers can identify the governed narrative format for a planning cycle.

Test cases:

- `90.10.045.200.300.100` Create a justification document template — Test type: Create. Use the captured New action, enter each captured field separately, and Save.

#### Create and configure budget planning process in Dynamics 365 Finance (90.10.045.200.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budget planning process
- Menu item: BudgetPlanningProcess
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget planning process setup surface to configure setup data for Configure budget planning for fund accounting in Dynamics 365 Finance.

Test cases:

- `90.10.045.200.310.100` View budget planning process — Validate view budget planning process using the profiled setup surface.
- `90.10.045.200.310.200` Record info — Validate record info using the profiled setup surface.
- `90.10.045.200.310.300` Copy — Validate copy using the profiled setup surface.
- `90.10.045.200.310.400` View budget process status — Validate view budget process status using the profiled setup surface.
- `90.10.045.200.310.500` Translations — Validate translations using the profiled setup surface.

#### Create and configure budget planning process in Dynamics 365 Finance (90.10.045.200.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budget planning process
- Menu item: BudgetPlanningProcess
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget planning process surface to create and configure budget planning process in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.045.200.710.100` View budget planning process — Prerequisite: open the cached Budget planning process page and perform one profile-supported objective: View budget planning process. Do not infer continuation beyond captured controls.
- `90.10.045.200.710.200` Copy — Prerequisite: open the cached Budget planning process page and perform one profile-supported objective: Copy. Do not infer continuation beyond captured controls.
- `90.10.045.200.710.300` View budget process status — Prerequisite: open the cached Budget planning process page and perform one profile-supported objective: View budget process status. Do not infer continuation beyond captured controls.
- `90.10.045.200.710.400` Translations — Prerequisite: open the cached Budget planning process page and perform one profile-supported objective: Translations. Do not infer continuation beyond captured controls.
- `90.10.045.200.710.500` Open in Microsoft Office — Prerequisite: open the cached Budget planning process page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

### Prevent budget overages for a fund in Dynamics 365 Finance (90.10.045.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Dynamics 365 Finance provides automated controls to prevent budget overages for funds, including real-time validation of transactions, encumbrance accounting, and workflow approvals. The system can block or warn users when transactions exceed available budget, ensuring compliance with fund restrictions and financial policies

### Define basic budgeting policies in Dynamics 365 Finance (90.10.045.350)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Define basic budgeting policies in Dynamics 365 Finance groups setup activities for this policy area.

#### Maintain BudgetParameters (90.10.045.350.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: BudgetParameters
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Read actual basic-budgeting parameters, not budget planning configuration or the misbound revaluation owner.

Other parameter sections remain distinct. This source does not rebind the misowned 90.10.050.940.710 cases or prove a parameter Update input/reference/persistence contract. No mutation in this Read.

Test cases:

- `90.10.045.350.100.100` Inspect the Budget tab of Budgeting parameters — Other parameter sections remain distinct. This source does not rebind the misowned 90.10.050.940.710 cases or prove a parameter Update input/reference/persistence contract. No mutation in this Read.  { "sessionId": "33691584-270a-4280-956d-0ba30ed9d8b6", "tool": "CXGFOMCP-form_open_menu_item", "rejectedMenu": "SetupBudgetPlanningBudgetParameters", "rejectedResult": "No menu item found matching 'SetupBudgetPlanningBudgetParameters' by name or label.", "lookup": { "term": "Budget parameters", "acceptedMenu": "BudgetParameters", "label": "Budgeting parameters" }, "tabs": [ "BudgetTabPage", "Budget" ], "fields": [ "Budget_CashFlowForecastPeriodAllocationKey", "BudgetParameters_LedgerJournalName", "Budget_IsAllowTransferRuleEnabled", "BudgetGroup_DisplayLegacyBudgetAnalysis", "BudgetGroup_DeriveAccountStructureFromCombination" ], "lookupInputs": [ "Budget_CashFlowForecastPeriodAllocationKey", "BudgetParameters_LedgerJournalName" ], "closedSections": [ "CheckBalanceCreditAccount", "CreateCompletedBudgetTrans", "FrenchRegulatory", "EncumbranceControl", "GBRCorrectionGroup", "WorkspaceDefaultsTabPage", "NumberSequenceTabPage" ], "recordMutationPerformed": false, "extraction": "Exact selected native properties; only the initial Budget tab controls were expanded." }  Required inputs: [ "@company", "@expectedValues" ]

#### Create and configure budget code in Dynamics 365 Finance (90.10.045.350.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget codes
- Menu item: BudgetTransactionCode
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget codes setup surface to configure setup data for Define basic budgeting policies in Dynamics 365 Finance.

Test cases:

- `90.10.045.350.310.100` View budget code — Validate view budget code using the profiled setup surface.

#### Create and configure budget model in Dynamics 365 Finance (90.10.045.350.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget models
- Menu item: BudgetModel
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget models setup surface to configure setup data for Define basic budgeting policies in Dynamics 365 Finance.

Test cases:

- `90.10.045.350.320.100` Create budget model — Validate create budget model using the profiled setup surface.
- `90.10.045.350.320.200` View budget model — Validate view budget model using the profiled setup surface.
- `90.10.045.350.320.300` Delete budget model — Validate delete budget model using the profiled setup surface.

#### Create and configure budget cycle time span in Dynamics 365 Finance (90.10.045.350.330)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budget cycles
- Menu item: SetupBudgetPlanningBudgetCycleTimeSpan
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Use the captured Budget cycle time spans setup surface to configure setup data for Define basic budgeting policies in Dynamics 365 Finance.

Test cases:

- `90.10.045.350.330.100` Create budget cycle time span — Validate create budget cycle time span using the profiled setup surface.
- `90.10.045.350.330.200` View budget cycle time span — Validate view budget cycle time span using the profiled setup surface.
- `90.10.045.350.330.300` Record info — Validate record info using the profiled setup surface.
- `90.10.045.350.330.400` Read mode — Validate read mode using the profiled setup surface.
- `90.10.045.350.330.500` Revert — Validate revert using the profiled setup surface.

## Develop currency policies (90.10.050.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.7.5.3 Manage foreign exchange risk
- Functional area: Business process catalog > Record to report

Configure currency codes, exchange rate types and rates, exchange rate providers, dual-currency reporting, and foreign-currency revaluation parameters to support multi-currency operations. Process type: Setup.

### Define accounting and reporting currencies in Dynamics 365 Finance (90.10.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Currencies
- Menu item: $mi=Currency
- Functional area: Functional areas > Finance > Accounting > Accounting

The accounting currency is the currency in which a legal entity records all of its financial transactions and maintain its general ledger, while reporting currency is the currency used to generate financial statements and reports, especially in consolidated or group-level reporting. Dynamics 365 Finance and Operations allows you to configure both currencies to meet the operational and reporting needs of multi-currency, multinational companies, ensuring accurate financial tracking, reporting and consolidation across different regions.

#### Define a currency in Dynamics 365 Finance (90.10.050.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Currencies
- Menu item: $mi=Currency
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application

On the Currencies page, create a currency master record with its code, name, and symbol so it can be used as an accounting or reporting currency.

Test cases:

- `90.10.050.100.010.100` Create a currency — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.100.010.200` View a currency — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.100.010.300` Delete a currency — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.100.010.400` Create a currency — Test type: Create. Use New to select a project-approved Currency code, optionally enter Name and Symbol, optionally set Reference currency for triangulation, and use Save.
- `90.10.050.100.010.500` Initiate deletion of a currency — Test type: Delete boundary. Select the project-supplied currency and click the captured Delete control.

#### Configure denomination currencies in Dynamics 365 Finance (90.10.050.100.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Currencies > Denomination currencies
- Menu item: &mi=Display:DenominationCurrencies
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure and maintain General Ledger > Currencies > Denomination currencies for the parent scenario.

Test cases:

- `90.10.050.100.020.100` Create denomination currency — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.100.020.200` View denomination currency — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.100.020.300` Update denomination currency — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.100.020.400` Delete denomination currency — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the tax application for accounting and reporting currencies (90.10.050.100.100)

- Work item type: System process
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Ledger setup > Currencies > Currencies > LATAM > Tax application
- Menu item: &mi=CurrencyLTMMenuButtonLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application</a> </div>

You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

Test cases:

- `90.10.050.100.100.100` Create a tax application record for a currency — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `90.10.050.100.100.200` Edit a tax application record for a currency — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `90.10.050.100.100.300` Delete a tax application record for a currency — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

### Define accounting and reporting currencies in Dynamics 365 Business Central (90.10.050.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Define accounting and reporting currencies

### Define average exchange rates in Dynamics 365 Finance (90.10.050.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate types
- Menu item: $mi=ExchangeRateType
- Functional area: Functional areas > Finance > Accounting > Accounting

The average rates refer to a method of calculating exchange rates that are used for currency conversion over a specific period of time, such as a month or quarter. These rates are especially useful for financial reporting purpose, where transactions need to be converted from one currency to another for consolidation and reporting, but the exchange rate used needs to be consistent over a defined period rather than fluctuating for each individual transaction.

#### Define an average exchange rate type and rates in Dynamics 365 Finance (90.10.050.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate types
- Menu item: $mi=ExchangeRateType
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Exchange rate types page, create an average rate type, then use the Exchange rates button to enter the currency-pair rates.

Test cases:

- `90.10.050.200.100.100` Define an average exchange rate type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.200.100.200` Enter rates for the average rate type — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.200.100.300` View an average exchange rate — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain exchange rate types in Dynamics 365 Finance (90.10.050.200.310)

- Work item type: System process
- Type: Master data
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate types
- Menu item: ExchangeRateType
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain exchange rate type identifiers, names and applicable calendars for accounting, budgeting and other currency conversion purposes.

Test cases:

- `90.10.050.200.310.100` Create exchange rate types — Prerequisite: open the cached Exchange rate types surface. Verify one concrete objective: create exchange rate types using only captured controls and fields.
- `90.10.050.200.310.200` Delete exchange rate types — Prerequisite: open the cached Exchange rate types surface. Verify one concrete objective: delete exchange rate types using only captured controls and fields.
- `90.10.050.200.310.300` Exchange rates for exchange rate types — Prerequisite: open the cached Exchange rate types surface. Verify one concrete objective: exchange rates for exchange rate types using only captured controls and fields.

### Define average rates in Dynamics 365 Business Central (90.10.050.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Define average rates

### Define budget exchange rates in Dynamics 365 Finance (90.10.050.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate types
- Menu item: $mi=ExchangeRateType
- Functional area: Functional areas > Finance > Accounting > Accounting

The budget rates are used to convert budgeted amounts in foreign currencies into the accounting currency or reporting currency at a fixed exchange rate for the budgeting period. This ensures consistency and stability in financial planning and forecasting. By defining budget rates at the beginning of the budgeting cycle, business can more accurately plan their finances and compare budgeted figures with actual results without the variability introduced by fluctuating exchange rates.

#### Define a budget exchange rate type and rates in Dynamics 365 Finance (90.10.050.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate types
- Menu item: $mi=ExchangeRateType
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Exchange rate types page, create a budget rate type, then use the Exchange rates button to enter the fixed currency-pair rates.

Test cases:

- `90.10.050.300.100.100` Define a budget exchange rate type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.300.100.200` Enter rates for the budget rate type — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.300.100.300` View a budget exchange rate — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define budget rates in Dynamics 365 Business Central (90.10.050.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Define budget rates

### Define daily exchange rates in Dynamics 365 Finance (90.10.050.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate types
- Menu item: $mi=ExchangeRateType
- Functional area: Functional areas > Finance > Accounting > Accounting

Daily rates are used to convert foreign currency transactions into the accounting currency for specific dates. These rates ensure that transactions are recorded accurately based on the exchange rate applicable to the specific day of the transaction, providing a precise reflection of the value of foreign currency transactions. by using daily rates, companies can maintain accurate financial records, manage currency risk, and ensure that their financial reporting is consistent with real-time market conditions.

#### Define a daily exchange rate type and dated rates in Dynamics 365 Finance (90.10.050.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate types
- Menu item: $mi=ExchangeRateType
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Exchange rate types page, create a daily (Default) rate type, then use the Exchange rates button to enter date-specific currency-pair rates.

Test cases:

- `90.10.050.400.100.100` Define a daily exchange rate type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.400.100.200` Enter dated rates for the daily rate type — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.400.100.300` View a daily exchange rate — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain currency exchange rates in Dynamics 365 Finance (90.10.050.400.310)

- Work item type: System process
- Type: Master data
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Currencies > Currency exchange rates
- Menu item: ExchangeRate
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain currency pairs, conversion factors and dated exchange rates for the intended exchange rate type.

Test cases:

- `90.10.050.400.310.100` Create currency exchange rates — Prerequisite: open the cached Currency exchange rates surface. Verify one concrete objective: create currency exchange rates using only captured controls and fields.
- `90.10.050.400.310.200` Delete currency exchange rates — Prerequisite: open the cached Currency exchange rates surface. Verify one concrete objective: delete currency exchange rates using only captured controls and fields.
- `90.10.050.400.310.300` Add for currency exchange rates — Prerequisite: open the cached Currency exchange rates surface. Verify one concrete objective: add for currency exchange rates using only captured controls and fields.
- `90.10.050.400.310.400` Remove for currency exchange rates — Prerequisite: open the cached Currency exchange rates surface. Verify one concrete objective: remove for currency exchange rates using only captured controls and fields.

### Define daily rates in Dynamics 365 Business Central (90.10.050.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Define daily rates

### Enable dual currency in Dynamics 365 Finance (90.10.050.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters
- Menu item: $mi=LedgerParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Enabling dual currency allows you to manage and report financial data in both the functional currency (used for daily transaction) and a secondary reporting currency (used for consolidation and external reporting). By setting up exchange rates, configuring the legal entity for dual currencies, and using currency translation features, you can ensure accurate financial reporting and compliance with multi-currency requirements. This is especially important for companies with international operations or those that need to report to stakeholders in different currencies.

#### Configure dual-currency ledger parameters in Dynamics 365 Finance (90.10.050.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters
- Menu item: $mi=LedgerParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General ledger parameters page (Ledger > General), set the reporting-currency-related parameters (for example the maximum penny-rounding in the reporting currency) that support dual-currency reporting. The reporting currency itself is assigned on the Ledger form.

Test cases:

- `90.10.050.500.100.100` Set the reporting-currency ledger parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.500.100.200` View the dual-currency ledger parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Enable dual currency in Dynamics 365 Business Central (90.10.050.501)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Enable dual currency

### Update your accounting or reporting currency in Dynamics 365 Finance (90.10.050.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters
- Menu item: $mi=LedgerParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

The accounting currency and the reporting currency can be updated for a legal entity. However, changing the accounting o reporting currency I an existing system is a significant task requires careful planning and understanding of the implication, especially because the currency is central to financial transactions, reports and consolidation. It involves not only updating the legal entity settings but also ensuring exchange rates, open transaction, and financial reports are adjusted to reflect new currency.

#### Review ledger parameters when updating the accounting or reporting currency in Dynamics 365 Finance (90.10.050.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters
- Menu item: $mi=LedgerParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General ledger parameters page (Ledger > General), review the currency-related ledger parameters as part of an accounting/reporting currency change. The currency values themselves are updated on the Ledger form.

Test cases:

- `90.10.050.600.100.100` Review currency-related ledger parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.600.100.200` View the currency-related ledger parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Update your accounting or reporting currency in Dynamics 365 Business Central (90.10.050.601)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Update your accounting or reporting currency

### Use a custom exchange rate provider in Dynamics 365 Finance (90.10.050.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Configure exchange rate providers
- Menu item: $mi=ExchangeRateProvider
- Functional area: Functional areas > Finance > Accounting > Accounting

You can configure the system to use a custom exchange rate provider to automatically pull exchange rates from an external source. By default, Dynamics 365 finance and operations apps provides integration with Microsoft exchange rate provider. However, in some cases, business may need to use their own exchange rate provider or a third-party service, especially if they have specific requirements for currency rates or if their business operations involve non-standard currency sources.

#### Configure a custom exchange rate provider in Dynamics 365 Finance (90.10.050.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Configure exchange rate providers
- Menu item: $mi=ExchangeRateProvider
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Configure exchange rate providers page, register a custom exchange rate provider for importing rates.

Test cases:

- `90.10.050.700.100.100` Configure a custom exchange rate provider — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.700.100.200` View the exchange rate provider — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure exchange rate providers in Dynamics 365 Finance (90.10.050.700.310)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Configure exchange rate providers
- Menu item: ExchangeRateProviderConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain the selected exchange rate provider and its provider-specific settings before importing currency exchange rates.

Test cases:

- `90.10.050.700.310.100` Create configure exchange rate providers — Prerequisite: open the cached Configure exchange rate providers surface. Verify one concrete objective: create configure exchange rate providers using only captured controls and fields.
- `90.10.050.700.310.200` Delete configure exchange rate providers — Prerequisite: open the cached Configure exchange rate providers surface. Verify one concrete objective: delete configure exchange rate providers using only captured controls and fields.

### Use a custom exchange rate provider in Dynamics 365 Business Central (90.10.050.701)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Use a custom exchange rate provider

### Use the OANDA as your exchange rate provider in Dynamics 365 Finance (90.10.050.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Configure exchange rate providers
- Menu item: $mi=ExchangeRateProvider
- Functional area: Functional areas > Finance > Accounting > Accounting

To use OANDA as your exchange rate provider in Dynamics 365 Finance and operations, you can integrate OANDA's API to automatically fetch and update exchange rates in the system. OANDA provides historical and real-time exchange rate data, which can be used for currency conversion in financial transactions. This can be done by creating a custom integration using OANDA's API, fetching the exchange rates, and updating the system's exchange rate table with fetched data.

#### Configure OANDA as the exchange rate provider in Dynamics 365 Finance (90.10.050.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Configure exchange rate providers
- Menu item: $mi=ExchangeRateProvider
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Configure exchange rate providers page, register the OANDA provider so rates can be imported from OANDA.

Test cases:

- `90.10.050.800.100.100` Configure the OANDA exchange rate provider — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.800.100.200` View the OANDA provider — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define parameters for revaluing bank balances in Dynamics 365 Finance (90.10.050.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currency revaluation > Foreign currency revaluation parameters
- Menu item: $mi=LedgerExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance enables organizations to set parameters for revaluing open customer transactions in foreign currencies, supporting accurate receivables management and reporting.

#### Configure parameters for revaluing bank balances in Dynamics 365 Finance (90.10.050.900.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currency revaluation > Foreign currency revaluation parameters
- Menu item: $mi=LedgerExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

On the general ledger foreign currency revaluation parameters page, set the realized and unrealized gain/loss accounts used for bank-balance revaluation.

Test cases:

- `90.10.050.900.100.100` Configure bank-balance revaluation parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.900.100.200` View the revaluation parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define parameters for revaluing open customer transactions in Dynamics 365 Finance (90.10.050.910)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Setup > Foreign currency revaluation parameters
- Menu item: $mi=CustVendExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance allows organizations to define parameters for revaluing general ledger transactions in foreign currencies, supporting accurate financial reporting and compliance.

#### Configure parameters for revaluing open customer transactions in Dynamics 365 Finance (90.10.050.910.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Setup > Foreign currency revaluation parameters
- Menu item: $mi=CustVendExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

On the accounts receivable foreign currency revaluation parameters page, set the gain/loss accounts used for customer transaction revaluation.

Test cases:

- `90.10.050.910.100.100` Configure customer revaluation parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.910.100.200` View the customer revaluation parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define parameters for revaluing general ledger transactions in Dynamics 365 Finance (90.10.050.920)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currency revaluation > Foreign currency revaluation parameters
- Menu item: $mi=LedgerExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance enables organizations to set parameters for revaluing open vendor transactions in foreign currencies, supporting accurate payables management and reporting.

#### Configure parameters for revaluing general ledger transactions in Dynamics 365 Finance (90.10.050.920.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currency revaluation > Foreign currency revaluation parameters
- Menu item: $mi=LedgerExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

On the general ledger foreign currency revaluation parameters page, set the gain/loss accounts used for general ledger revaluation.

Test cases:

- `90.10.050.920.100.100` Configure general ledger revaluation parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.920.100.200` View the general ledger revaluation parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define parameters for revaluing open vendor transactions in Dynamics 365 Finance (90.10.050.930)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Foreign currency revaluation parameters
- Menu item: $mi=CustVendExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance allows organizations to define parameters for revaluing budget amounts in foreign currencies, supporting accurate budget management and reporting.

#### Configure parameters for revaluing open vendor transactions in Dynamics 365 Finance (90.10.050.930.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Foreign currency revaluation parameters
- Menu item: $mi=CustVendExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

On the accounts payable foreign currency revaluation parameters page, set the gain/loss accounts used for vendor transaction revaluation.

Test cases:

- `90.10.050.930.100.100` Configure vendor revaluation parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.930.100.200` View the vendor revaluation parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define parameters for revaluing budget amounts in Dynamics 365 Finance (90.10.050.940)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget foreign currency revaluation parameters
- Menu item: $mi=BudgetExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Dynamics 365 Finance allows organizations to define parameters for revaluing budget amounts in foreign currencies, supporting accurate budget management and reporting.

#### Configure parameters for revaluing budget amounts in Dynamics 365 Finance (90.10.050.940.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget foreign currency revaluation parameters
- Menu item: $mi=BudgetExchAdjustmentParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

On the budget foreign currency revaluation parameters page, set the gain/loss accounts used for budget-amount revaluation.

Test cases:

- `90.10.050.940.100.100` Configure budget revaluation parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.050.940.100.200` View the budget revaluation parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain budgeting parameter set in Dynamics 365 Finance (90.10.050.940.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget planning > Budgeting parameters
- Menu item: SetupBudgetPlanningBudgetParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the cached Budgeting parameters form profile to maintain budgeting parameter set in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.050.940.710.100` Update budgeting parameter set — Prerequisite: open the cached Budgeting parameters page and perform one profile-supported objective: Update budgeting parameter set. Do not infer continuation beyond captured controls.
- `90.10.050.940.710.200` View budgeting parameter set — Prerequisite: open the cached Budgeting parameters page and perform one profile-supported objective: View budgeting parameter set. Do not infer continuation beyond captured controls.

## Define banking policies (90.10.060.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.7.1 Manage treasury policies and procedures
- Functional area: Business process catalog > Record to report

Configure intercompany posting profiles, centralized payments, bank credit limits, and bank reconciliation matching rules that govern cash and bank management. Process type: Setup.

### Define shared service policies by establishing intercompany posting profiles  in Dynamics 365 Finance (90.10.060.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Intercompany accounting
- Menu item: $mi=LedgerInterCompany
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Establishing intercompany posting profiles in Dynamics 365 Finance enables organizations to automate and control the accounting entries generated by intercompany transactions. These profiles define how shared service transactions—such as centralized procurement, payments, or allocations—are posted across legal entities, ensuring accurate financial reporting and compliance with internal policies.

#### Set up an intercompany accounting pair in Dynamics 365 Finance (90.10.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Posting setup > Intercompany accounting
- Menu item: $mi=LedgerInterCompany
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Intercompany accounting page, create an originating/destination company pair and set the debit and credit accounts for each side.

Test cases:

- `90.10.060.100.100.100` Set up an intercompany accounting pair — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.100.100.200` Create the reciprocal relationship — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.100.100.300` View an intercompany accounting pair — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define shared services policies using centralized payments hierarchy in Dynamics 365 Finance (90.10.060.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payment setup > Centralized payments
- Menu item: $mi=CustVendParametersLiquidityGroup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Centralized payments hierarchy in Dynamics 365 Finance allows organizations to manage payments for multiple legal entities from a single, centralized service. This supports shared service models, improves cash management, and streamlines payment processing, while maintaining compliance and auditability across entities.

#### Configure a centralized payments hierarchy in Dynamics 365 Finance (90.10.060.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payment setup > Centralized payments
- Menu item: $mi=CustVendParametersLiquidityGroup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the centralized payments (liquidity group) page, create a liquidity group and assign the legal entities that participate in centralized payments.

Test cases:

- `90.10.060.200.100.100` Configure a centralized payments hierarchy — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.200.100.200` View the centralized payments hierarchy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Determine banking credit limits in Dynamics 365 Finance (90.10.060.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank credit limits
- Menu item: $mi=BankLiquidityCreditLimit
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Banking credit limits in Dynamics 365 Finance allow organizations to define and monitor credit limits for bank accounts, legal entities, or business units. This supports risk management, compliance, and cash flow planning by preventing transactions that exceed approved credit thresholds.

#### Define a bank credit limit in Dynamics 365 Finance (90.10.060.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank credit limits
- Menu item: $mi=BankLiquidityCreditLimit
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Bank credit limits page, define a credit limit for a bank account so transactions that exceed it are controlled.

Test cases:

- `90.10.060.300.100.100` Define a bank credit limit — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.300.100.200` View a bank credit limit — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain bank facility agreement in Dynamics 365 Finance (90.10.060.300.410)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Letters of credit > Bank facility agreements
- Menu item: BankDocumentFacilityAgreement2
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Bank facility agreements form profile to maintain bank facility agreement in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.060.300.410.100` Update bank facility agreement — Prerequisite: open the cached Bank facility agreements page and perform one profile-supported objective: Update bank facility agreement. Do not infer continuation beyond captured controls.
- `90.10.060.300.410.200` View bank facility agreement — Prerequisite: open the cached Bank facility agreements page and perform one profile-supported objective: View bank facility agreement. Do not infer continuation beyond captured controls.
- `90.10.060.300.410.300` Extend — Prerequisite: open the cached Bank facility agreements page and perform one profile-supported objective: Extend. Do not infer continuation beyond captured controls.
- `90.10.060.300.410.400` Open in Microsoft Office — Prerequisite: open the cached Bank facility agreements page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.
- `90.10.060.300.410.500` Voucher — Prerequisite: open the cached Bank facility agreements page and perform one profile-supported objective: Voucher. Do not infer continuation beyond captured controls.

### Determine banking credit limits in Dynamics 365 Business Central (90.10.060.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Determine banking credit limits

### Establish matching rules for bank reconciliation in Dynamics 365 Finance (90.10.060.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rules
- Menu item: $mi=BankReconciliationMatchRule
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Matching rules for bank reconciliation in Dynamics 365 Finance enable organizations to automate the process of reconciling bank statements with accounting records. These rules define how transactions are matched, flagged for review, or cleared, improving efficiency and accuracy in cash management.

#### Create a bank reconciliation matching rule in Dynamics 365 Finance (90.10.060.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rules
- Menu item: $mi=BankReconciliationMatchRule
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Reconciliation matching rules page, create a matching rule with its name and action, and activate, deactivate, or duplicate it.

Test cases:

- `90.10.060.400.100.100` Create a matching rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.400.100.200` View a matching rule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.400.100.300` Deactivate a matching rule — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.400.100.400` Duplicate a matching rule — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.400.100.500` Delete a matching rule — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Define bank statement selection criteria on a reconciliation matching rule in Dynamics 365 Finance (90.10.060.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rules
- Menu item: $mi=BankReconciliationMatchRule
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Step 1 tab of a matching rule, add the bank-statement selection criteria (field, operator, value) that identify statement lines.

Test cases:

- `90.10.060.400.200.100` Add a bank statement selection criterion — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.400.200.200` Remove a bank statement selection criterion — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a reconciliation matching rule set in Dynamics 365 Finance (90.10.060.400.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rule sets
- Menu item: &mi=Display:BankReconciliationMatchRuleSet
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Create a rule-set header using the captured New, fields, and Save controls. During discovery, ask how Name, Matching rule set, and Matching rule should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Name, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.060.400.300.100` Create a reconciliation matching rule set — Create a matching rule set using captured header fields.

#### Create and configure a reconciliation matching rule in Dynamics 365 Finance (90.10.060.400.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rules
- Menu item: BankReconciliationMatchRule
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Reconciliation matching rules profile to create and configure a reconciliation matching rule in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `90.10.060.400.810.100` Create reconciliation matching rule — Perform the profile-supported operation: Create reconciliation matching rule. Do not infer continuation beyond captured controls.
- `90.10.060.400.810.200` Update reconciliation matching rule — Perform the profile-supported operation: Update reconciliation matching rule. Do not infer continuation beyond captured controls.
- `90.10.060.400.810.300` View reconciliation matching rule — Perform the profile-supported operation: View reconciliation matching rule. Do not infer continuation beyond captured controls.
- `90.10.060.400.810.400` Deactivate — Perform the profile-supported operation: Deactivate. Do not infer continuation beyond captured controls.
- `90.10.060.400.810.500` Copy reconciliation matching rule — Perform the profile-supported operation: Copy reconciliation matching rule. Do not infer continuation beyond captured controls.

#### Define bank statement selection criteria on a reconciliation matching rule (90.10.060.400.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rules
- Menu item: BankReconciliationMatchRule
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Reconciliation matching rules profile to define bank statement selection criteria on a reconciliation matching rule. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `90.10.060.400.820.100` Add step 1: find statements to generate customer payment journals for reconciliation matching rule — Perform the profile-supported operation: Add step 1: find statements to generate customer payment journals for reconciliation matching rule. Do not infer continuation beyond captured controls.
- `90.10.060.400.820.200` View step 1: find statements to generate customer payment journals for reconciliation matching rule — Perform the profile-supported operation: View step 1: find statements to generate customer payment journals for reconciliation matching rule. Do not infer continuation beyond captured controls.

#### Define open invoice matching criteria on a reconciliation matching rule (90.10.060.400.830)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rules
- Menu item: BankReconciliationMatchRule
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Reconciliation matching rules profile to define open invoice matching criteria on a reconciliation matching rule. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `90.10.060.400.830.100` Add step 2: match open invoices for reconciliation matching rule — Perform the profile-supported operation: Add step 2: match open invoices for reconciliation matching rule. Do not infer continuation beyond captured controls.
- `90.10.060.400.830.200` View step 2: match open invoices for reconciliation matching rule — Perform the profile-supported operation: View step 2: match open invoices for reconciliation matching rule. Do not infer continuation beyond captured controls.

#### Configure customer payment journal posting parameters on a reconciliation matching rule (90.10.060.400.840)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Reconciliation matching rules
- Menu item: BankReconciliationMatchRule
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Reconciliation matching rules profile to configure customer payment journal posting parameters on a reconciliation matching rule. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `90.10.060.400.840.100` Update step 3: customer payment journal parameters settings for reconciliation matching rule — Perform the profile-supported operation: Update step 3: customer payment journal parameters settings for reconciliation matching rule. Do not infer continuation beyond captured controls.
- `90.10.060.400.840.200` View step 3: customer payment journal parameters settings for reconciliation matching rule — Perform the profile-supported operation: View step 3: customer payment journal parameters settings for reconciliation matching rule. Do not infer continuation beyond captured controls.

#### Create and configure a transaction code mapping in Dynamics 365 Finance (90.10.060.400.850)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Transaction code mapping
- Menu item: BankStatementTransactionTypeMapping
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Transaction code mapping profile to create and configure a transaction code mapping in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `90.10.060.400.850.100` View transaction code mapping — Perform the profile-supported operation: View transaction code mapping. Do not infer continuation beyond captured controls.

### Establish matching rules for bank reconciliation in Dynamics 365 Business Central (90.10.060.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Establish matching rules for bank reconciliation

### Manage LATAM bank Parameters in Dynamics 365 Finance (90.10.060.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Bank Parameters - LATAM
- Menu item: $mi=LTMBankParametersLA
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use these parameters to incorporate the general parameter setup into the local parameters before you start the corresponding configurations.

#### Configure LATAM bank parameters in Dynamics 365 Finance (90.10.060.500.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Bank Parameters - LATAM
- Menu item: $mi=LTMBankParametersLA
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters

On the Bank Parameters - LATAM page, establish the LATAM bank parameters that carry the general setup into the local configuration.

Test cases:

- `90.10.060.500.010.100` Establish LATAM bank parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.500.010.200` Edit LATAM bank parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure LATAM bank parameters (90.10.060.500.100)

- Work item type: System process
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Bank Parameters - LATAM
- Menu item: $mi=LTMBankParametersLA
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters</a> </div>

Test cases:

- `90.10.060.500.100.100` Establish LATAM bank parameters — Use these parameters to incorporate the general parameter setup into the local parameters before you start the corresponding configurations.
- `90.10.060.500.100.200` Edit LATAM bank parameters — Use these parameters to incorporate the general parameter setup into the local parameters before you start the corresponding configurations.

### Configure cash flow forecasting in Dynamics 365 Finance (90.10.060.550)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Configure the cash flow forecast engine: dependent accounts with their percentage and payment-term allocations, and run the forecast calculation from the Reporting tab.

#### Configure cash flow forecast dependent accounts and run the forecast in Dynamics 365 Finance (90.10.060.550.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Cash flow forecast setup page, on the General ledger tab, add dependent accounts with their percent and terms of payment allocations, then re-run the forecast calculation from the Reporting tab.

Test cases:

- `90.10.060.550.100.100` Add a dependent account allocation — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.550.100.200` View the cash flow forecast configuration — Test type: View. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.550.100.300` Refresh the cash flow forecast calculation — Test type: Refresh. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure cash flow forecast setup in Dynamics 365 Finance (90.10.060.550.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Cash flow forecasting > Cash flow forecast setup
- Menu item: LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the captured Cash flow forecast setup setup surface to configure setup data for Configure cash flow forecasting in Dynamics 365 Finance.

Test cases:

- `90.10.060.550.310.100` View cash flow forecast setup — Validate view cash flow forecast setup using the profiled setup surface.
- `90.10.060.550.310.200` Add — Validate add using the profiled setup surface.
- `90.10.060.550.310.300` Delete cash flow forecast setup — Validate delete cash flow forecast setup using the profiled setup surface.

#### Create and configure cash flow forecast setup in Dynamics 365 Finance (90.10.060.550.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup (also reachable from Cash and bank management setup)
- Menu item: LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the captured Cash flow forecast setup surface to create and configure cash flow forecast setup in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.060.550.710.100` Update cash flow forecast setup — Prerequisite: open the cached Cash flow forecast setup page and perform one profile-supported objective: Update cash flow forecast setup. Do not infer continuation beyond captured controls.
- `90.10.060.550.710.200` Add — Prerequisite: open the cached Cash flow forecast setup page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `90.10.060.550.710.300` Delete cash flow forecast setup — Prerequisite: open the cached Cash flow forecast setup page and perform one profile-supported objective: Delete cash flow forecast setup. Do not infer continuation beyond captured controls.

### Define bank posting profiles in Dynamics 365 Finance (90.10.060.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Define how bank transactions post to the general ledger (bank transaction types and groups) so deposits, withdrawals, fees, and transfers post to the correct accounts.

#### Configure bank transaction types and posting in Dynamics 365 Finance (90.10.060.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank transaction types
- Menu item: $mi=BankTransType (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Bank transaction types page, define the transaction types and the main accounts they post to, then group them for reporting and reconciliation.

Test cases:

- `90.10.060.600.100.100` Configure a bank transaction type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.600.100.200` View bank transaction types — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.060.600.100.300` Create a bank transaction type — Execute only the exact captured steps and stop at the stated evidence boundary.

#### Create and configure a bank documents posting profile in Dynamics 365 Finance (90.10.060.600.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank documents posting profiles
- Menu item: &mi=Display:BankDocumentPosting
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Create a posting-profile row using captured grid labels, pinned Skill variables, New, and Save. During discovery, ask how Account code should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Account code, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.060.600.200.100` Create a bank documents posting profile — Create a bank documents posting profile using the captured posting columns.

#### Create and configure cash posting profile in Dynamics 365 Finance (90.10.060.600.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Cash posting profiles
- Menu item: RCashPosting
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the captured Cash posting profiles setup surface to configure setup data for Define bank posting profiles in Dynamics 365 Finance.

Test cases:

- `90.10.060.600.310.100` Create cash posting profile — Validate create cash posting profile using the profiled setup surface.
- `90.10.060.600.310.200` View cash posting profile — Validate view cash posting profile using the profiled setup surface.
- `90.10.060.600.310.300` Add — Validate add using the profiled setup surface.
- `90.10.060.600.310.400` Remove — Validate remove using the profiled setup surface.
- `90.10.060.600.310.500` Delete cash posting profile — Validate delete cash posting profile using the profiled setup surface.

#### Create and configure bank transaction type in Dynamics 365 Finance (90.10.060.600.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank transaction types
- Menu item: BankTransType
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the captured Bank transaction types surface to create and configure bank transaction type in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.060.600.610.100` View bank transaction type — Prerequisite: open the cached Bank transaction types page and perform one profile-supported objective: View bank transaction type. Do not infer continuation beyond captured controls.

## Define costing policies (90.10.075.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.2 Perform cost accounting and control
- Functional area: Business process catalog > Record to report

Defining costing policies in Dynamics 365 finance and operations apps involves setting up cost accounting rules, cost centers, allocation methods, and controls for tracking and analyzing costs. The system supports direct and indirect cost allocation, variance analysis, and integration with project accounting.

### Define cost accounting policies in Dynamics 365 Finance (90.10.075.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Defining cost accounting policies in Dynamics 365 Finance involves establishing the principles and rules for how costs are tracked, classified, and allocated within the organization. This includes setting up cost types, cost centers, and cost objects, as well as determining how direct and indirect costs are handled. These policies ensure that cost data is captured consistently and supports both operational and strategic decision-making.

#### Configure cost accounting parameters in Dynamics 365 Finance (90.10.075.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Setup > Parameters
- Menu item: &mi=Display:CAMParameters
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/access-rights-cost-object-controller

Configure and maintain Cost accounting > Setup > Parameters for the parent scenario.

Test cases:

- `90.10.075.100.010.010` View cost accounting parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.100.010.020` Update cost accounting parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a cost behavior policy in Dynamics 365 Finance (90.10.075.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Policies > Cost behavior policies
- Menu item: $mi=CAMCostBehaviorRule
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Create a cost behavior policy header with the captured accounting currency and policy name. Rules are blocked until their row action is captured. During discovery, ask how Accounting currency, Policy name, and Dimension hierarchy name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Accounting currency, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.075.100.100.100` Create cost behavior policy — Use New, enter the captured General policy fields, and save. Rules and named continuations remain outside this bounded procedure.

#### Create and configure a cost distribution policy in Dynamics 365 Finance (90.10.075.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Policies > Cost distribution policies
- Menu item: $mi=CAMCostDistributionRule
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Create a cost distribution policy header with its captured hierarchy, statistical dimension, description, and policy name fields. Rules are blocked until their row action is captured. During discovery, ask how Cost element dimension hierarchy, Dimension hierarchy name, and Cost object dimension hierarchy should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Cost element dimension hierarchy, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.075.100.200.100` Create cost distribution policy — Use New, enter the captured General policy fields, and save. Rules and named continuations remain outside this bounded procedure.

#### Create and configure a cost rollup policy in Dynamics 365 Finance (90.10.075.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Policies > Cost rollup policies
- Menu item: $mi=CAMCostRollupRule
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Create a cost rollup policy header with its captured hierarchy, description, and policy name fields. Rules are blocked until their row action is captured. During discovery, ask how Cost element dimension hierarchy, Dimension hierarchy name, and Cost object dimension hierarchy should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Cost element dimension hierarchy, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.075.100.300.100` Create cost rollup policy — Use New, enter the captured General policy fields, and save. Rules and named continuations remain outside this bounded procedure.

#### Create and configure statistical measure provider template in Dynamics 365 Finance (90.10.075.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Setup > Statistical measure provider templates
- Menu item: CAMAXStatisticalMeasureProviderTemplate
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the captured Statistical measure provider templates setup surface to configure setup data for Define cost accounting policies in Dynamics 365 Finance.

Test cases:

- `90.10.075.100.310.100` View statistical measure provider template — Validate view statistical measure provider template using the profiled setup surface.
- `90.10.075.100.310.200` Record info — Validate record info using the profiled setup surface.
- `90.10.075.100.310.300` Show list — Validate show list using the profiled setup surface.
- `90.10.075.100.310.400` Show filters — Validate show filters using the profiled setup surface.
- `90.10.075.100.310.500` Open in Microsoft Office — Validate open in microsoft office using the profiled setup surface.

#### Create and configure data connector system instance in Dynamics 365 Finance (90.10.075.100.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Setup > Data connector system instances
- Menu item: CAMDataConnectorSystemInstance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the captured Data connector system instances setup surface to configure setup data for Define cost accounting policies in Dynamics 365 Finance.

Test cases:

- `90.10.075.100.320.100` View data connector system instance — Validate view data connector system instance using the profiled setup surface.

#### Create overhead rate policies in Dynamics 365 Finance (90.10.075.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Policies > Overhead rate policies
- Menu item: &mi=Display:CAMOverheadRatePolicy
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Create the overhead rate policy header using the captured required Policy name and stop before uncaptured rule-row maintenance. During discovery, ask how Cost control unit, Name, and Cost element dimension should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Cost control unit, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.075.100.400.100` Create an overhead rate policy — Execute only the exact captured steps and stop at the stated evidence boundary.

### Define cost accounting reporting structure in Dynamics 365 Finance (90.10.075.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Defining the cost accounting reporting structure in Dynamics 365 Finance enables organizations to design how cost data is aggregated and reported. This includes configuring cost centers, cost objects, and hierarchies to support management reporting, variance analysis, and operational reviews.

#### Configure cost element dimensions in Dynamics 365 Finance (90.10.075.200.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Dimensions > Cost element dimensions
- Menu item: &mi=Display:CAMCostElementDimension
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost accounting > Dimensions > Cost element dimensions for the parent scenario.

Test cases:

- `90.10.075.200.010.010` Create cost element dimension — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.010.020` View cost element dimension — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.010.030` Update cost element dimension — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.010.040` Delete cost element dimension — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.010.050` Attempt to create cost element dimension without name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.010.060` Configure data provider for cost element dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.010.070` Configure mappings from cost element dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.010.080` Configure mappings to cost element dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.

#### Configure cost object dimensions in Dynamics 365 Finance (90.10.075.200.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Dimensions > Cost object dimensions
- Menu item: &mi=Display:CAMCostObjectDimension
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost accounting > Dimensions > Cost object dimensions for the parent scenario.

Test cases:

- `90.10.075.200.020.010` Create cost object dimension — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.020.020` View cost object dimension — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.020.030` Update cost object dimension — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.020.040` Delete cost object dimension — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.020.050` Attempt to create cost object dimension without name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.020.060` Configure data provider for cost object dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.020.070` Configure mappings from cost object dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.020.080` Configure mappings to cost object dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.

#### Configure cost accounting dimension hierarchies in Dynamics 365 Finance (90.10.075.200.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Dimensions > Dimension hierarchies
- Menu item: &mi=Display:CAMDimensionHierarchy
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/cost-rollup; https://learn.microsoft.com/dynamics365/finance/cost-accounting/dimension-hierarchy

Configure and maintain Cost accounting > Dimensions > Dimension hierarchies for the parent scenario.

Test cases:

- `90.10.075.200.030.010` Create cost accounting dimension hierarchy — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.030.020` View cost accounting dimension hierarchy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.030.030` Update cost accounting dimension hierarchy — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.030.040` Delete cost accounting dimension hierarchy — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.030.050` Copy cost accounting dimension hierarchy — Test type: Copy. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.030.060` Attempt to create cost accounting dimension hierarchy without dimension hierarchy name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure statistical dimensions for cost accounting in Dynamics 365 Finance (90.10.075.200.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Dimensions > Statistical dimensions
- Menu item: &mi=Display:CAMStatisticalDimension
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/statistical-measure-provider-template

Configure and maintain Cost accounting > Dimensions > Statistical dimensions for the parent scenario.

Test cases:

- `90.10.075.200.040.010` Create statistical dimension — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.040.020` View statistical dimension — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.040.030` Update statistical dimension — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.040.040` Delete statistical dimension — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.040.050` Attempt to create statistical dimension without name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.040.060` Configure data provider for statistical dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.040.070` Configure mappings from statistical dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.040.080` Configure mappings to statistical dimension — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.

#### Configure cost accounting dimensions in Dynamics 365 Supply Chain Management (90.10.075.200.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Dimensions > Dimensions
- Menu item: &mi=Display:CAMDimension
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/cost-dimension; https://learn.microsoft.com/dynamics365/finance/cost-accounting/cost-elements; https://learn.microsoft.com/dynamics365/finance/cost-accounting/map-cost-elements-dimension-members; https://learn.microsoft.com/dynamics365/finance/cost-accounting/tasks/create-cost-elements; https://learn.microsoft.com/dynamics365/finance/cost-accounting/tasks/create-cost-objects

Configure and maintain Cost accounting > Dimensions > Dimensions for the parent scenario.

Test cases:

- `90.10.075.200.050.010` Create cost accounting dimension — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.050.020` View cost accounting dimension — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.050.030` Update cost accounting dimension — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.050.040` Delete cost accounting dimension — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.050.050` Attempt to create cost accounting dimension without name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.050.060` Open cost dimension data provider configuration — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.050.070` Open cost dimension mappings from — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.050.080` Open cost dimension mappings to — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.

#### Import cost element dimension members in Dynamics 365 Supply Chain Management (90.10.075.200.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Imported data > Data entity > Imported cost element dimension members
- Menu item: &mi=Display:CAMImportedCostElementDimensionMember
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost accounting > Imported data > Data entity > Imported cost element dimension members for the parent scenario.

Test cases:

- `90.10.075.200.060.010` View imported cost element dimension members — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Import cost object dimension members (90.10.075.200.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Business Central
- Menu path: Cost accounting > Imported data > Data entity > Imported cost object dimension members
- Menu item: &mi=Display:CAMImportedCostObjectDimensionMember
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost accounting > Imported data > Data entity > Imported cost object dimension members for the parent scenario.

Test cases:

- `90.10.075.200.070.100` View imported cost object dimension members — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Import statistical dimension members in Dynamics 365 Supply Chain Management (90.10.075.200.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Imported data > Data entity > Imported statistical dimension members
- Menu item: &mi=Display:CAMImportedStatisticalDimensionMember
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost accounting > Imported data > Data entity > Imported statistical dimension members for the parent scenario.

Test cases:

- `90.10.075.200.080.010` View imported statistical dimension members — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure the cost control workspace in Dynamics 365 Finance (90.10.075.200.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Setup > Cost control workspace configuration
- Menu item: &mi=Display:CAMCostControlWorkspaceConfiguration
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/cost-accounting-home-page; https://learn.microsoft.com/dynamics365/finance/cost-accounting/cost-control-workspace

Configure and maintain Cost accounting > Setup > Cost control workspace configuration for the parent scenario.

Test cases:

- `90.10.075.200.090.010` Create cost control workspace configuration — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.090.020` View cost control workspace configuration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.090.030` Update cost control workspace configuration — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.090.040` Delete cost control workspace configuration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.200.090.050` Attempt to create cost control workspace configuration without name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

### Calculate overheads based on actual data in Dynamics 365 Finance (90.10.075.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Dynamics 365 Finance enables organizations to calculate overheads based on actual transaction data, applying allocation rules to distribute indirect costs across cost centers, projects, or products. This supports accurate cost analysis and operational decision-making.

### Calculate overheads based on budget data in Dynamics 365 Finance (90.10.075.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Dynamics 365 Finance allows organizations to calculate overheads using budgeted data, supporting planning, forecasting, and variance analysis. Budget-based overhead allocations help organizations anticipate indirect costs and compare planned vs. actual performance.

### Define cost accounting allocation rules in Dynamics 365 Finance (90.10.075.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Defining cost accounting allocation rules in Dynamics 365 Finance enables organizations to specify how costs are distributed across cost centers, projects, or products. Allocation rules can be based on actual or budgeted data, supporting accurate cost tracking and reporting.

#### Configure formula allocation bases for cost accounting in Dynamics 365 Finance (90.10.075.500.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Allocation bases > Formula allocation bases
- Menu item: &mi=Display:CAMFormulaAllocationBase
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/overhead-calculation

Configure and maintain Cost accounting > Allocation bases > Formula allocation bases for the parent scenario.

Test cases:

- `90.10.075.500.010.010` Create formula allocation base — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.010.020` View formula allocation base — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.010.030` Update formula allocation base — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.010.040` Delete formula allocation base — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.010.050` Attempt to create formula allocation base without name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.010.060` Attempt to save formula allocation base factor without alias — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure hierarchy allocation bases for cost accounting in Dynamics 365 Finance (90.10.075.500.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Allocation bases > Hierarchy allocation bases
- Menu item: &mi=Display:CAMHierarchyAllocationBase
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost accounting > Allocation bases > Hierarchy allocation bases for the parent scenario.

Test cases:

- `90.10.075.500.020.010` Create hierarchy allocation base — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.020.020` View hierarchy allocation base — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.020.030` Update hierarchy allocation base — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.020.040` Delete hierarchy allocation base — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure predefined dimension member allocation bases in Dynamics 365 Finance (90.10.075.500.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Allocation bases > Prefefined dimension member allocation bases
- Menu item: &mi=Display:CAMPredefinedMemberAllocationBase
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/allocation-bases

Configure and maintain Cost accounting > Allocation bases > Predefined dimension member allocation bases for the parent scenario.

Test cases:

- `90.10.075.500.030.010` View predefined dimension member allocation base — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Define cost allocation policies in Dynamics 365 Finance (90.10.075.500.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Policies > Cost allocation policies
- Menu item: &mi=Display:CAMCostAllocationRule
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/cost-accounting/allocation-bases

Configure and maintain Cost accounting > Policies > Cost allocation policies for the parent scenario.

Test cases:

- `90.10.075.500.040.100` Create cost allocation policy — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.040.200` View cost allocation policy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.040.300` Update cost allocation policy — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.040.400` Delete cost allocation policy — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.040.500` Attempt to create cost allocation policy without policy name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.075.500.040.600` Expire cost allocation rule — Test type: Named action. Starts from the Dynamics 365 home page; each step is one click.

## Develop asset policies (90.10.100.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.2 Perform cost accounting and control
- Functional area: Business process catalog > Record to report

Configure fixed asset policies including the capitalization threshold and related fixed asset parameters that govern asset acquisition, depreciation, and disposal. Process type: Setup.

### Determine the capitalization threshold for assets in Dynamics 365 Finance (90.10.100.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed assets parameters
- Menu item: $mi=AssetParameters
- Functional area: Functional areas > Finance > Accounting > Asset financials

A critical step for processing fixed asset transactions within Dynamics 365 is specifying a base capitalization threshold policy which will apply to all fixed asset records. The capitalization threshold value is utilized to determine the minimum required acquisition price for an asset to be depreciated against and should fall within the standard range of between $500 to $10,000 but can be adjusted based on firm policy.

#### Configure the fixed asset capitalization threshold in Dynamics 365 Finance (90.10.100.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Fixed assets
- Products: Finance
- Menu path: Fixed assets > Setup > Fixed assets parameters
- Menu item: $mi=AssetParameters
- Functional area: Functional areas > Finance > Accounting > Asset financials

On the Fixed assets parameters page (Fixed assets > General), set the capitalization threshold, enable 'Consider capitalization threshold', and set the minimum depreciation amount so acquisitions below the threshold are not capitalized.

Test cases:

- `90.10.100.100.100.100` Configure the capitalization threshold — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.100.100.100.200` View the capitalization threshold — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.100.100.100.300` Update the capitalization threshold — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

## Develop tax strategy (90.10.200.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Finance
- APQC: 9.9.1 Develop tax strategy and plan
- Functional area: Business process catalog > Record to report

Configure the indirect and withholding tax framework: sales tax authorities, sales tax codes and rates, settlement periods, use tax, withholding tax, and tax exemptions that govern tax calculation, reporting, and compliance. Process type: Setup.

### Configure tax authorities in Dynamics 365 Finance (90.10.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax authorities
- Menu item: $mi=TaxAuthority
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Configuring tax authorities in Dynamics 365 Finance involves setting up the governmental or regulatory bodies to which taxes are reported and paid. This includes defining the authority’s details, reporting requirements, and linking them to relevant tax codes and settlement periods. The system supports multiple authorities per legal entity and integrates with tax calculation and reporting modules.

#### Create and configure a sales tax authority in Dynamics 365 Finance (90.10.200.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax authorities
- Menu item: $mi=TaxAuthority
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the Sales tax authorities page, create a tax authority with its name, the settlement vendor account, and the report layout used for tax reporting.

Test cases:

- `90.10.200.100.100.100` Create a sales tax authority — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.100.100.200` View a sales tax authority — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.100.100.300` Delete a sales tax authority — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect Retail and Commerce > Channel setup > Sales taxes > Tax configuration > Tax setup (90.10.200.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Sales taxes > Tax configuration > Tax setup
- Menu item: &mi=Display:TaxSolutionScope
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Read-only inspection of Retail and Commerce > Channel setup > Sales taxes > Tax configuration > Tax setup through &mi=Display:TaxSolutionScope. Tax setup scope definition; not a Commerce navigation-hierarchy consumer. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `90.10.200.100.110.100` Read Retail and Commerce > Channel setup > Sales taxes > Tax configuration > Tax setup — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:TaxSolutionScope` in the explicit authorized context; do not substitute a sibling shared-form menu. - 2. Open exact TaxSolutionScope; actual form TaxSolutionScopeSetup/Tax setup. Resolve caller's existing setup using NavigationListGrid_Name; compare NavigationListGrid_Description. - 3. CurrentVersion/Reference is explicitly readonly lookup-capable ReferenceGroup with Name Link child. Read EntityTabPage/LedgerList TaxSolutionScopeSetup_Ledger and _Status as Companies/Status columns for that selected setup. - 4. Return named setup/reference/company/status observations; no status enum, editable company list or tax calculation/activation behavior was exposed. Parameters button was not opened and is not the same as generic TaxParameters. - 5. Empty ledger rows under empty parent do not prove all companies lack tax setup. - 6. Compare only explicitly requested values on the same uniquely identified context; report wrong menu, ambiguous/nonvisible key or unresolved parent/reference scope precisely. Leave configuration unchanged and do not invoke the retained action intent.

#### Create country/region tax parameters in Dynamics 365 Finance (90.10.200.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Country/region parameters
- Menu item: &mi=Display:TaxCountryRegionParameters
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Create country/region parameters using only the captured Country/region, Check tax exempt number, New, and Save controls. During discovery, ask how Country/region and Check tax exempt number should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Country/region, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.200.100.200.100` Create country/region tax parameters — Enter only supplied captured values, invoke Save, and stop after Save.

#### Create and configure tax configuration in Dynamics 365 Finance (90.10.200.100.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Expense management
- Products: Finance
- Menu path: Expense management > Setup > General > Tax configurations
- Menu item: TrvExpenseTaxConfiguration
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Tax configurations profile to create and configure tax configuration in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.100.610.100` Create tax configuration — Prerequisite: open the cached Tax configurations page and perform one profile-supported objective: Create tax configuration. Do not infer continuation beyond captured controls.
- `90.10.200.100.610.200` Update tax configuration — Prerequisite: open the cached Tax configurations page and perform one profile-supported objective: Update tax configuration. Do not infer continuation beyond captured controls.
- `90.10.200.100.610.300` View tax configuration — Prerequisite: open the cached Tax configurations page and perform one profile-supported objective: View tax configuration. Do not infer continuation beyond captured controls.
- `90.10.200.100.610.400` Delete tax configuration — Prerequisite: open the cached Tax configurations page and perform one profile-supported objective: Delete tax configuration. Do not infer continuation beyond captured controls.

#### Create and configure sales tax authority in Dynamics 365 Finance (90.10.200.100.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax authorities
- Menu item: TaxAuthority
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax authorities profile to create and configure sales tax authority in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.100.620.100` Create sales tax authority — Prerequisite: open the cached Sales tax authorities page and perform one profile-supported objective: Create sales tax authority. Do not infer continuation beyond captured controls.
- `90.10.200.100.620.200` Update sales tax authority — Prerequisite: open the cached Sales tax authorities page and perform one profile-supported objective: Update sales tax authority. Do not infer continuation beyond captured controls.
- `90.10.200.100.620.300` View sales tax authority — Prerequisite: open the cached Sales tax authorities page and perform one profile-supported objective: View sales tax authority. Do not infer continuation beyond captured controls.
- `90.10.200.100.620.400` Delete sales tax authority — Prerequisite: open the cached Sales tax authorities page and perform one profile-supported objective: Delete sales tax authority. Do not infer continuation beyond captured controls.

#### Maintain tax calculation parameter in Dynamics 365 Finance (90.10.200.100.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Tax configuration > Tax calculation parameters
- Menu item: TaxIntegrationTaxServiceParameters
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Tax calculation parameters profile to maintain tax calculation parameter in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.100.630.100` Update tax calculation parameter — Prerequisite: open the cached Tax calculation parameters page and perform one profile-supported objective: Update tax calculation parameter. Do not infer continuation beyond captured controls.
- `90.10.200.100.630.200` View tax calculation parameter — Prerequisite: open the cached Tax calculation parameters page and perform one profile-supported objective: View tax calculation parameter. Do not infer continuation beyond captured controls.

### Configure tax authorities in Dynamics 365 Business Central (90.10.200.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

### Configure tax rates in Dynamics 365 Finance (90.10.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes; Tax > Indirect taxes > Sales tax > Sales tax groups
- Menu item: $mi=TaxTable; &mi=TaxGroup; &mi=TaxTableLTMFormActionPaneTab
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/set-up-sales-tax-groups-item-sales-tax-groups; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-split-payment-invoices-issued-public-administration; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-sales-tax-groups-reverse-charge-vat

Define sales tax codes and their rates so tax is calculated correctly on sales and purchase transactions.

#### Configure currency exchange rate types for sales tax (90.10.200.200.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Currency exchange rate types for sales tax
- Menu item: &mi=Display:CurrencyExchangeRateTypes
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Configure and maintain General ledger > Currencies > Currency exchange rate types for sales tax for the parent scenario.

Test cases:

- `90.10.200.200.010.100` Create currency exchange rate type for sales tax — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.200.010.200` View currency exchange rate type for sales tax — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.200.010.300` Delete currency exchange rate type for sales tax — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure exchange rate calculation rules for sales tax in Dynamics 365 Finance (90.10.200.200.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Currencies > Exchange rate calculation rules for sales tax
- Menu item: &mi=Display:ExchangeRateCalculationRules
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Configure and maintain General ledger > Currencies > Exchange rate calculation rules for sales tax for the parent scenario.

#### Create a tax application record for a LATAM sales tax code (90.10.200.200.030)

- Work item type: System process
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: &mi=TaxTableLTMFormActionPaneTab
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application</a> </div>

You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

Test cases:

- `90.10.200.200.030.200` Edit a tax application record for a LATAM sales tax code — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `90.10.200.200.030.300` Delete a tax application record for a LATAM sales tax code — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

#### Create and configure a sales tax code in Dynamics 365 Finance (90.10.200.200.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: $mi=TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the Sales tax codes page, create a sales tax code and set the settlement period, ledger posting group, and sales tax currency that control how tax is settled and posted.

Test cases:

- `90.10.200.200.040.100` Create a sales tax code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.200.040.200` View a sales tax code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.200.040.300` Delete a sales tax code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain sales tax code values (rates and effective dates) in Dynamics 365 Finance (90.10.200.200.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes; Tax > Indirect taxes > Sales tax > Sales tax groups
- Menu item: $mi=TaxTable; &mi=TaxGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/set-up-sales-tax-groups-item-sales-tax-groups; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-split-payment-invoices-issued-public-administration; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-sales-tax-groups-reverse-charge-vat

On a sales tax code, use the Values button to enter the tax rate and its effective dates, which drives the tax calculation.

Test cases:

- `90.10.200.200.050.100` Add a sales tax rate value — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.200.050.200` Update a sales tax rate value — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.200.050.300` Remove a LATAM sales tax group jurisdiction record — This process enhances tax groups with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables dynamic selection of tax groups based on address information, ensuring that the system suggests the most accurate match according to the geographic configuration.

#### Configure LATAM jurisdiction-based additional data for sales tax codes (90.10.200.200.100)

- Work item type: System process
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: &mi=TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

This process extends tax codes with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables context-based selection of tax codes, ensuring the system proposes the most accurate options according to the geographic configuration defined for each transaction.

Test cases:

- `90.10.200.200.100.100` Add a LATAM tax code jurisdiction record — This process extends tax codes with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables context-based selection of tax codes, ensuring the system proposes the most accurate options according to the geographic configuration defined for each transaction.
- `90.10.200.200.100.200` Edit a LATAM tax code jurisdiction record — This process extends tax codes with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables context-based selection of tax codes, ensuring the system proposes the most accurate options according to the geographic configuration defined for each transaction.
- `90.10.200.200.100.300` Remove a LATAM tax code jurisdiction record — This process extends tax codes with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables context-based selection of tax codes, ensuring the system proposes the most accurate options according to the geographic configuration defined for each transaction.

#### Maintain ReverseChargeRule_W (90.10.200.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: ReverseChargeRule_W
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Tax-treatment applicability setup belongs to the existing Finance tax-configuration scenario; never substitute withholding, use-tax or a transaction-posting process.

Author draft instructions only. No demo company, sample item group, threshold, date, checkbox or action is a caller default. Do not enable a feature, create prerequisites, change ledger parameters or post an invoice. A hidden menu is a current-environment discrepancy, not global feature absence.

Test cases:

- `90.10.200.200.110.100` Inspect an existing reverse-charge applicability rule — Author draft instructions only. No demo company, sample item group, threshold, date, checkbox or action is a caller default. Do not enable a feature, create prerequisites, change ledger parameters or post an invoice. A hidden menu is a current-environment discrepancy, not global feature absence.  The exact form name is listed in the first-party article's ms.search.form metadata. No successful current-environment form open, control IDs or live operation is claimed.  Required inputs: [ "@company", "@ruleApplicability", "@expectedValues" ]
- `90.10.200.200.110.110` Create a UK reverse-charge rule with supplied applicability — Author draft instructions only. No demo company, sample item group, threshold, date, checkbox or action is a caller default. Do not enable a feature, create prerequisites, change ledger parameters or post an invoice. A hidden menu is a current-environment discrepancy, not global feature absence.  The exact form name is listed in the first-party article's ms.search.form metadata. No successful current-environment form open, control IDs or live operation is claimed.  UK-documented rule setup only, not a universal localization Create contract. The company, existing prerequisite group, every intended applicability value and any explicitly requested checkbox must be supplied. The source documents New and Save but proves no current-environment persistence or permission.  Required inputs: [ "@company", "@documentType", "@partnerCountryType", "@domesticDeliveryWhenApplicable", "@existingReverseChargeItemGroup", "@thresholdAmount", "@effectiveDate", "@expirationDate", "@action", "@emptyOutgoingTaxBase" ]

#### Maintain PSNTaxHSTDimensions (90.10.200.200.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: PSNTaxHSTDimensions
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Inspect Canadian HST dimension selection and priority

The public guide establishes dimension-selection intent/order and the existing-rule constraint, but not exact target control IDs, selection/reorder/save mechanics or a keyed persisted UI Create/update contract. Current exact native menu open failed and label search found only unrelated tariffs.

Test cases:

- `90.10.200.200.120.100` Inspect Canadian HST dimension selection and priority — The public guide establishes dimension-selection intent/order and the existing-rule constraint, but not exact target control IDs, selection/reorder/save mechanics or a keyed persisted UI Create/update contract. Current exact native menu open failed and label search found only unrelated tariffs.  Documented human route only. Native menu acceptance and technical control IDs are not claimed.  Required inputs: [ "@company", "@expectedValues", "@expectedDimensions", "@expectedPriority", "@expectedTaxCodes" ]

#### Maintain PSNTaxHSTDimensionRules (90.10.200.200.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: PSNTaxHSTDimensionRules
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Inspect Canadian HST dimension-combination tax-code rules

The official guide explicitly documents New, dimension values, up to five tax codes and Save, but does not expose exact dynamic grid/control IDs and UI compiler bindings/reference resolution. No target UI Create contract or fresh form availability is claimed.

Test cases:

- `90.10.200.200.130.100` Inspect Canadian HST dimension-combination tax-code rules — The official guide explicitly documents New, dimension values, up to five tax codes and Save, but does not expose exact dynamic grid/control IDs and UI compiler bindings/reference resolution. No target UI Create contract or fresh form availability is claimed.  Documented human route only. Native menu acceptance and technical control IDs are not claimed.  Required inputs: [ "@company", "@expectedValues", "@expectedDimensions", "@expectedPriority", "@expectedTaxCodes" ]

#### Configure tax applications for LATAM sales tax codes in Dynamics 365 Finance (90.10.200.200.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: &mi=TaxTableLTMFormActionPaneTab
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application

You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

Test cases:

- `90.10.200.200.150.100` Create a tax application record for a LATAM sales tax code — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `90.10.200.200.150.200` Edit a tax application record for a LATAM sales tax code — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `90.10.200.200.150.300` Delete a tax application record for a LATAM sales tax code — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

#### Configure LATAM jurisdiction-based additional data for sales tax groups (90.10.200.200.200)

- Work item type: System process
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax groups
- Menu item: &mi=TaxGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

This process enhances tax groups with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables dynamic selection of tax groups based on address information, ensuring that the system suggests the most accurate match according to the geographic configuration.

Test cases:

- `90.10.200.200.200.100` Add a LATAM sales tax group jurisdiction record — This process enhances tax groups with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables dynamic selection of tax groups based on address information, ensuring that the system suggests the most accurate match according to the geographic configuration.
- `90.10.200.200.200.200` Edit a LATAM sales tax group jurisdiction record — This process enhances tax groups with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables dynamic selection of tax groups based on address information, ensuring that the system suggests the most accurate match according to the geographic configuration.
- `90.10.200.200.200.300` Remove a LATAM sales tax group jurisdiction record — This process enhances tax groups with additional attributes (such as country, state, and locality) to simplify their assignment in customer and vendor master data. It enables dynamic selection of tax groups based on address information, ensuring that the system suggests the most accurate match according to the geographic configuration.

#### Create and configure item sales tax groups in Dynamics 365 Finance (90.10.200.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Item sales tax groups
- Menu item: &mi=Display:TaxItemGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Create the item sales tax group header using the captured group, description, reporting type, New, and Save controls. During discovery, ask how Item sales tax group, Reporting type, and Description should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Item sales tax group, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.10.200.200.300.100` Create an item sales tax group — Use only the captured New, header field controls, and Save; stop at the captured boundary.

#### Create and configure sales tax group in Dynamics 365 Finance (90.10.200.200.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax groups
- Menu item: TaxGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax groups profile to create and configure sales tax group in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.200.610.100` Create sales tax group — Prerequisite: open the cached Sales tax groups page and perform one profile-supported objective: Create sales tax group. Do not infer continuation beyond captured controls.
- `90.10.200.200.610.200` Update sales tax group — Prerequisite: open the cached Sales tax groups page and perform one profile-supported objective: Update sales tax group. Do not infer continuation beyond captured controls.
- `90.10.200.200.610.300` View sales tax group — Prerequisite: open the cached Sales tax groups page and perform one profile-supported objective: View sales tax group. Do not infer continuation beyond captured controls.
- `90.10.200.200.610.400` Delete sales tax group — Prerequisite: open the cached Sales tax groups page and perform one profile-supported objective: Delete sales tax group. Do not infer continuation beyond captured controls.

#### Manage unposted transactions that use the selected sales tax group for sales tax group in Dynamics 365 Finance (90.10.200.200.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax groups
- Menu item: TaxGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax groups profile to manage unposted transactions that use the selected sales tax group for sales tax group in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.200.620.100` Unposted transactions that use the selected sales tax group — Prerequisite: open the cached Sales tax groups page and perform one profile-supported objective: Unposted transactions that use the selected sales tax group. Do not infer continuation beyond captured controls.

#### Manage all unposted transactions for sales tax group in Dynamics 365 Finance (90.10.200.200.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax groups
- Menu item: TaxGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax groups profile to manage all unposted transactions for sales tax group in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.200.630.100` All unposted transactions — Prerequisite: open the cached Sales tax groups page and perform one profile-supported objective: All unposted transactions. Do not infer continuation beyond captured controls.

### Configure tax rates in Dynamics 365 Business Central (90.10.200.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

### Configure tax settlement periods in Dynamics 365 Finance (90.10.200.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax settlement periods
- Menu item: $mi=TaxPeriod
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Tax settlement periods in Dynamics 365 Finance define the intervals at which taxes are reported and paid to authorities (monthly, quarterly, annually). The system automates the calculation of tax liabilities and supports settlement, reporting, and payment processes.

#### Create and configure a sales tax settlement period in Dynamics 365 Finance (90.10.200.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax settlement periods
- Menu item: $mi=TaxPeriod
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the Sales tax settlement periods page, create a settlement period, link it to a tax authority, and set the period interval unit and duration.

Test cases:

- `90.10.200.300.100.100` Create a sales tax settlement period — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.300.100.200` View a sales tax settlement period — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Define period intervals for a sales tax settlement period in Dynamics 365 Finance (90.10.200.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax settlement periods
- Menu item: $mi=TaxPeriod
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the Period intervals FastTab of a settlement period, add the dated intervals (From date / To date) that make up the settlement period.

Test cases:

- `90.10.200.300.200.100` Add a period interval — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.300.200.200` Remove a period interval — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain sales tax settlement period in Dynamics 365 Finance (90.10.200.300.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax settlement periods
- Menu item: TaxPeriod
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Create, review, update, or remove sales tax settlement period setup using the captured Sales tax settlement periods page. Sales tax settlement periods define the filing and payment intervals over which posted sales tax is collected for settlement with a tax authority. Each legal-entity record identifies the authority, interval frequency and duration, payment terms, correction treatment, and the dated periods available for settlement.

Before configuration, establish the sales tax authority and agree the statutory filing calendar, payment timing, correction policy, and whether settlement should use batch processing. Create the period intervals that cover the required reporting dates without gaps or unintended overlap. Coordinate the design with sales tax codes, because each code references a settlement period and will be settled according to that calendar.

The period is consumed by sales tax settlement and payment processing and supports inquiries into posted tax and settlements by interval. Validate it by assigning a representative tax code, posting transactions within a defined interval, and running a controlled settlement to confirm the date range, authority, corrections, and payment result. Review periods before each new reporting year and whenever authorities or filing frequencies change, because missing or incorrect intervals can delay settlement or include transactions in the wrong return.

Test cases:

- `90.10.200.300.510.100` Create sales tax settlement period — Perform the profile-supported operation **Create sales tax settlement period** on the cached Sales tax settlement periods page. Stay within captured controls and stop at uninspected dialog boundaries.
- `90.10.200.300.510.200` Update sales tax settlement period — Perform the profile-supported operation **Update sales tax settlement period** on the cached Sales tax settlement periods page. Stay within captured controls and stop at uninspected dialog boundaries.
- `90.10.200.300.510.300` View sales tax settlement period — Perform the profile-supported operation **View sales tax settlement period** on the cached Sales tax settlement periods page. Stay within captured controls and stop at uninspected dialog boundaries.
- `90.10.200.300.510.400` Delete sales tax settlement period — Perform the profile-supported operation **Delete sales tax settlement period** on the cached Sales tax settlement periods page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Define period intervals for a sales tax settlement period in Dynamics 365 Finance (90.10.200.300.520)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax settlement periods
- Menu item: TaxPeriod
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Maintain the captured Period intervals child collection for sales tax settlement period using the profiled FastTab controls. Sales tax settlement periods define the filing and payment intervals over which posted sales tax is collected for settlement with a tax authority. Each legal-entity record identifies the authority, interval frequency and duration, payment terms, correction treatment, and the dated periods available for settlement.

Before configuration, establish the sales tax authority and agree the statutory filing calendar, payment timing, correction policy, and whether settlement should use batch processing. Create the period intervals that cover the required reporting dates without gaps or unintended overlap. Coordinate the design with sales tax codes, because each code references a settlement period and will be settled according to that calendar.

The period is consumed by sales tax settlement and payment processing and supports inquiries into posted tax and settlements by interval. Validate it by assigning a representative tax code, posting transactions within a defined interval, and running a controlled settlement to confirm the date range, authority, corrections, and payment result. Review periods before each new reporting year and whenever authorities or filing frequencies change, because missing or incorrect intervals can delay settlement or include transactions in the wrong return.

Test cases:

- `90.10.200.300.520.100` Add period intervals — Perform the profile-supported operation **Add period intervals** on the cached Sales tax settlement periods page. Stay within captured controls and stop at uninspected dialog boundaries.
- `90.10.200.300.520.200` Remove period intervals — Perform the profile-supported operation **Remove period intervals** on the cached Sales tax settlement periods page. Stay within captured controls and stop at uninspected dialog boundaries.
- `90.10.200.300.520.300` View period intervals — Perform the profile-supported operation **View period intervals** on the cached Sales tax settlement periods page. Stay within captured controls and stop at uninspected dialog boundaries.

### Manage sales tax exemption in the UK in Dynamics 365 Finance (90.10.200.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax exemptions
- Menu item: $mi=TaxExempt
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Managing sales tax exemption in the UK in Dynamics 365 Finance enables organizations to apply and track exemptions for qualifying customers, products, or transactions. The system supports documentation, validation, and reporting of exempt sales for compliance.

#### Configure UK sales tax exemption in Dynamics 365 Finance (90.10.200.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax exemptions
- Menu item: $mi=TaxExempt
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the sales tax exemption setup, create an exempt sales tax code/group configuration that applies the UK exemption to qualifying transactions.

Test cases:

- `90.10.200.400.100.100` Configure UK sales tax exemption — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.400.100.200` View the UK sales tax exemption — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure tax branch in Dynamics 365 Finance (90.10.200.400.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Tax branch
- Menu item: TaxBranch
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Tax branch profile to create and configure tax branch in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.400.610.100` Update tax branch — Prerequisite: open the cached Tax branch page and perform one profile-supported objective: Update tax branch. Do not infer continuation beyond captured controls.
- `90.10.200.400.610.200` View tax branch — Prerequisite: open the cached Tax branch page and perform one profile-supported objective: View tax branch. Do not infer continuation beyond captured controls.

#### Create and configure foreign trade parameters in Dynamics 365 Finance (90.10.200.400.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Foreign trade > Foreign trade parameters
- Menu item: IntrastatParameters
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Foreign trade parameters profile to create and configure foreign trade parameters in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.400.620.100` Update foreign trade parameters — Prerequisite: open the cached Foreign trade parameters page and perform one profile-supported objective: Update foreign trade parameters. Do not infer continuation beyond captured controls.
- `90.10.200.400.620.200` View foreign trade parameters — Prerequisite: open the cached Foreign trade parameters page and perform one profile-supported objective: View foreign trade parameters. Do not infer continuation beyond captured controls.

#### Create and configure port in Dynamics 365 Finance (90.10.200.400.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Foreign trade > Port
- Menu item: IntrastatPort
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Port profile to create and configure port in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.400.630.100` Update port — Prerequisite: open the cached Port page and perform one profile-supported objective: Update port. Do not infer continuation beyond captured controls.
- `90.10.200.400.630.200` View port — Prerequisite: open the cached Port page and perform one profile-supported objective: View port. Do not infer continuation beyond captured controls.

#### Create and configure statistics procedure in Dynamics 365 Finance (90.10.200.400.640)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Foreign trade > Statistics procedure
- Menu item: IntrastatStatProc
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Statistics procedure profile to create and configure statistics procedure in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.400.640.100` Update statistics procedure — Prerequisite: open the cached Statistics procedure page and perform one profile-supported objective: Update statistics procedure. Do not infer continuation beyond captured controls.
- `90.10.200.400.640.200` View statistics procedure — Prerequisite: open the cached Statistics procedure page and perform one profile-supported objective: View statistics procedure. Do not infer continuation beyond captured controls.

#### Create and configure transaction code in Dynamics 365 Finance (90.10.200.400.650)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Foreign trade > Transaction codes
- Menu item: IntrastatTransactionCode
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Transaction codes profile to create and configure transaction code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.400.650.100` Update transaction code — Prerequisite: open the cached Transaction codes page and perform one profile-supported objective: Update transaction code. Do not infer continuation beyond captured controls.
- `90.10.200.400.650.200` View transaction code — Prerequisite: open the cached Transaction codes page and perform one profile-supported objective: View transaction code. Do not infer continuation beyond captured controls.

#### Create and configure transport method in Dynamics 365 Finance (90.10.200.400.660)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Foreign trade > Transport method
- Menu item: IntrastatTransportMode
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Transport method profile to create and configure transport method in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.400.660.100` Update transport method — Prerequisite: open the cached Transport method page and perform one profile-supported objective: Update transport method. Do not infer continuation beyond captured controls.
- `90.10.200.400.660.200` View transport method — Prerequisite: open the cached Transport method page and perform one profile-supported objective: View transport method. Do not infer continuation beyond captured controls.

#### Create and configure tax exempt number in Dynamics 365 Finance (90.10.200.400.670)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Tax exempt numbers
- Menu item: TaxVATNumTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Tax exempt numbers profile to create and configure tax exempt number in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.400.670.100` Create tax exempt number — Prerequisite: open the cached Tax exempt numbers page and perform one profile-supported objective: Create tax exempt number. Do not infer continuation beyond captured controls.
- `90.10.200.400.670.200` Update tax exempt number — Prerequisite: open the cached Tax exempt numbers page and perform one profile-supported objective: Update tax exempt number. Do not infer continuation beyond captured controls.
- `90.10.200.400.670.300` View tax exempt number — Prerequisite: open the cached Tax exempt numbers page and perform one profile-supported objective: View tax exempt number. Do not infer continuation beyond captured controls.
- `90.10.200.400.670.400` Delete tax exempt number — Prerequisite: open the cached Tax exempt numbers page and perform one profile-supported objective: Delete tax exempt number. Do not infer continuation beyond captured controls.

### Manage sales tax exemption in the UK in Dynamics 365 Business Central (90.10.200.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

### Manage sales tax exemption in the US in Dynamics 365 Finance (90.10.200.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax exemptions
- Menu item: $mi=TaxExempt
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Managing sales tax exemption in the US in Dynamics 365 Finance allows organizations to apply and track exemptions for qualifying customers, products, or transactions. The system supports exemption certificate management, validation, and reporting for compliance with state and federal regulations.

#### Configure US sales tax exemption in Dynamics 365 Finance (90.10.200.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax exemptions
- Menu item: $mi=TaxExempt
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the sales tax exemption setup, create the US exemption configuration and record the exemption certificate details for qualifying customers.

Test cases:

- `90.10.200.500.100.100` Configure US sales tax exemption — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.500.100.200` View the US sales tax exemption — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure Italian sales tax book section in Dynamics 365 Finance (90.10.200.500.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Italian sales tax book sections
- Menu item: TaxBookSection
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Italian sales tax book sections profile to create and configure Italian sales tax book section in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.500.610.100` Update Italian sales tax book section — Prerequisite: open the cached Italian sales tax book sections page and perform one profile-supported objective: Update Italian sales tax book section. Do not infer continuation beyond captured controls.
- `90.10.200.500.610.200` View Italian sales tax book section — Prerequisite: open the cached Italian sales tax book sections page and perform one profile-supported objective: View Italian sales tax book section. Do not infer continuation beyond captured controls.

#### Create and configure Italian sales tax book in Dynamics 365 Finance (90.10.200.500.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Italian sales tax books
- Menu item: TaxBook
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Italian sales tax books profile to create and configure Italian sales tax book in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.500.620.100` Update Italian sales tax book — Prerequisite: open the cached Italian sales tax books page and perform one profile-supported objective: Update Italian sales tax book. Do not infer continuation beyond captured controls.
- `90.10.200.500.620.200` View Italian sales tax book — Prerequisite: open the cached Italian sales tax books page and perform one profile-supported objective: View Italian sales tax book. Do not infer continuation beyond captured controls.

#### Create and configure sales tax exempt code in Dynamics 365 Finance (90.10.200.500.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax exempt codes
- Menu item: TaxExemptCodeTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax exempt code profile to create and configure sales tax exempt code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.500.630.100` Create sales tax exempt code — Prerequisite: open the cached Sales tax exempt code page and perform one profile-supported objective: Create sales tax exempt code. Do not infer continuation beyond captured controls.
- `90.10.200.500.630.200` Update sales tax exempt code — Prerequisite: open the cached Sales tax exempt code page and perform one profile-supported objective: Update sales tax exempt code. Do not infer continuation beyond captured controls.
- `90.10.200.500.630.300` View sales tax exempt code — Prerequisite: open the cached Sales tax exempt code page and perform one profile-supported objective: View sales tax exempt code. Do not infer continuation beyond captured controls.
- `90.10.200.500.630.400` Delete sales tax exempt code — Prerequisite: open the cached Sales tax exempt code page and perform one profile-supported objective: Delete sales tax exempt code. Do not infer continuation beyond captured controls.

#### Manage translations for sales tax exempt code in Dynamics 365 Finance (90.10.200.500.640)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax exempt codes
- Menu item: TaxExemptCodeTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax exempt code profile to manage translations for sales tax exempt code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.500.640.100` Translations — Prerequisite: open the cached Sales tax exempt code page and perform one profile-supported objective: Translations. Do not infer continuation beyond captured controls.

#### Create and configure sales tax reporting code in Dynamics 365 Finance (90.10.200.500.650)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax reporting codes
- Menu item: TaxReportCollection
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax reporting codes profile to create and configure sales tax reporting code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.500.650.100` Create sales tax reporting code — Prerequisite: open the cached Sales tax reporting codes page and perform one profile-supported objective: Create sales tax reporting code. Do not infer continuation beyond captured controls.
- `90.10.200.500.650.200` Update sales tax reporting code — Prerequisite: open the cached Sales tax reporting codes page and perform one profile-supported objective: Update sales tax reporting code. Do not infer continuation beyond captured controls.
- `90.10.200.500.650.300` View sales tax reporting code — Prerequisite: open the cached Sales tax reporting codes page and perform one profile-supported objective: View sales tax reporting code. Do not infer continuation beyond captured controls.
- `90.10.200.500.650.400` Delete sales tax reporting code — Prerequisite: open the cached Sales tax reporting codes page and perform one profile-supported objective: Delete sales tax reporting code. Do not infer continuation beyond captured controls.

#### Manage sales tax reporting codes for sales tax reporting code in Dynamics 365 Finance (90.10.200.500.660)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Sales tax reporting codes
- Menu item: TaxReportCollection
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax reporting codes profile to manage sales tax reporting codes for sales tax reporting code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.500.660.100` Sales tax reporting codes — Prerequisite: open the cached Sales tax reporting codes page and perform one profile-supported objective: Sales tax reporting codes. Do not infer continuation beyond captured controls.

### Manage sales tax exemption in the US in Dynamics 365 Business Central (90.10.200.501)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

### Manage use taxes in Dynamics 365 Finance (90.10.200.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: $mi=TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Managing use taxes in Dynamics 365 Finance enables organizations to calculate and report taxes on goods and services purchased for use rather than resale. The system automates use tax calculation, supports compliance, and integrates with procurement and accounts payable modules.

#### Configure a sales tax code for use tax in Dynamics 365 Finance (90.10.200.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: $mi=TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the Sales tax codes page, create a sales tax code for use tax with its settlement period, ledger posting group, and currency; the use-tax behavior (origin) is set on the Calculation tab.

Test cases:

- `90.10.200.600.100.100` Configure a use tax sales tax code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.600.100.200` View the use tax sales tax code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure sales tax code in Dynamics 365 Finance (90.10.200.600.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax codes profile to create and configure sales tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.600.610.100` Create sales tax code — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: Create sales tax code. Do not infer continuation beyond captured controls.
- `90.10.200.600.610.200` Update sales tax code — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: Update sales tax code. Do not infer continuation beyond captured controls.
- `90.10.200.600.610.300` View sales tax code — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: View sales tax code. Do not infer continuation beyond captured controls.
- `90.10.200.600.610.400` Delete sales tax code — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: Delete sales tax code. Do not infer continuation beyond captured controls.

#### Manage values for sales tax code in Dynamics 365 Finance (90.10.200.600.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax codes profile to manage values for sales tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.600.620.100` Values — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: Values. Do not infer continuation beyond captured controls.

#### Manage limits for sales tax code in Dynamics 365 Finance (90.10.200.600.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax codes profile to manage limits for sales tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.600.630.100` Limits — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: Limits. Do not infer continuation beyond captured controls.

#### Manage external codes for sales tax code in Dynamics 365 Finance (90.10.200.600.640)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax codes profile to manage external codes for sales tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.600.640.100` External codes — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: External codes. Do not infer continuation beyond captured controls.

#### Manage sales tax reporting codes for sales tax code in Dynamics 365 Finance (90.10.200.600.650)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Sales tax > Sales tax codes
- Menu item: TaxTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Sales tax codes profile to manage sales tax reporting codes for sales tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.600.650.100` Sales tax reporting codes — Prerequisite: open the cached Sales tax codes page and perform one profile-supported objective: Sales tax reporting codes. Do not infer continuation beyond captured controls.

#### Create and configure ledger posting group in Dynamics 365 Finance (90.10.200.600.660)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Ledger posting groups
- Menu item: TaxAccountGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Ledger posting groups profile to create and configure ledger posting group in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.600.660.100` Create ledger posting group — Prerequisite: open the cached Ledger posting groups page and perform one profile-supported objective: Create ledger posting group. Do not infer continuation beyond captured controls.
- `90.10.200.600.660.200` Update ledger posting group — Prerequisite: open the cached Ledger posting groups page and perform one profile-supported objective: Update ledger posting group. Do not infer continuation beyond captured controls.
- `90.10.200.600.660.300` View ledger posting group — Prerequisite: open the cached Ledger posting groups page and perform one profile-supported objective: View ledger posting group. Do not infer continuation beyond captured controls.
- `90.10.200.600.660.400` Delete ledger posting group — Prerequisite: open the cached Ledger posting groups page and perform one profile-supported objective: Delete ledger posting group. Do not infer continuation beyond captured controls.

#### Create and configure reverse charge item group in Dynamics 365 Finance (90.10.200.600.670)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Setup > Sales tax > Reverse charge item groups
- Menu item: ReverseChargeItemGroup_W
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Reverse charge item groups profile to create and configure reverse charge item group in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.600.670.100` Update reverse charge item group — Prerequisite: open the cached Reverse charge item groups page and perform one profile-supported objective: Update reverse charge item group. Do not infer continuation beyond captured controls.
- `90.10.200.600.670.200` View reverse charge item group — Prerequisite: open the cached Reverse charge item groups page and perform one profile-supported objective: View reverse charge item group. Do not infer continuation beyond captured controls.

### Manage withholding taxes in Dynamics 365 Finance (90.10.200.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: $mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Managing withholding taxes in Dynamics 365 Finance allows organizations to calculate, report, and remit taxes withheld from payments to vendors, contractors, or employees. The system supports multiple withholding tax types, rates, and jurisdictions, and automates compliance and reporting.

#### Create and configure a withholding tax code in Dynamics 365 Finance (90.10.200.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: $mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the Withholding tax codes page, create a withholding tax code and set its currency and the main account used to post the withheld tax.

Test cases:

- `90.10.200.700.100.100` Create a withholding tax code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.700.100.200` View a withholding tax code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.700.100.300` Delete a withholding tax code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Item withholding tax groups (90.10.200.700.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `90.10.200.700.110.100` Typed Read: Proposed WithholdItemGroups read — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-item-withholding-tax-groups version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Item withholding tax groups in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55686v0 microsoftId: d6689987c55686v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c55686v0 - Tax > Indirect taxes > Withholding tax > Item withholding tax groups ---  # Item withholding tax groups  ## Description  Item withholding tax groups defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure item withholding tax groups when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate item withholding tax groups by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Indirect taxes > Withholding tax > Item withholding tax groups` Menu item: `&mi=Display:TaxWithholdItemGroup_TH`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Approved company, exact item group and exact withholding-code membership. - Approved description and revenue-type values only when requested. - Independently verified Long if TaxWithholdRevenueTable is requested; never cast TaxWithholdRevenueCode to Long. - Separate reviewed localized source binding and public-write contract before transport activation.  ## Exact nonsecret typed contract  ```json { "Name": "WithholdItemGroup", "EntityAotName": "TaxWithholdItemGroupEntity", "RootTableIsGlobal": false, "RootTableId": 18709, "Keys": { "Primary": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdItemGroup": { "Type": "String", "Label": "Item withholding tax group", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdCode": { "Type": "String", "Label": "Withholding tax code", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "Name": { "Type": "String", "Label": "Description", "MaxLength": 60 }, "TaxWithholdRevenueTable": { "Type": "Long", "Label": "Withholding tax revenue type" }, "TaxWithholdRevenueCode": { "Type": "String", "Label": "Withholding tax revenue type", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 } }, "Relationships": {}, "Enums": {}, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "WithholdItemGroups", "aot": "TaxWithholdItemGroupEntity", "companySpecificKey": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ], "status": "Detailed proposed typed Read/Create/conditional Update; disabled. Fresh exact business label/AOT corroborates the candidate, not a verified _TH UI datasource or approved route.", "fields": { "TaxWithholdItemGroup": "Required String10; API create-only and key.", "TaxWithholdCode": "String10; API create-only and key. A code is part of the exact membership identity even though no separate IsRequired flag was returned.", "Name": "String60 Description. Header-versus-member write impact must be reviewed.", "TaxWithholdRevenueCode": "String10; API create-only. It shares a revenue-type label with the Long field but is not that numeric reference.", "TaxWithholdRevenueTable": "Long; no relationship or code-to-Long resolver returned." }, "requiredInputs": [ "Approved company, exact item group and exact withholding-code membership.", "Approved description and revenue-type values only when requested.", "Independently verified Long if TaxWithholdRevenueTable is requested; never cast TaxWithholdRevenueCode to Long.", "Separate reviewed localized source binding and public-write contract before transport activation." ], "read": "Apply common exact-three-key Read. Return the group/code pair, Description and explicitly requested revenue-type fields. Do not treat a group header alone as a unique membership.", "create": "Apply proposedCreate with the exact company/group/code key, requested Name and reviewed optional create-only revenue code. Before dispatch, resolve header creation versus adding a code to an existing group; no deep insert or automatic tax-code creation is inferred.", "update": "Keep the complete group/code key and create-only revenue code unchanged. Propose only requested Name or independently verified revenue Long after their actual header/member write scope is reviewed. Do not silently update all member descriptions or change the code.", "expectedOutcome": "A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement." } ```  ## Operation procedures  ### Proposed WithholdItemGroups read  Operation key: `source:d6689987c55686v0:typed-read`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply common exact-three-key Read. Return the group/code pair, Description and explicitly requested revenue-type fields. Do not treat a group header alone as a unique membership. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdItemGroups create  Operation key: `source:d6689987c55686v0:typed-create`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Apply proposedCreate with the exact company/group/code key, requested Name and reviewed optional create-only revenue code. Before dispatch, resolve header creation versus adding a code to an existing group; no deep insert or automatic tax-code creation is inferred. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdItemGroups update  Operation key: `source:d6689987c55686v0:typed-update`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep the complete group/code key and create-only revenue code unchanged. Propose only requested Name or independently verified revenue Long after their actual header/member write scope is reviewed. Do not silently update all member descriptions or change the code. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Actual localized UI binding/setters/commit remain absent. - Header/member write scope and revenue reference resolver remain unverified. - Current approved canonical owner/L5-L7 remain a separate BPC responsibility.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.  Use the fresh exact identity/key/company/projection contract and field validation in case 90.10.200.700.110.130 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `90.10.200.700.110.110` Prepare: Proposed WithholdItemGroups create — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-item-withholding-tax-groups version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Item withholding tax groups in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55686v0 microsoftId: d6689987c55686v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c55686v0 - Tax > Indirect taxes > Withholding tax > Item withholding tax groups ---  # Item withholding tax groups  ## Description  Item withholding tax groups defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure item withholding tax groups when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate item withholding tax groups by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Indirect taxes > Withholding tax > Item withholding tax groups` Menu item: `&mi=Display:TaxWithholdItemGroup_TH`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Approved company, exact item group and exact withholding-code membership. - Approved description and revenue-type values only when requested. - Independently verified Long if TaxWithholdRevenueTable is requested; never cast TaxWithholdRevenueCode to Long. - Separate reviewed localized source binding and public-write contract before transport activation.  ## Exact nonsecret typed contract  ```json { "Name": "WithholdItemGroup", "EntityAotName": "TaxWithholdItemGroupEntity", "RootTableIsGlobal": false, "RootTableId": 18709, "Keys": { "Primary": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdItemGroup": { "Type": "String", "Label": "Item withholding tax group", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdCode": { "Type": "String", "Label": "Withholding tax code", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "Name": { "Type": "String", "Label": "Description", "MaxLength": 60 }, "TaxWithholdRevenueTable": { "Type": "Long", "Label": "Withholding tax revenue type" }, "TaxWithholdRevenueCode": { "Type": "String", "Label": "Withholding tax revenue type", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 } }, "Relationships": {}, "Enums": {}, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "WithholdItemGroups", "aot": "TaxWithholdItemGroupEntity", "companySpecificKey": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ], "status": "Detailed proposed typed Read/Create/conditional Update; disabled. Fresh exact business label/AOT corroborates the candidate, not a verified _TH UI datasource or approved route.", "fields": { "TaxWithholdItemGroup": "Required String10; API create-only and key.", "TaxWithholdCode": "String10; API create-only and key. A code is part of the exact membership identity even though no separate IsRequired flag was returned.", "Name": "String60 Description. Header-versus-member write impact must be reviewed.", "TaxWithholdRevenueCode": "String10; API create-only. It shares a revenue-type label with the Long field but is not that numeric reference.", "TaxWithholdRevenueTable": "Long; no relationship or code-to-Long resolver returned." }, "requiredInputs": [ "Approved company, exact item group and exact withholding-code membership.", "Approved description and revenue-type values only when requested.", "Independently verified Long if TaxWithholdRevenueTable is requested; never cast TaxWithholdRevenueCode to Long.", "Separate reviewed localized source binding and public-write contract before transport activation." ], "read": "Apply common exact-three-key Read. Return the group/code pair, Description and explicitly requested revenue-type fields. Do not treat a group header alone as a unique membership.", "create": "Apply proposedCreate with the exact company/group/code key, requested Name and reviewed optional create-only revenue code. Before dispatch, resolve header creation versus adding a code to an existing group; no deep insert or automatic tax-code creation is inferred.", "update": "Keep the complete group/code key and create-only revenue code unchanged. Propose only requested Name or independently verified revenue Long after their actual header/member write scope is reviewed. Do not silently update all member descriptions or change the code.", "expectedOutcome": "A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement." } ```  ## Operation procedures  ### Proposed WithholdItemGroups read  Operation key: `source:d6689987c55686v0:typed-read`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply common exact-three-key Read. Return the group/code pair, Description and explicitly requested revenue-type fields. Do not treat a group header alone as a unique membership. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdItemGroups create  Operation key: `source:d6689987c55686v0:typed-create`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Apply proposedCreate with the exact company/group/code key, requested Name and reviewed optional create-only revenue code. Before dispatch, resolve header creation versus adding a code to an existing group; no deep insert or automatic tax-code creation is inferred. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdItemGroups update  Operation key: `source:d6689987c55686v0:typed-update`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep the complete group/code key and create-only revenue code unchanged. Propose only requested Name or independently verified revenue Long after their actual header/member write scope is reviewed. Do not silently update all member descriptions or change the code. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Actual localized UI binding/setters/commit remain absent. - Header/member write scope and revenue reference resolver remain unverified. - Current approved canonical owner/L5-L7 remain a separate BPC responsibility.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.
- `90.10.200.700.110.120` Prepare: Proposed WithholdItemGroups update — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-item-withholding-tax-groups version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Item withholding tax groups in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55686v0 microsoftId: d6689987c55686v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c55686v0 - Tax > Indirect taxes > Withholding tax > Item withholding tax groups ---  # Item withholding tax groups  ## Description  Item withholding tax groups defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure item withholding tax groups when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate item withholding tax groups by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Indirect taxes > Withholding tax > Item withholding tax groups` Menu item: `&mi=Display:TaxWithholdItemGroup_TH`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Approved company, exact item group and exact withholding-code membership. - Approved description and revenue-type values only when requested. - Independently verified Long if TaxWithholdRevenueTable is requested; never cast TaxWithholdRevenueCode to Long. - Separate reviewed localized source binding and public-write contract before transport activation.  ## Exact nonsecret typed contract  ```json { "Name": "WithholdItemGroup", "EntityAotName": "TaxWithholdItemGroupEntity", "RootTableIsGlobal": false, "RootTableId": 18709, "Keys": { "Primary": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdItemGroup": { "Type": "String", "Label": "Item withholding tax group", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdCode": { "Type": "String", "Label": "Withholding tax code", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "Name": { "Type": "String", "Label": "Description", "MaxLength": 60 }, "TaxWithholdRevenueTable": { "Type": "Long", "Label": "Withholding tax revenue type" }, "TaxWithholdRevenueCode": { "Type": "String", "Label": "Withholding tax revenue type", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 } }, "Relationships": {}, "Enums": {}, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "WithholdItemGroups", "aot": "TaxWithholdItemGroupEntity", "companySpecificKey": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ], "status": "Detailed proposed typed Read/Create/conditional Update; disabled. Fresh exact business label/AOT corroborates the candidate, not a verified _TH UI datasource or approved route.", "fields": { "TaxWithholdItemGroup": "Required String10; API create-only and key.", "TaxWithholdCode": "String10; API create-only and key. A code is part of the exact membership identity even though no separate IsRequired flag was returned.", "Name": "String60 Description. Header-versus-member write impact must be reviewed.", "TaxWithholdRevenueCode": "String10; API create-only. It shares a revenue-type label with the Long field but is not that numeric reference.", "TaxWithholdRevenueTable": "Long; no relationship or code-to-Long resolver returned." }, "requiredInputs": [ "Approved company, exact item group and exact withholding-code membership.", "Approved description and revenue-type values only when requested.", "Independently verified Long if TaxWithholdRevenueTable is requested; never cast TaxWithholdRevenueCode to Long.", "Separate reviewed localized source binding and public-write contract before transport activation." ], "read": "Apply common exact-three-key Read. Return the group/code pair, Description and explicitly requested revenue-type fields. Do not treat a group header alone as a unique membership.", "create": "Apply proposedCreate with the exact company/group/code key, requested Name and reviewed optional create-only revenue code. Before dispatch, resolve header creation versus adding a code to an existing group; no deep insert or automatic tax-code creation is inferred.", "update": "Keep the complete group/code key and create-only revenue code unchanged. Propose only requested Name or independently verified revenue Long after their actual header/member write scope is reviewed. Do not silently update all member descriptions or change the code.", "expectedOutcome": "A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement." } ```  ## Operation procedures  ### Proposed WithholdItemGroups read  Operation key: `source:d6689987c55686v0:typed-read`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply common exact-three-key Read. Return the group/code pair, Description and explicitly requested revenue-type fields. Do not treat a group header alone as a unique membership. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdItemGroups create  Operation key: `source:d6689987c55686v0:typed-create`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Apply proposedCreate with the exact company/group/code key, requested Name and reviewed optional create-only revenue code. Before dispatch, resolve header creation versus adding a code to an existing group; no deep insert or automatic tax-code creation is inferred. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdItemGroups update  Operation key: `source:d6689987c55686v0:typed-update`  Expected result: A precisely identified item-group/code membership and an explicit proposed definition change with other memberships preserved. No withholding calculation or settlement. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Keep the complete group/code key and create-only revenue code unchanged. Propose only requested Name or independently verified revenue Long after their actual header/member write scope is reviewed. Do not silently update all member descriptions or change the code. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Actual localized UI binding/setters/commit remain absent. - Header/member write scope and revenue reference resolver remain unverified. - Current approved canonical owner/L5-L7 remain a separate BPC responsibility.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.
- `90.10.200.700.110.130` Validate typed input metadata for WithholdItemGroups — Prepare only explicitly requested values; schema validation does not dispatch a query or a business write.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "WithholdItemGroups", "entityName": "WithholdItemGroup", "aotName": "TaxWithholdItemGroupEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 18709, "observedCompany": "CCUS", "requiredFields": [ "TaxWithholdItemGroup" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdItemGroup": { "Type": "String", "Label": "Item withholding tax group", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdCode": { "Type": "String", "Label": "Withholding tax code", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "TaxWithholdItemGroup", "input": "@TaxWithholdItemGroup", "constraintSource": "fieldContract.fields.TaxWithholdItemGroup.observed" }, { "field": "TaxWithholdCode", "input": "@TaxWithholdCode", "constraintSource": "fieldContract.fields.TaxWithholdCode.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode", "Name", "TaxWithholdRevenueTable", "TaxWithholdRevenueCode" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.TaxWithholdItemGroup AS [TaxWithholdItemGroup], e.TaxWithholdCode AS [TaxWithholdCode], e.Name AS [Name], e.TaxWithholdRevenueTable AS [TaxWithholdRevenueTable], e.TaxWithholdRevenueCode AS [TaxWithholdRevenueCode] FROM WithholdItemGroups e WHERE e.TaxWithholdItemGroup = @TaxWithholdItemGroup AND e.TaxWithholdCode = @TaxWithholdCode", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Approved dataAreaId, TaxWithholdItemGroup and TaxWithholdCode membership identity.", "Requested Name/revenue fields with omission semantics; caller-verified TaxWithholdRevenueTable Long if requested, never converted from revenue code.", "Localized _TH source-to-UI binding; header versus membership write impact; reference resolution and current public-write acceptance." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "TaxWithholdItemGroup" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "TaxWithholdItemGroup", "TaxWithholdCode" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Withholding tax settlement periods (90.10.200.700.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `90.10.200.700.120.100` Typed Read: Proposed WithholdingPeriods read — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-withholding-tax-settlement-periods version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Withholding tax settlement periods in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55693v0 microsoftId: d6689987c55693v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c55693v0 - Tax > Indirect taxes > Withholding tax > Withholding tax settlement periods ---  # Withholding tax settlement periods  ## Description  Withholding tax settlement periods defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure withholding tax settlement periods when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate withholding tax settlement periods by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Indirect taxes > Withholding tax > Withholding tax settlement periods` Menu item: `&mi=Display:TaxWithholdPeriod_TH`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Company, exact settlement period, full typed From/To identity and approved existing authority. - Approved description, explicit interval unit and number of units when relevant. - Approved timezone/date serialization for the entity's DateTime keys; retain exact supplied endpoints without changing inclusive/exclusive interpretation by assumption. - Reviewed header/period-line and localized write contract; a missing authority record is not an excuse to create one automatically.  ## Exact nonsecret typed contract  ```json { "Name": "WithholdingPeriod", "EntityAotName": "TaxWithholdSettlementPeriodEntity", "RootTableIsGlobal": false, "RootTableId": 10836, "Keys": { "Primary": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdPeriod": { "Type": "String", "Label": "Settlement period", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdFromDate": { "Type": "DateTime", "Label": "From date", "IsReadOnly": true, "IsEditableOnCreate": true }, "TaxWithholdToDate": { "Type": "DateTime", "Label": "To date", "IsReadOnly": true, "IsEditableOnCreate": true }, "TaxAuthority": { "Type": "String", "Label": "Authority", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "Name": { "Type": "String", "Label": "Description", "MaxLength": 60 }, "PaymentCode": { "Type": "String", "Label": "Terms of payment", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 100 }, "PeriodUnit": { "Type": "Enum", "Label": "Period interval", "EnumType": "PeriodUnit", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "QtyUnit": { "Type": "Int", "Label": "Number of units" } }, "Relationships": {}, "Enums": { "PeriodUnit": { "Values": { "Day": 0, "Month": 1, "Year": 2, "All": 3 } } }, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "WithholdingPeriods", "aot": "TaxWithholdSettlementPeriodEntity", "companySpecificKey": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ], "status": "Detailed disabled proposed Read/Create/conditional non-key Update for the non-India candidate. Do not bind WithholdPeriods (India), or silently certify this as the exact _TH UI.", "fields": { "TaxWithholdPeriod": "Required String10; API create-only and key.", "TaxWithholdFromDate": "DateTime; API create-only and key.", "TaxWithholdToDate": "DateTime; API create-only and key.", "TaxAuthority": "Required String10; API create-only.", "Name": "String60.", "PaymentCode": "String100; API create-only. Do not borrow the length of another payment-term field.", "PeriodUnit": "PeriodUnit Day0/Month1/Year2/All3.", "QtyUnit": "Int. No accepted default, minimum or interval-generation rule supplied by metadata." }, "requiredInputs": [ "Company, exact settlement period, full typed From/To identity and approved existing authority.", "Approved description, explicit interval unit and number of units when relevant.", "Approved timezone/date serialization for the entity's DateTime keys; retain exact supplied endpoints without changing inclusive/exclusive interpretation by assumption.", "Reviewed header/period-line and localized write contract; a missing authority record is not an excuse to create one automatically." ], "read": "Apply full-four-key Read; return description, authority, payment terms and interval settings separately from the period-line identity. Never drop From/To to select a convenient period.", "create": "Propose exact period/date key with required TaxAuthority and reviewed approved values. Check chronological intent and existing relevant intervals during future authorized use; no interval generation or authority creation from metadata. Header/line insert semantics require review before dispatch.", "update": "Preserve company, period and both dates, TaxAuthority and PaymentCode. Only requested Name/PeriodUnit/QtyUnit are candidates, contingent on actual shared-header impact being established. A date/range/authority change is not a non-key update or automatic Delete/Create.", "expectedOutcome": "The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed." } ```  ## Operation procedures  ### Proposed WithholdingPeriods read  Operation key: `source:d6689987c55693v0:typed-read`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply full-four-key Read; return description, authority, payment terms and interval settings separately from the period-line identity. Never drop From/To to select a convenient period. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdingPeriods create  Operation key: `source:d6689987c55693v0:typed-create`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Propose exact period/date key with required TaxAuthority and reviewed approved values. Check chronological intent and existing relevant intervals during future authorized use; no interval generation or authority creation from metadata. Header/line insert semantics require review before dispatch. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdingPeriods update  Operation key: `source:d6689987c55693v0:typed-update`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Preserve company, period and both dates, TaxAuthority and PaymentCode. Only requested Name/PeriodUnit/QtyUnit are candidates, contingent on actual shared-header impact being established. A date/range/authority change is not a non-key update or automatic Delete/Create. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Actual _TH UI route/control binding remains absent. - Header/line insert/update semantics remain a precise public-write hold. - Canonical ownership and actual L5-L7 are not established by the entity name.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.  Use the fresh exact identity/key/company/projection contract and field validation in case 90.10.200.700.120.130 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `90.10.200.700.120.110` Prepare: Proposed WithholdingPeriods create — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-withholding-tax-settlement-periods version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Withholding tax settlement periods in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55693v0 microsoftId: d6689987c55693v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c55693v0 - Tax > Indirect taxes > Withholding tax > Withholding tax settlement periods ---  # Withholding tax settlement periods  ## Description  Withholding tax settlement periods defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure withholding tax settlement periods when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate withholding tax settlement periods by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Indirect taxes > Withholding tax > Withholding tax settlement periods` Menu item: `&mi=Display:TaxWithholdPeriod_TH`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Company, exact settlement period, full typed From/To identity and approved existing authority. - Approved description, explicit interval unit and number of units when relevant. - Approved timezone/date serialization for the entity's DateTime keys; retain exact supplied endpoints without changing inclusive/exclusive interpretation by assumption. - Reviewed header/period-line and localized write contract; a missing authority record is not an excuse to create one automatically.  ## Exact nonsecret typed contract  ```json { "Name": "WithholdingPeriod", "EntityAotName": "TaxWithholdSettlementPeriodEntity", "RootTableIsGlobal": false, "RootTableId": 10836, "Keys": { "Primary": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdPeriod": { "Type": "String", "Label": "Settlement period", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdFromDate": { "Type": "DateTime", "Label": "From date", "IsReadOnly": true, "IsEditableOnCreate": true }, "TaxWithholdToDate": { "Type": "DateTime", "Label": "To date", "IsReadOnly": true, "IsEditableOnCreate": true }, "TaxAuthority": { "Type": "String", "Label": "Authority", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "Name": { "Type": "String", "Label": "Description", "MaxLength": 60 }, "PaymentCode": { "Type": "String", "Label": "Terms of payment", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 100 }, "PeriodUnit": { "Type": "Enum", "Label": "Period interval", "EnumType": "PeriodUnit", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "QtyUnit": { "Type": "Int", "Label": "Number of units" } }, "Relationships": {}, "Enums": { "PeriodUnit": { "Values": { "Day": 0, "Month": 1, "Year": 2, "All": 3 } } }, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "WithholdingPeriods", "aot": "TaxWithholdSettlementPeriodEntity", "companySpecificKey": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ], "status": "Detailed disabled proposed Read/Create/conditional non-key Update for the non-India candidate. Do not bind WithholdPeriods (India), or silently certify this as the exact _TH UI.", "fields": { "TaxWithholdPeriod": "Required String10; API create-only and key.", "TaxWithholdFromDate": "DateTime; API create-only and key.", "TaxWithholdToDate": "DateTime; API create-only and key.", "TaxAuthority": "Required String10; API create-only.", "Name": "String60.", "PaymentCode": "String100; API create-only. Do not borrow the length of another payment-term field.", "PeriodUnit": "PeriodUnit Day0/Month1/Year2/All3.", "QtyUnit": "Int. No accepted default, minimum or interval-generation rule supplied by metadata." }, "requiredInputs": [ "Company, exact settlement period, full typed From/To identity and approved existing authority.", "Approved description, explicit interval unit and number of units when relevant.", "Approved timezone/date serialization for the entity's DateTime keys; retain exact supplied endpoints without changing inclusive/exclusive interpretation by assumption.", "Reviewed header/period-line and localized write contract; a missing authority record is not an excuse to create one automatically." ], "read": "Apply full-four-key Read; return description, authority, payment terms and interval settings separately from the period-line identity. Never drop From/To to select a convenient period.", "create": "Propose exact period/date key with required TaxAuthority and reviewed approved values. Check chronological intent and existing relevant intervals during future authorized use; no interval generation or authority creation from metadata. Header/line insert semantics require review before dispatch.", "update": "Preserve company, period and both dates, TaxAuthority and PaymentCode. Only requested Name/PeriodUnit/QtyUnit are candidates, contingent on actual shared-header impact being established. A date/range/authority change is not a non-key update or automatic Delete/Create.", "expectedOutcome": "The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed." } ```  ## Operation procedures  ### Proposed WithholdingPeriods read  Operation key: `source:d6689987c55693v0:typed-read`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply full-four-key Read; return description, authority, payment terms and interval settings separately from the period-line identity. Never drop From/To to select a convenient period. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdingPeriods create  Operation key: `source:d6689987c55693v0:typed-create`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Propose exact period/date key with required TaxAuthority and reviewed approved values. Check chronological intent and existing relevant intervals during future authorized use; no interval generation or authority creation from metadata. Header/line insert semantics require review before dispatch. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdingPeriods update  Operation key: `source:d6689987c55693v0:typed-update`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Preserve company, period and both dates, TaxAuthority and PaymentCode. Only requested Name/PeriodUnit/QtyUnit are candidates, contingent on actual shared-header impact being established. A date/range/authority change is not a non-key update or automatic Delete/Create. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Actual _TH UI route/control binding remains absent. - Header/line insert/update semantics remain a precise public-write hold. - Canonical ownership and actual L5-L7 are not established by the entity name.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.
- `90.10.200.700.120.120` Prepare: Proposed WithholdingPeriods update — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-withholding-tax-settlement-periods version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Withholding tax settlement periods in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55693v0 microsoftId: d6689987c55693v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance sourceEnvironment: https://finance.sandbox.operations.dynamics.com sourceProductVersion: 10.0.48 (10.0.2645.111) sourcePlatformVersion: Update72 (7.0.7996.102) sourceVersionObservedAt: '2026-09-30T04:06:30Z' aliases: - d6689987c55693v0 - Tax > Indirect taxes > Withholding tax > Withholding tax settlement periods ---  # Withholding tax settlement periods  ## Description  Withholding tax settlement periods defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure withholding tax settlement periods when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate withholding tax settlement periods by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Execution contract  Menu path: `Tax > Indirect taxes > Withholding tax > Withholding tax settlement periods` Menu item: `&mi=Display:TaxWithholdPeriod_TH`  The accepted catalog Description is empty and remains empty above; no title-fallback business description is substituted. Existing UI-only execution restrictions remain unchanged. The accepted menu was rejected in the bounded CCUS probe; that is not proof of a feature or authentication state. The following separately named typed SOURCE is disabled, not an accepted-menu alias or permission to query, mutate or switch companies. Preserve localization, header/child scope and primary-owner holds. Caller-verified references are explicit future inputs, never parsed codes or authoring-time business-record queries. Metadata flags alone do not prove inherited public transport acceptance.  ## Explicit inputs  - Company, exact settlement period, full typed From/To identity and approved existing authority. - Approved description, explicit interval unit and number of units when relevant. - Approved timezone/date serialization for the entity's DateTime keys; retain exact supplied endpoints without changing inclusive/exclusive interpretation by assumption. - Reviewed header/period-line and localized write contract; a missing authority record is not an excuse to create one automatically.  ## Exact nonsecret typed contract  ```json { "Name": "WithholdingPeriod", "EntityAotName": "TaxWithholdSettlementPeriodEntity", "RootTableIsGlobal": false, "RootTableId": 10836, "Keys": { "Primary": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ] }, "Fields": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdPeriod": { "Type": "String", "Label": "Settlement period", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdFromDate": { "Type": "DateTime", "Label": "From date", "IsReadOnly": true, "IsEditableOnCreate": true }, "TaxWithholdToDate": { "Type": "DateTime", "Label": "To date", "IsReadOnly": true, "IsEditableOnCreate": true }, "TaxAuthority": { "Type": "String", "Label": "Authority", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "Name": { "Type": "String", "Label": "Description", "MaxLength": 60 }, "PaymentCode": { "Type": "String", "Label": "Terms of payment", "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 100 }, "PeriodUnit": { "Type": "Enum", "Label": "Period interval", "EnumType": "PeriodUnit", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "QtyUnit": { "Type": "Int", "Label": "Number of units" } }, "Relationships": {}, "Enums": { "PeriodUnit": { "Values": { "Day": 0, "Month": 1, "Year": 2, "All": 3 } } }, "currentCompany": "CCUS" } ```  ## Scoped proposed definition  ```json { "entitySet": "WithholdingPeriods", "aot": "TaxWithholdSettlementPeriodEntity", "companySpecificKey": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ], "status": "Detailed disabled proposed Read/Create/conditional non-key Update for the non-India candidate. Do not bind WithholdPeriods (India), or silently certify this as the exact _TH UI.", "fields": { "TaxWithholdPeriod": "Required String10; API create-only and key.", "TaxWithholdFromDate": "DateTime; API create-only and key.", "TaxWithholdToDate": "DateTime; API create-only and key.", "TaxAuthority": "Required String10; API create-only.", "Name": "String60.", "PaymentCode": "String100; API create-only. Do not borrow the length of another payment-term field.", "PeriodUnit": "PeriodUnit Day0/Month1/Year2/All3.", "QtyUnit": "Int. No accepted default, minimum or interval-generation rule supplied by metadata." }, "requiredInputs": [ "Company, exact settlement period, full typed From/To identity and approved existing authority.", "Approved description, explicit interval unit and number of units when relevant.", "Approved timezone/date serialization for the entity's DateTime keys; retain exact supplied endpoints without changing inclusive/exclusive interpretation by assumption.", "Reviewed header/period-line and localized write contract; a missing authority record is not an excuse to create one automatically." ], "read": "Apply full-four-key Read; return description, authority, payment terms and interval settings separately from the period-line identity. Never drop From/To to select a convenient period.", "create": "Propose exact period/date key with required TaxAuthority and reviewed approved values. Check chronological intent and existing relevant intervals during future authorized use; no interval generation or authority creation from metadata. Header/line insert semantics require review before dispatch.", "update": "Preserve company, period and both dates, TaxAuthority and PaymentCode. Only requested Name/PeriodUnit/QtyUnit are candidates, contingent on actual shared-header impact being established. A date/range/authority change is not a non-key update or automatic Delete/Create.", "expectedOutcome": "The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed." } ```  ## Operation procedures  ### Proposed WithholdingPeriods read  Operation key: `source:d6689987c55693v0:typed-read`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Keep the accepted localized UI intent and declared execution route unchanged. The typed proposal is separately named and disabled, not an alias for an unavailable menu. - 3. For future separately authorized use, require an explicit operation, caller-approved company and all exact key components. Retrieve exact current metadata first and validate types, length, enum membership and unchanged keys. - 4. Use company context consistently with the dataAreaId key. Filter every key component; a nullable-looking key, blank string, zero or date component cannot silently be omitted. - 5. Return only the requested setup/diagnostic fields and exact identity. Zero results means no exact match, multiple results means unresolved identity; neither authorizes first-row selection, broadening or automatic creation. - 6. Keep read results and proposed changes separate from successful persistence. Do not use a bounded metadata result to claim a business query or write occurred. - 7. Apply full-four-key Read; return description, authority, payment terms and interval settings separately from the period-line identity. Never drop From/To to select a convenient period. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdingPeriods create  Operation key: `source:d6689987c55693v0:typed-create`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Create is proposed only for subjects that have an actual definition-oriented contract below. Require explicit intended identity and approved field values rather than choosing an enum default or copying observed examples. - 3. After future authorization, read the same full key and inspect relevant parent/child scope for conflicts. Existing matching records are not overwritten or duplicated; report the exact conflict. - 4. Use only the declared fields with typed values. API create-only is not proof of a UI setter, and missing IsReadOnly is not a public-write or authorization certificate. - 5. Require the reviewed public-write and source-to-subject binding before enabling dispatch. Future success must be followed by an independent exact-key readback, including unchanged parent/child membership where relevant. - 6. Report uncertainty without blind replay, tax processing, duplicate creation or Delete/recreate. - 7. Propose exact period/date key with required TaxAuthority and reviewed approved values. Check chronological intent and existing relevant intervals during future authorized use; no interval generation or authority creation from metadata. Header/line insert semantics require review before dispatch. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ### Proposed WithholdingPeriods update  Operation key: `source:d6689987c55693v0:typed-update`  Expected result: The intended period/date identity and interval settings are explicit; no overlapping range, other period or settlement is silently changed. This is a disabled proposed-source outcome, not evidence of a performed operation.  - 1. Keep dispatch disabled until this exact localized source binding and operation have separate review and authorization. Captured CCUS and metadata ordinals are not defaults. - 2. Require one exact full-key match, a before snapshot and the explicit requested non-key changes. - 3. Keep all key and API create-only/read-only fields unchanged, including fields that were not marked read-only but are nevertheless declared keys. - 4. Where a field belongs to a shared header or has unclear parent/child write scope, retain that exact public-write hold rather than treating a member-line key as proof of row-local impact. - 5. Only after future authorization and reviewed public contract, update the requested fields and independently read back the unchanged full identity. Preserve unrequested settings, memberships and other periods. - 6. Never replace an identity-changing request with Delete/recreate or execute declarations/settlements to test a setup change. - 7. Preserve company, period and both dates, TaxAuthority and PaymentCode. Only requested Name/PeriodUnit/QtyUnit are candidates, contingent on actual shared-header impact being established. A date/range/authority change is not a non-key update or automatic Delete/Create. - 8. Apply the exact field names, complete key and constraints in the scoped contract above; preserve false, zero, intentionally empty and omitted values distinctly. Never use RootTableId as a reference resolver.  ## Retained source boundaries  - Actual _TH UI route/control binding remains absent. - Header/line insert/update semantics remain a precise public-write hold. - Canonical ownership and actual L5-L7 are not established by the entity name.  No Delete/recreate, tax calculation, settlement, reporting, submission, automatic related-record creation or broad replace is supplied.
- `90.10.200.700.120.130` Validate typed input metadata for WithholdingPeriods — Prepare only explicitly requested values; schema validation does not dispatch a query or a business write.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "WithholdingPeriods", "entityName": "WithholdingPeriod", "aotName": "TaxWithholdSettlementPeriodEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 10836, "observedCompany": "CCUS", "requiredFields": [ "TaxWithholdPeriod", "TaxAuthority" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdPeriod": { "Type": "String", "Label": "Settlement period", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 }, "TaxWithholdFromDate": { "Type": "DateTime", "Label": "From date", "IsReadOnly": true, "IsEditableOnCreate": true }, "TaxWithholdToDate": { "Type": "DateTime", "Label": "To date", "IsReadOnly": true, "IsEditableOnCreate": true } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "TaxWithholdPeriod", "input": "@TaxWithholdPeriod", "constraintSource": "fieldContract.fields.TaxWithholdPeriod.observed" }, { "field": "TaxWithholdFromDate", "input": "@TaxWithholdFromDate", "constraintSource": "fieldContract.fields.TaxWithholdFromDate.observed" }, { "field": "TaxWithholdToDate", "input": "@TaxWithholdToDate", "constraintSource": "fieldContract.fields.TaxWithholdToDate.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate", "TaxAuthority", "Name", "PaymentCode", "PeriodUnit", "QtyUnit" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.TaxWithholdPeriod AS [TaxWithholdPeriod], e.TaxWithholdFromDate AS [TaxWithholdFromDate], e.TaxWithholdToDate AS [TaxWithholdToDate], e.TaxAuthority AS [TaxAuthority], e.Name AS [Name], e.PaymentCode AS [PaymentCode], e.PeriodUnit AS [PeriodUnit], e.QtyUnit AS [QtyUnit] FROM WithholdingPeriods e WHERE e.TaxWithholdPeriod = @TaxWithholdPeriod AND e.TaxWithholdFromDate = @TaxWithholdFromDate AND e.TaxWithholdToDate = @TaxWithholdToDate", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Approved dataAreaId, TaxWithholdPeriod, TaxWithholdFromDate and TaxWithholdToDate.", "Required TaxAuthority; approved PaymentCode and requested Name/PeriodUnit/QtyUnit values; no default interval or date.", "Non-India period source binding and header/line/date-range effects; verified authority/payment references and current public-write acceptance." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "TaxWithholdPeriod", "TaxAuthority" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "TaxWithholdPeriod", "TaxWithholdFromDate", "TaxWithholdToDate" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Tax > Setup > Withholding tax > Withholding tax revenue types (90.10.200.700.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `90.10.200.700.130.100` Typed Read: Read the exact company typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-withholding-tax-revenue-types version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Withholding tax revenue types in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55719v0 microsoftId: d6689987c55719v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance entryVerified: false acceptedDescription: '' configurationKeys: LedgerBasicWithholdingTax countryRegionCodes: TH featureManagementKeys: TaxWithholdingGlobalRevenueToggle ---  # Tax > Setup > Withholding tax > Withholding tax revenue types  ## Description  Withholding tax revenue types defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure withholding tax revenue types when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate withholding tax revenue types by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Source contract scope  This typed SOURCE draft preserves the empty accepted catalog Description; its frontmatter summary describes only the authored source scope. The exact accepted `TaxWithholdRevenueTable_TH` Display menu retains its NoMenu result. Matching AOT and historical country association do not repair that route or authorize UI setters, a public transport, CUD, persistence, feature access or a financial operation. entryVerified=false. Keep `LedgerBasicWithholdingTax`, `TH` and `TaxWithholdingGlobalRevenueToggle` as accepted gates, not enablement proof. No owning process or canonical case is assigned here.  ## Execution contract  Menu path: `Tax > Setup > Withholding tax > Withholding tax revenue types` Menu item: `&mi=Display:TaxWithholdRevenueTable_TH`  ## Exact company typed definition  `WithholdRevenueTypes` / `TaxWithholdRevenueTypesEntity` has COMPANY scope and full primary key ONLY `dataAreaId` + `TaxWithholdRevenueCode`.  | Exact field | Declared LIVE constraints | |---|---| | `dataAreaId` | {"Type": "String", "Label": "Company", "MaxLength": 4} | | `TaxWithholdRevenueCode` | {"Type": "String", "Label": "Withholding tax revenue type", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10} | | `SortingNumber` | {"Type": "Int", "Label": "Sort order", "IsRequired": true} | | `Description` | {"Type": "String", "Label": "Description", "MaxLength": 350} |  `TaxWithholdRevenueCode` is readonly on existing records AND explicitly editable-on-create; neither is an ordinary key Update grant. `SortingNumber` is REQUIRED Int with no evidenced positive-only range or default. `Description` is String350 not marked required; the empty accepted catalog Description is separate and stays empty. Empty declared Relationships/Enums are not proof of no dependencies or reference/authorization resolution. Captured company is observation, never a reusable default.  ### Historical corroboration and explicit schema difference  Official Microsoft/CDM commit `dd21d715e05ebf740a11356c80b5c3b4c38a89c2`, document `1.1.1`, associates this exact AOT with `BackingTable_TaxWithholdRevenueTable_THRelationship` / `TaxWithholdRevenueTable_TH`. It corroborates historical concept-country only, not the mapping of current numeric RootTableId17904, current UI access or runtime certification. Historical CDM `SortingNumber` is nullable STRING, whereas CURRENT LIVE metadata requires INT: retain that difference and use current live required Int. Do not copy historical nullable/string constraints or inject CountryRegionCodes into the live entity schema.  ### Read the exact company typed definition  Operation key: `source:d6689987c55719v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete company/code identity and only its declared bounded projection, or explicitly report a missing, ambiguous or denied identity. No record query or public transport was performed by this source authoring.  - 1. Require explicit caller @company as `dataAreaId` String max4 and @withholdingRevenueCode as `TaxWithholdRevenueCode` String max10. Reject an incomplete key; do not infer company from capture or use a full expected row as a lookup key. - 2. Bind ONLY independently supported `WithholdRevenueTypes` / `TaxWithholdRevenueTypesEntity` read transport under separate authority. Typed evidence and the historical TH association are not a callable API, UI alias or feature-activation grant. - 3. Use the complete exact key with bounded projection ONLY `dataAreaId`, `TaxWithholdRevenueCode`, `SortingNumber`, `Description`, returning at most one exact identity; do not enumerate tax records or treat pagination as exhaustive absence. - 4. Match both returned key fields exactly. Report missing, ambiguous or denied access explicitly; do not substitute a LATAM group/range, another withholding-country concept or generated code. - 5. Interpret `SortingNumber` using the LIVE required Int contract, retaining the historical nullable-string discrepancy in source context. Return literal Description, including empty values, without filling the accepted catalog Description or claiming financial persistence.  ### Prepare omission-aware typed definition inputs  Operation key: `source:d6689987c55719v0:prepare-typed-inputs`  Expected result: Produce a typed SOURCE candidate containing the exact company/code key, caller-supplied required sort integer and only explicitly supplied optional Description, without dispatching it to a UI or write transport.  - 1. Require explicit @company String max4 and @withholdingRevenueCode String max10; retain leading zeros and exact text. Keep the readonly-existing/create-only evidence for the code; do not propose ordinary key Update or code generation. - 2. Require caller @sortingNumber as Int. Preserve zero or negative caller integers unless a separately evidenced policy restricts them; do not invent positive-only bounds, a sequence or a default sort value. - 3. Include @definitionDescription only when explicitly supplied, as String max350. Keep omission distinct from blank, null, false or zero; no silent clearing, default or accepted catalog Description fill is inferred. - 4. Reject unknown fields and incomplete or overlength key inputs explicitly. Preserve the live required Int versus historical nullable STRING difference; do not add CountryRegionCodes, a country selector or a financial-status field. - 5. Retain the candidate for separate owner/reference/route/transport/persistence review. Do not Save/Create/Update/Delete, query tax transactions or vendor accounts, post/pay withholding tax, or change localization/features/company/country.  Use the fresh exact identity/key/company/projection contract and field validation in case 90.10.200.700.130.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `90.10.200.700.130.110` Prepare: Prepare omission-aware typed definition inputs — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-withholding-tax-revenue-types version: 2.0-pilot description: "Use when configuring, maintaining, or verifying Withholding tax revenue types in Finance." metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c55719v0 microsoftId: d6689987c55719v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance entryVerified: false acceptedDescription: '' configurationKeys: LedgerBasicWithholdingTax countryRegionCodes: TH featureManagementKeys: TaxWithholdingGlobalRevenueToggle ---  # Tax > Setup > Withholding tax > Withholding tax revenue types  ## Description  Withholding tax revenue types defines reusable Tax values or rules that users select when completing related setup and business processes. Organizations configure withholding tax revenue types when standardized choices are needed for consistent processing, classification, control, or reporting.  Before configuration, agree the naming convention, ownership, allowed scope, and criteria for creating, changing, or retiring entries. Confirm prerequisite records and localization or feature applicability where relevant. Keep the list concise and unambiguous so users can distinguish active choices and avoid duplicate or obsolete values that fragment reporting or produce inconsistent transaction behavior.  Validate withholding tax revenue types by creating or reviewing a representative entry, reopening it to confirm the saved values, and testing that it can be selected in an appropriate Tax scenario. Confirm that the resulting transaction, document, calculation, inquiry, or report reflects the intended choice without changing production data solely for testing. Review the configuration when policies, organizational structures, regulatory requirements, channels, or downstream processes change.  ## Source contract scope  This typed SOURCE draft preserves the empty accepted catalog Description; its frontmatter summary describes only the authored source scope. The exact accepted `TaxWithholdRevenueTable_TH` Display menu retains its NoMenu result. Matching AOT and historical country association do not repair that route or authorize UI setters, a public transport, CUD, persistence, feature access or a financial operation. entryVerified=false. Keep `LedgerBasicWithholdingTax`, `TH` and `TaxWithholdingGlobalRevenueToggle` as accepted gates, not enablement proof. No owning process or canonical case is assigned here.  ## Execution contract  Menu path: `Tax > Setup > Withholding tax > Withholding tax revenue types` Menu item: `&mi=Display:TaxWithholdRevenueTable_TH`  ## Exact company typed definition  `WithholdRevenueTypes` / `TaxWithholdRevenueTypesEntity` has COMPANY scope and full primary key ONLY `dataAreaId` + `TaxWithholdRevenueCode`.  | Exact field | Declared LIVE constraints | |---|---| | `dataAreaId` | {"Type": "String", "Label": "Company", "MaxLength": 4} | | `TaxWithholdRevenueCode` | {"Type": "String", "Label": "Withholding tax revenue type", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10} | | `SortingNumber` | {"Type": "Int", "Label": "Sort order", "IsRequired": true} | | `Description` | {"Type": "String", "Label": "Description", "MaxLength": 350} |  `TaxWithholdRevenueCode` is readonly on existing records AND explicitly editable-on-create; neither is an ordinary key Update grant. `SortingNumber` is REQUIRED Int with no evidenced positive-only range or default. `Description` is String350 not marked required; the empty accepted catalog Description is separate and stays empty. Empty declared Relationships/Enums are not proof of no dependencies or reference/authorization resolution. Captured company is observation, never a reusable default.  ### Historical corroboration and explicit schema difference  Official Microsoft/CDM commit `dd21d715e05ebf740a11356c80b5c3b4c38a89c2`, document `1.1.1`, associates this exact AOT with `BackingTable_TaxWithholdRevenueTable_THRelationship` / `TaxWithholdRevenueTable_TH`. It corroborates historical concept-country only, not the mapping of current numeric RootTableId17904, current UI access or runtime certification. Historical CDM `SortingNumber` is nullable STRING, whereas CURRENT LIVE metadata requires INT: retain that difference and use current live required Int. Do not copy historical nullable/string constraints or inject CountryRegionCodes into the live entity schema.  ### Read the exact company typed definition  Operation key: `source:d6689987c55719v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete company/code identity and only its declared bounded projection, or explicitly report a missing, ambiguous or denied identity. No record query or public transport was performed by this source authoring.  - 1. Require explicit caller @company as `dataAreaId` String max4 and @withholdingRevenueCode as `TaxWithholdRevenueCode` String max10. Reject an incomplete key; do not infer company from capture or use a full expected row as a lookup key. - 2. Bind ONLY independently supported `WithholdRevenueTypes` / `TaxWithholdRevenueTypesEntity` read transport under separate authority. Typed evidence and the historical TH association are not a callable API, UI alias or feature-activation grant. - 3. Use the complete exact key with bounded projection ONLY `dataAreaId`, `TaxWithholdRevenueCode`, `SortingNumber`, `Description`, returning at most one exact identity; do not enumerate tax records or treat pagination as exhaustive absence. - 4. Match both returned key fields exactly. Report missing, ambiguous or denied access explicitly; do not substitute a LATAM group/range, another withholding-country concept or generated code. - 5. Interpret `SortingNumber` using the LIVE required Int contract, retaining the historical nullable-string discrepancy in source context. Return literal Description, including empty values, without filling the accepted catalog Description or claiming financial persistence.  ### Prepare omission-aware typed definition inputs  Operation key: `source:d6689987c55719v0:prepare-typed-inputs`  Expected result: Produce a typed SOURCE candidate containing the exact company/code key, caller-supplied required sort integer and only explicitly supplied optional Description, without dispatching it to a UI or write transport.  - 1. Require explicit @company String max4 and @withholdingRevenueCode String max10; retain leading zeros and exact text. Keep the readonly-existing/create-only evidence for the code; do not propose ordinary key Update or code generation. - 2. Require caller @sortingNumber as Int. Preserve zero or negative caller integers unless a separately evidenced policy restricts them; do not invent positive-only bounds, a sequence or a default sort value. - 3. Include @definitionDescription only when explicitly supplied, as String max350. Keep omission distinct from blank, null, false or zero; no silent clearing, default or accepted catalog Description fill is inferred. - 4. Reject unknown fields and incomplete or overlength key inputs explicitly. Preserve the live required Int versus historical nullable STRING difference; do not add CountryRegionCodes, a country selector or a financial-status field. - 5. Retain the candidate for separate owner/reference/route/transport/persistence review. Do not Save/Create/Update/Delete, query tax transactions or vendor accounts, post/pay withholding tax, or change localization/features/company/country.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "WithholdRevenueTypes", "entityName": "WithholdRevenueTypes", "aotName": "TaxWithholdRevenueTypesEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 17904, "observedCompany": "CCUS", "requiredFields": [ "TaxWithholdRevenueCode", "SortingNumber" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "TaxWithholdRevenueCode" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "TaxWithholdRevenueCode": { "Type": "String", "Label": "Withholding tax revenue type", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 10 } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "TaxWithholdRevenueCode", "input": "@TaxWithholdRevenueCode", "constraintSource": "fieldContract.fields.TaxWithholdRevenueCode.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "TaxWithholdRevenueCode", "SortingNumber", "Description" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.TaxWithholdRevenueCode AS [TaxWithholdRevenueCode], e.SortingNumber AS [SortingNumber], e.Description AS [Description] FROM WithholdRevenueTypes e WHERE e.TaxWithholdRevenueCode = @TaxWithholdRevenueCode", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Approved dataAreaId and TaxWithholdRevenueCode; SortingNumber required Int, not historical nullable String.", "Requested Description max350 and exact create/update intent.", "Verified localized source binding and current public-write acceptance; no tax processing or code-to-record-ID invention." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "TaxWithholdRevenueCode", "SortingNumber" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "TaxWithholdRevenueCode" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

#### Maintain withholding tax code values (rates/percentages) in Dynamics 365 Finance (90.10.200.700.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: $mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On a withholding tax code, use the Values button to enter the withholding percentage; use Limits to set calculation limits.

Test cases:

- `90.10.200.700.200.100` Add a withholding tax value — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.10.200.700.200.200` Update a withholding tax value — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Manage use taxes in Dynamics 365 Business Central (90.10.200.701)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

### Manage LATAM withholding taxes ledger parameters in Dynamics 365 Finance (90.10.200.702)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters > Withholding tax
- Menu item: &mi=LedgerParametersTaxWithholdTab
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Enable and configure the LATAM withholding tax ledger parameters (General ledger parameters > Withholding tax) that switch on LATAM withholding functionality.

#### Define LATAM withholding tax ledger parameters (90.10.200.702.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters > Withholding tax
- Menu item: &mi=LedgerParametersTaxWithholdTab
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.702.100.100` Enable LATAM withholding functionality — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.702.100.200` Disable LATAM withholding functionality — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

### Manage LATAM withholding taxes in Dynamics 365 Finance (90.10.200.703)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes; Tax > Indirect taxes > Withholding tax > Withholding tax codes > Tax application
- Menu item: $mi=TaxWithholdTable; mi=TaxWithholdTable; mi=TaxWithholdTableLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Define LATAM withholding tax codes: general settings, calculation base, accumulated calculation base, calculation values, document class relations, and tax application.

#### Define withholding tax code general settings (90.10.200.703.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.703.100.100` Add general settings — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.100.200` Edit general settings — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.100.300` Remove general settings — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Define withholding tax calculation base (90.10.200.703.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.703.200.100` Add a withholding tax calculation base record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.200.200` Edit a withholding tax calculation base record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.200.300` Remove a withholding tax calculation base record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Define withholding tax accumulated calculation base (90.10.200.703.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.703.300.100` Add a withholding tax accumulated calculation base record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.300.200` Edit a withholding tax accumulated calculation base record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.300.300` Remove a withholding tax accumulated calculation base record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Define withholding tax calculation values (90.10.200.703.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.703.400.100` Add a withholding tax calculation value record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.400.200` Add a withholding tax calculation value record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.400.300` Add a withholding tax calculation value record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Define withholding tax document class relation (90.10.200.703.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: mi=TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.703.500.100` Add a withholding tax document class relation record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.500.200` Edit a withholding tax document class relation record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Configure the tax application for LATAM withholding codes (90.10.200.703.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes > Tax application
- Menu item: mi=TaxWithholdTableLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.703.600.100` Create a tax application record for a LATAM withholding code — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.600.200` Edit a tax application record for a LATAM withholding code — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.703.600.300` Delete a tax application record for a LATAM withholding code — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Create and configure withholding tax code in Dynamics 365 Finance (90.10.200.703.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Withholding tax codes profile to create and configure withholding tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.703.610.100` Create withholding tax code — Prerequisite: open the cached Withholding tax codes page and perform one profile-supported objective: Create withholding tax code. Do not infer continuation beyond captured controls.
- `90.10.200.703.610.200` Update withholding tax code — Prerequisite: open the cached Withholding tax codes page and perform one profile-supported objective: Update withholding tax code. Do not infer continuation beyond captured controls.
- `90.10.200.703.610.300` View withholding tax code — Prerequisite: open the cached Withholding tax codes page and perform one profile-supported objective: View withholding tax code. Do not infer continuation beyond captured controls.
- `90.10.200.703.610.400` Delete withholding tax code — Prerequisite: open the cached Withholding tax codes page and perform one profile-supported objective: Delete withholding tax code. Do not infer continuation beyond captured controls.

#### Manage values for withholding tax code in Dynamics 365 Finance (90.10.200.703.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Withholding tax codes profile to manage values for withholding tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.703.620.100` Values — Prerequisite: open the cached Withholding tax codes page and perform one profile-supported objective: Values. Do not infer continuation beyond captured controls.

#### Manage limits for withholding tax code in Dynamics 365 Finance (90.10.200.703.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax codes
- Menu item: TaxWithholdTable
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Withholding tax codes profile to manage limits for withholding tax code in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.703.630.100` Limits — Prerequisite: open the cached Withholding tax codes page and perform one profile-supported objective: Limits. Do not infer continuation beyond captured controls.

### Manage LATAM withholding tax groups in Dynamics 365 Finance (90.10.200.704)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax groups
- Menu item: &mi=TaxWithholdGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/set-up-withholding-tax; https://learn.microsoft.com/dynamics365/finance/localizations/japan/apac-jpn-progressive-withholding-tax-calculation; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-stock-card-reports; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-withholding-tax; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme

Configure LATAM withholding tax groups and their legal (jurisdiction) attributes by grouping withholding tax codes.

#### Define withholding tax groups configuration (90.10.200.704.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax groups
- Menu item: &mi=TaxWithholdGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/set-up-withholding-tax; https://learn.microsoft.com/dynamics365/finance/localizations/japan/apac-jpn-progressive-withholding-tax-calculation; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-stock-card-reports; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-withholding-tax; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.704.100.100` Add withholding codes to a withholding tax group — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.704.100.200` Remove withholding codes to a withholding tax group — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Define withholding tax group LATAM legal attributes (90.10.200.704.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax groups
- Menu item: &mi=TaxWithholdGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/set-up-withholding-tax; https://learn.microsoft.com/dynamics365/finance/localizations/japan/apac-jpn-progressive-withholding-tax-calculation; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-stock-card-reports; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-withholding-tax; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.704.200.100` Add a withholding code jurisdiction record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.704.200.200` Remove a withholding code jurisdiction record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.704.200.300` Edit a withholding code jurisdiction record — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

#### Create and configure withholding tax group in Dynamics 365 Finance (90.10.200.704.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax groups
- Menu item: TaxWithholdGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Withholding tax groups profile to create and configure withholding tax group in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.704.610.100` Create withholding tax group — Prerequisite: open the cached Withholding tax groups page and perform one profile-supported objective: Create withholding tax group. Do not infer continuation beyond captured controls.
- `90.10.200.704.610.200` Update withholding tax group — Prerequisite: open the cached Withholding tax groups page and perform one profile-supported objective: Update withholding tax group. Do not infer continuation beyond captured controls.
- `90.10.200.704.610.300` View withholding tax group — Prerequisite: open the cached Withholding tax groups page and perform one profile-supported objective: View withholding tax group. Do not infer continuation beyond captured controls.
- `90.10.200.704.610.400` Delete withholding tax group — Prerequisite: open the cached Withholding tax groups page and perform one profile-supported objective: Delete withholding tax group. Do not infer continuation beyond captured controls.

#### Maintain tax code assignments for withholding tax group in Dynamics 365 Finance (90.10.200.704.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > Withholding tax > Withholding tax groups
- Menu item: TaxWithholdGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Use the cached Withholding tax groups profile to maintain tax code assignments for withholding tax group in Dynamics 365 Finance. Stay within profiled controls and stop at uninspected dialogs or action boundaries.

Test cases:

- `90.10.200.704.620.100` Add tax code assignment — Prerequisite: open the cached Withholding tax groups page and perform one profile-supported objective: Add tax code assignment. Do not infer continuation beyond captured controls.
- `90.10.200.704.620.200` Remove tax code assignment — Prerequisite: open the cached Withholding tax groups page and perform one profile-supported objective: Remove tax code assignment. Do not infer continuation beyond captured controls.

### Manage LATAM set of taxes for withholding base calculation in Dynamics 365 Finance (90.10.200.705)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > LATAM > Set of taxes
- Menu item: &mi=LTMTaxGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Configure the LATAM set of taxes used for the withholding base calculation by adding or removing sales tax codes from a set.

#### Configure LATAM set of taxes for withholding base calculation (90.10.200.705.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Indirect taxes > LATAM > Set of taxes
- Menu item: &mi=LTMTaxGroup
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-withholding-taxes-overview

This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

Test cases:

- `90.10.200.705.100.100` Add sales tax codes to a set — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.
- `90.10.200.705.100.200` Remove sales tax codes from a set — This process manages tax withholdings in compliance with LATAM regulations by enabling the calculation and application of amounts deducted from vendor payments or collected from customers. It supports different tax types (such as income tax, VAT, or local taxes) to ensure accurate and compliant financial transactions.

### Manage LATAM tax ID types in Dynamics 365 Finance (90.10.200.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Tax ID type; Organization administration > Setup > LATAM  > Tax ID type > Tax application
- Menu item: $mi=LTMFiscalRegister; $mi=LTMFiscalRegisterLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Enter valid tax ID types per country/region and their tax application to identify the entities (customers, vendors, contacts, banks, employees) the company operates with.

#### Configure LATAM tax ID types (90.10.200.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Tax ID type
- Menu item: $mi=LTMFiscalRegister
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-id-type

Enter valid tax ID types in each country/region and identify the entities that the company operates with. These entities can include customers, vendors, contacts, banks, and employees.

Test cases:

- `90.10.200.800.100.100` Create a LATAM tax ID type — Enter valid tax ID types in each country/region and identify the entities that the company operates with. These entities can include customers, vendors, contacts, banks, and employees.
- `90.10.200.800.100.200` Edit a LATAM tax ID type — Enter valid tax ID types in each country/region and identify the entities that the company operates with. These entities can include customers, vendors, contacts, banks, and employees.
- `90.10.200.800.100.300` Delete a LATAM tax ID type — Enter valid tax ID types in each country/region and identify the entities that the company operates with. These entities can include customers, vendors, contacts, banks, and employees.

#### Configure the tax application for LATAM tax ID types (90.10.200.800.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Tax ID type > Tax application
- Menu item: $mi=LTMFiscalRegisterLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-id-type

Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax ID types

Test cases:

- `90.10.200.800.200.100` Create a tax application record for a LATAM tax ID type — Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax ID types
- `90.10.200.800.200.200` Edit a tax application record for a LATAM tax ID type — Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax ID types
- `90.10.200.800.200.300` Delete a tax application record for a LATAM tax ID type — Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax ID types

### Manage tax payer types in Dynamics 365 Finance (90.10.200.850)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup; Organization administration > Setup > LATAM  > Taxpayer type; Organization administration > Setup > LATAM  > Taxpayer type > Tax application
- Menu item: $mi=LogisticsAddressFormat; $mi=LTMTaxPayerType; $mi=LTMTaxPayerTypeLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Set up LATAM tax payer types, their relation to tax ID types and document class letters, and their tax application.

#### Configure LATAM tax payer types (90.10.200.850.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Taxpayer type
- Menu item: $mi=LTMTaxPayerType
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-taxpayer-type

Set up the types of tax-responsible entities that the company operates with. These entities can include customers, vendors, employees, and even the company itself

Test cases:

- `90.10.200.850.100.100` Create a LATAM tax payer type — Set up the types of tax-responsible entities that the company operates with. These entities can include customers, vendors, employees, and even the company itself
- `90.10.200.850.100.200` Edit a LATAM tax payer type — Set up the types of tax-responsible entities that the company operates with. These entities can include customers, vendors, employees, and even the company itself
- `90.10.200.850.100.300` Delete a LATAM tax payer type — Set up the types of tax-responsible entities that the company operates with. These entities can include customers, vendors, employees, and even the company itself

#### Configure tax payers type and tax ID types relation for LATAM (90.10.200.850.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Taxpayer type
- Menu item: $mi=LTMTaxPayerType
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-taxpayer-type

Relate tax payer type records with existing LATAM Tax ID types

Test cases:

- `90.10.200.850.200.100` Add a tax ID type record to a tax payer type — Relate tax payer type records with existing LATAM Tax ID types
- `90.10.200.850.200.200` Remove a tax ID type record to a tax payer type — Relate tax payer type records with existing LATAM Tax ID types

#### Configure tax payer types and document class letters relation for LATAM (90.10.200.850.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Taxpayer type
- Menu item: $mi=LTMTaxPayerType
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-taxpayer-type

Relate tax payer type records with existing LATAM document class letters

Test cases:

- `90.10.200.850.300.100` Add a document class letter record to a tax payer type — Relate tax payer type records with existing LATAM document class letters
- `90.10.200.850.300.200` Remove a document class letter record to a tax payer type — Relate tax payer type records with existing LATAM document class letters

#### Configure the tax application for LATAM tax payer types (90.10.200.850.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup; Organization administration > Setup > LATAM  > Taxpayer type > Tax application
- Menu item: $mi=LogisticsAddressFormat; $mi=LTMTaxPayerTypeLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-taxpayer-type

Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax payer types

Test cases:

- `90.10.200.850.400.100` Create a tax application record for a LATAM tax payer type — Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax payer types
- `90.10.200.850.400.200` Edit a tax application record for a LATAM tax payer type — Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax payer types
- `90.10.200.850.400.300` Delete a tax application record for a LATAM tax payer type — Use the Tax application option to add the fiscal codification that's provided by the fiscal authorities for tax payer types

### Manage country/regions fiscal information in Dynamics 365 Finance (90.10.200.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > Country/region > LATAM > Country per Taxpayer type identification; Organization administration > Global address book > Addresses > Address setup > Country/region > LATAM > LATAM
- Menu item: $mi=LogisticsAddressFormatTabPageCountryLTMCountryMenuButtonLTMAddressCountryRegionTaxPay; $mi=LogisticsAddressFormatTabPageCountryLTMCountryMenuButtonLTMCountryExtension
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Set up LATAM country/region fiscal information: allowed country/region document types and country-per-taxpayer-type identification through the LATAM address configuration.

#### Configure allowed country/regions document types (90.10.200.900.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > Country/region > LATAM > LATAM
- Menu item: $mi=LogisticsAddressFormatTabPageCountryLTMCountryMenuButtonLTMAddressCountryRegionTaxPay
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.

Test cases:

- `90.10.200.900.100.100` Add an allowed country/region document type — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.
- `90.10.200.900.100.200` Remove an allowed country/region document type — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.

#### Manage country per Taxpayer type identification (90.10.200.900.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > Country/region > LATAM > Country per Taxpayer type identification
- Menu item: $mi=LogisticsAddressFormatTabPageCountryLTMCountryMenuButtonLTMAddressCountryRegionTaxPay
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.

Test cases:

- `90.10.200.900.200.100` Add a country per Taxpayer type identification record — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.
- `90.10.200.900.200.200` Edit a country per Taxpayer type identification record — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.
- `90.10.200.900.200.300` Remove a country per Taxpayer type identification record — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.

### Manage states fiscal information in Dynamics 365 Finance (90.10.200.950)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > State/province > LATAM > LATAM
- Menu item: $mi=LogisticsAddressFormatTabPageStateLTMStateMenuButtonLTMStateExtension
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Set up LATAM state/province fiscal information: allowed state document types through the LATAM address configuration.

#### Manage allowed state document types (90.10.200.950.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > State/province > LATAM > LATAM
- Menu item: $mi=LogisticsAddressFormatTabPageStateLTMStateMenuButtonLTMStateExtension
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.

Test cases:

- `90.10.200.950.100.100` Add an allowed state document type — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.
- `90.10.200.950.100.200` Edit an allowed state document type — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.
- `90.10.200.950.100.300` Remove an allowed state document type — Set up tax identification IDs for Latin American countries and regions in Dynamics 365 Finance by associating taxpayer identifiers with countries and states through the LATAM address configuration.

### Manage concept and note parameters for master records in Dynamics 365 Finance (90.10.200.990)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Concepts and Notes
- Menu item: &mi=LTMParametersConceptsAndLabelsTPageLTM
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Define the LATAM localization concept and note parameters for master records that establish a consistent baseline before specific localization setup.

#### Set concept and notes parameters for master records (90.10.200.990.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > LATAM parameters > Concepts and Notes
- Menu item: &mi=LTMParametersConceptsAndLabelsTPageLTM
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters

This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

Test cases:

- `90.10.200.990.100.100` Add a concept and note parameter for master records — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.
- `90.10.200.990.100.200` Edit a concept and note parameter for master records — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

## Define fiscal document policies (90.10.300.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Record to report

Configure the LATAM (Iberoamerica) fiscal document framework: document class letters, electronic document references, sales point prefixes, fields master lists, document class types and document classes, sales point relations and document class sales points, predefined sales points per user, tax application IDs, and LATAM parameters that govern fiscal document issuance and compliance. Process type: Setup. LATAM localization; country-gated.

### Manage document class letters in Dynamics 365 Finance (90.10.300.050)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Document class letter
- Menu item: $mi=LTMDocumentClassificationLetter
- Functional area: Functional areas > Information technology > Applications > System administration

Create the letter codes that are part of the fiscal documents configuration. Use these codes in transactions with third parties.

#### Create and configure LATAM document class letters in Dynamics 365 Finance (90.10.300.050.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Document class letter
- Menu item: $mi=LTMDocumentClassificationLetter
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-letter

On the Document class letter page, create and maintain the LATAM document class letter codes used on fiscal documents.

Test cases:

- `90.10.300.050.010.100` Create a document class letter — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.050.010.200` View a document class letter — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.050.010.300` Delete a LATAM document class letter — Create the letter codes that are part of the fiscal documents configuration. Use these codes in transactions with third parties.

#### Configure LATAM document class letters (90.10.300.050.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Document class letter
- Menu item: $mi=LTMDocumentClassificationLetter
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-letter">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-letter</a> </div>

Test cases:

- `90.10.300.050.100.100` Create a LATAM document class letter — Create the letter codes that are part of the fiscal documents configuration. Use these codes in transactions with third parties.
- `90.10.300.050.100.200` Edit a LATAM document class letter — Create the letter codes that are part of the fiscal documents configuration. Use these codes in transactions with third parties.
- `90.10.300.050.100.300` Delete a LATAM document class letter — Create the letter codes that are part of the fiscal documents configuration. Use these codes in transactions with third parties.

### Manage electronic document references in Dynamics 365 Finance (90.10.300.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Electronic documents references
- Menu item: $mi=LTMReferences_CL
- Functional area: Functional areas > Information technology > Applications > System administration

Configure electronic document references in Dynamics 365 Finance to establish fiscal relationships between documents for Latin American tax compliance.

#### Configure electronic document references in Dynamics 365 Finance (90.10.300.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Electronic documents references
- Menu item: $mi=LTMReferences_CL
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-electronic-doc-references

On the Electronic documents references page, create and maintain the fiscal references that relate electronic documents for LATAM compliance.

Test cases:

- `90.10.300.100.010.100` Create a electronic document reference — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.100.010.200` View a electronic document reference — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.100.010.300` Add the electronic document reference configuration — Configure electronic document references in Dynamics 365 Finance to establish fiscal relationships between documents for Latin American tax compliance.
- `90.10.300.100.010.400` Edit the electronic document reference configuration — Configure electronic document references in Dynamics 365 Finance to establish fiscal relationships between documents for Latin American tax compliance.

#### Configure electronic document references (90.10.300.100.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Electronic documents references
- Menu item: $mi=LTMReferences_CL
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-electronic-doc-references">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-electronic-doc-references</a> </div>

Test cases:

- `90.10.300.100.100.010` Add the electronic document reference configuration — Configure electronic document references in Dynamics 365 Finance to establish fiscal relationships between documents for Latin American tax compliance.
- `90.10.300.100.100.020` Edit the electronic document reference configuration — Configure electronic document references in Dynamics 365 Finance to establish fiscal relationships between documents for Latin American tax compliance.

### Manage sales point prefixes in Dynamics 365 Finance (90.10.300.150)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Sales point prefix; Organization administration > Setup > LATAM  > Sales point prefix > Tax application
- Menu item: $mi=LTMSalesPoint; $mi=LTMSalesPointLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.

#### Configure sales point prefixes in Dynamics 365 Finance (90.10.300.150.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Sales point prefix
- Menu item: $mi=LTMSalesPoint
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-sales-point-prefixes

On the Sales point prefix page, create and maintain the sales point prefixes required by fiscal authorities for legal and treasury documents.

Test cases:

- `90.10.300.150.010.100` Create a sales point prefix — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.150.010.200` View a sales point prefix — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.150.010.300` Remove a sales point prefix — You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.

#### Configure sales point prefixes (90.10.300.150.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Sales point prefix
- Menu item: $mi=LTMSalesPoint
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-sales-point-prefixes">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-sales-point-prefixes</a> </div>

Test cases:

- `90.10.300.150.100.100` Create a sales point prefix — You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.
- `90.10.300.150.100.200` Edit a sales point prefix — You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.
- `90.10.300.150.100.300` Remove a sales point prefix — You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.

#### Configure the tax application for sales point prefixes (90.10.300.150.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Sales point prefix > Tax application
- Menu item: $mi=LTMSalesPointLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-sales-point-prefixes

Test cases:

- `90.10.300.150.200.100` Create a tax application record for a sales point prefix — You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.
- `90.10.300.150.200.200` Edit a tax application record for a sales point prefix — You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.
- `90.10.300.150.200.300` Delete a tax application record for a sales point prefix — You can configure the sales point prefixes that some fiscal authorities require for legal documents, treasury documents, and checkbooks.

### Manage sales point prefixes with Invoicing 365 in Dynamics 365 Finance (90.10.300.151)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Sales point prefix
- Menu item: $mi=LTMSalesPoint
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Accounting > Organization structure
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### Manage Invoicing 365 for sales points (90.10.300.151.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM  > Sales point prefix
- Menu item: $mi=LTMSalesPoint
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Finance > Accounting > Organization structure
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `90.10.300.151.100.100` Enable Invoicing 365 for a sales point — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.
- `90.10.300.151.100.200` Disable Invoicing 365 for a sales point — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

### Manage fields master lists in Dynamics 365 Finance (90.10.300.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Fields master list; Organization administration > Setup > LATAM > Fields master list > Tax application
- Menu item: $mi=LTMFieldList; $mi=LTMFieldListLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.

#### Configure field master lists in Dynamics 365 Finance (90.10.300.200.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Fields master list
- Menu item: $mi=LTMFieldList
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-field-master-lists

On the Fields master list page, create and maintain the LATAM reference lists that provide country-specific information on transactions.

Test cases:

- `90.10.300.200.010.100` Create a field master list — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.200.010.200` View a field master list — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.200.010.300` Remove a field master list record — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.

#### Configure field master lists (90.10.300.200.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Fields master list
- Menu item: $mi=LTMFieldList
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-field-master-lists">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-field-master-lists</a> </div>

Test cases:

- `90.10.300.200.100.100` Create a field master list record — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.
- `90.10.300.200.100.200` Edit a field master list record — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.
- `90.10.300.200.100.300` Remove a field master list record — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.

#### Configure field master lists values (90.10.300.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Fields master list
- Menu item: $mi=LTMFieldList
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-field-master-lists

Test cases:

- `90.10.300.200.200.100` Create a value in a field master list record — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.
- `90.10.300.200.200.200` Edit a value in a field master list record — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.
- `90.10.300.200.200.300` Remove a value from a field master list record — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.

#### Configure the tax application for master lists values (90.10.300.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Fields master list > Tax application
- Menu item: $mi=LTMFieldListLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-field-master-lists

Test cases:

- `90.10.300.200.300.100` Create a tax application record for a field master list value — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.
- `90.10.300.200.300.200` Edit a tax application record for a field master list value — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.
- `90.10.300.200.300.300` Delete a tax application record for a field master list value — Create and manage LATAM reference lists in Dynamics 365 Finance to provide required country-specific information on transactions such as invoices, packing slips, and journals.

### Manage document class types in Dynamics 365 Finance (90.10.300.250)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point; Organization administration > Setup > LATAM > Document class sales point > Tax application
- Menu item: $mi=LTMDocumentClassificationType
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

You can configure the different types of document classes that your company uses.

#### Configure document class types in Dynamics 365 Finance (90.10.300.250.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point
- Menu item: $mi=LTMDocumentClassificationType
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-type

On the Document class type page, create and maintain the types of document classes that the company uses.

Test cases:

- `90.10.300.250.010.100` Create a document class type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.250.010.200` View a document class type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.250.010.300` Delete a document class type — You can configure the different types of document classes that your company uses.

#### Configure document class types (90.10.300.250.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point
- Menu item: $mi=LTMDocumentClassificationType
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-type">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-type</a> </div>

Test cases:

- `90.10.300.250.100.100` Create a document class type — You can configure the different types of document classes that your company uses.
- `90.10.300.250.100.200` Edit a document class type — You can configure the different types of document classes that your company uses.
- `90.10.300.250.100.300` Delete a document class type — You can configure the different types of document classes that your company uses.

#### Configure the tax application for LATAM document class types (90.10.300.250.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point > Tax application
- Menu item: $mi=LTMDocumentClassificationType
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-type

Test cases:

- `90.10.300.250.200.100` Create a tax application record for a document class type — You can configure the different types of document classes that your company uses.
- `90.10.300.250.200.200` Edit a tax application record for a document class type — You can configure the different types of document classes that your company uses.
- `90.10.300.250.200.300` Delete a tax application record for a document class type — You can configure the different types of document classes that your company uses.

### Manage document classes in Dynamics 365 Finance (90.10.300.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class; Organization administration > Setup > LATAM > Document class > Tax application
- Menu item: $mi=LTMDocumentClassification; $mi=LTMDocumentClassificationLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure document classes in Dynamics 365 Finance (90.10.300.300.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

On the Document class page, create and maintain the document classes (invoices, credit notes, debit notes) used to register transactions with third parties.

Test cases:

- `90.10.300.300.010.100` Create a document class — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.300.010.200` View a document class — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.300.010.300` Delete a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure payment media types for document classes in Dynamics 365 Finance (90.10.300.300.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

Test cases:

- `90.10.300.300.020.100` Add a payment media type configuration for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.020.200` Edit a payment media type configuration for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure document classes (90.10.300.300.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class</a> </div>

Test cases:

- `90.10.300.300.100.100` Create a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.100.200` Edit a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.100.300` Delete a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure payment media type for document classes (90.10.300.300.200)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class</a> </div>

Test cases:

- `90.10.300.300.200.010` Edit a payment media type configuration for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.200.100` Add a payment media type configuration for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure bank accounts for document classes (90.10.300.300.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

Test cases:

- `90.10.300.300.300.100` Add a bank account to a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.300.200` Remove a bank account from a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure allowed journal names for document classes (90.10.300.300.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

Test cases:

- `90.10.300.300.400.100` Add a journal name record for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.400.200` Remove a journal name record for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure document classes aditional data (90.10.300.300.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

Test cases:

- `90.10.300.300.500.100` Configure aditional data for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.500.200` Edit aditional data for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure document classes mask (90.10.300.300.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

Test cases:

- `90.10.300.300.600.100` Configure a document class mask — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.600.200` Edit a document class mask — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure document classes dimensions (90.10.300.300.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class
- Menu item: $mi=LTMDocumentClassification
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

Test cases:

- `90.10.300.300.700.100` Add dimensions to a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.700.200` Edit dimensions to a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.700.300` Remove dimensions to a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

#### Configure the tax application for LATAM document classes (90.10.300.300.800)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class > Tax application
- Menu item: $mi=LTMDocumentClassificationLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class

Test cases:

- `90.10.300.300.800.100` Create a tax application record for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.800.200` Edit a tax application record for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.
- `90.10.300.300.800.300` Delete a tax application record for a document class — You can create the different documents that a company uses to register transactions with third parties. Documents can include invoices, credit notes, and debit notes.

### Manage document class sales point relations for sales documents and remissions in Dynamics 365 Finance (90.10.300.350)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Sales point relation - Sales document and remission
- Menu item: $mi=LTMInvRemSalesPointIdRel
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

You can select the packing slip documents that are used with a sales document by linking sales points when you invoice a product sale. The sales points will then be assigned to the invoice in the transaction.

#### Configure sales point relations for sales documents and remissions in Dynamics 365 Finance (90.10.300.350.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Sales point relation - Sales document and remission
- Menu item: $mi=LTMInvRemSalesPointIdRel
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set

On the Sales point relation - Sales document and remission page, create and maintain the links between sales points for sales documents and remissions.

Test cases:

- `90.10.300.350.010.100` Create a sales point relation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.350.010.200` View a sales point relation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.

#### Configure sales point relation for sales documents and remissions (90.10.300.350.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Sales point relation - Sales document and remission
- Menu item: $mi=LTMInvRemSalesPointIdRel
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set</a> </div>

Test cases:

- `90.10.300.350.100.100` Add a sales point relation for sales documents and remissions — You can select the packing slip documents that are used with a sales document by linking sales points when you invoice a product sale. The sales points will then be assigned to the invoice in the transaction.
- `90.10.300.350.100.200` Delete a sales point relation for sales documents and remissions — You can select the packing slip documents that are used with a sales document by linking sales points when you invoice a product sale. The sales points will then be assigned to the invoice in the transaction.

### Manage document class sales points in Dynamics 365 Finance (90.10.300.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point; Organization administration > Setup > LATAM > Document class sales point > Sales CA
- Menu item: $mi=LTMDocumentClassificationSalesPoint; $mi=LTMDocumentClassificationSalesPointLTMSalesCAI
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

On the Document class sales point page, you can add a configuration that has a sales point, account type, and sequence number to any document class.

#### Configure document class sales points in Dynamics 365 Finance (90.10.300.400.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point
- Menu item: $mi=LTMDocumentClassificationSalesPoint
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-sales-point

On the Document class sales point page, create and maintain the sales point, account type, and sequence number configuration for a document class.

Test cases:

- `90.10.300.400.010.100` Create a document class sales point — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.400.010.200` View a document class sales point — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.400.010.300` Delete a document class sales point — On the Document class sales point page, you can add a configuration that has a sales point, account type, and sequence number to any document class.

#### Configure document classes sales point (90.10.300.400.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point
- Menu item: $mi=LTMDocumentClassificationSalesPoint
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-sales-point">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-sales-point</a> </div>

Test cases:

- `90.10.300.400.100.100` Create a document class sales point — On the Document class sales point page, you can add a configuration that has a sales point, account type, and sequence number to any document class.
- `90.10.300.400.100.200` Edit a document class sales point — On the Document class sales point page, you can add a configuration that has a sales point, account type, and sequence number to any document class.
- `90.10.300.400.100.300` Delete a document class sales point — On the Document class sales point page, you can add a configuration that has a sales point, account type, and sequence number to any document class.

#### Configure document classes sales point authorization code (90.10.300.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Document class sales point > Sales CA
- Menu item: $mi=LTMDocumentClassificationSalesPointLTMSalesCAI
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-document-class-sales-point

Test cases:

- `90.10.300.400.200.100` Create a document class sales point — On the Document class sales point page, you can add a configuration that has a sales point, account type, and sequence number to any document class.
- `90.10.300.400.200.200` Edit a document class sales point — On the Document class sales point page, you can add a configuration that has a sales point, account type, and sequence number to any document class.

### Manage predefined sales point per user in Dynamics 365 Finance (90.10.300.450)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > User’s sales point set up
- Menu item: $mi=LTMSalesPointUser
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

This feature ensures that when a user posts a document with LATAM information and has multiple sales points available, the form selects the sales point assigned to the user by default.

#### Configure a predefined sales point per user in Dynamics 365 Finance (90.10.300.450.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > User’s sales point set up
- Menu item: $mi=LTMSalesPointUser
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-user-sales-point-setup

On the User’s sales point set up page, assign a default (predefined) sales point to a user for posting LATAM documents.

Test cases:

- `90.10.300.450.010.100` Create a predefined sales point per user — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.450.010.200` View a predefined sales point per user — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.

#### Configure predefined sales point per user in Dynamics 365 finance (90.10.300.450.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > User’s sales point set up
- Menu item: $mi=LTMSalesPointUser
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-user-sales-point-setup">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-user-sales-point-setup</a> </div>

Test cases:

- `90.10.300.450.100.100` Add a predefined sales point to a user — This feature ensures that when a user posts a document with LATAM information and has multiple sales points available, the form selects the sales point assigned to the user by default.
- `90.10.300.450.100.200` Edit a predefined sales point to a user — This feature ensures that when a user posts a document with LATAM information and has multiple sales points available, the form selects the sales point assigned to the user by default.

### Manage tax application IDs in Dynamics 365 Finance (90.10.300.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Tax application
- Menu item: $mi=LTMTaxApplication
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

#### Configure tax application IDs in Dynamics 365 Finance (90.10.300.500.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Tax application
- Menu item: $mi=LTMTaxApplication
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application

On the Tax application page, register and maintain the fiscal codes (tax application IDs) that identify finance entities on required fiscal reports.

Test cases:

- `90.10.300.500.010.100` Create a tax application ID — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.500.010.200` View a tax application ID — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.

#### Configure tax application Ids (90.10.300.500.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > Tax application
- Menu item: $mi=LTMTaxApplication
- Functional area: Business process catalog > Record to report
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application</a> </div>

Test cases:

- `90.10.300.500.100.100` Create a tax application ID — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `90.10.300.500.100.200` Edit a tax application ID — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

### Manage LATAM parameters for fiscal document policies in Dynamics 365 Finance (90.10.300.550)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > LATAM parameters
- Menu item: &mi=LTMParameters
- Functional area: Functional areas > Finance > Accounting > Accounting

This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

#### Configure LATAM general parameters in Dynamics 365 Finance (90.10.300.550.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > LATAM parameters
- Menu item: &mi=LTMParameters
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters

On the LATAM parameters page, define the general LATAM localization parameters that establish the baseline for fiscal document configuration.

Test cases:

- `90.10.300.550.010.100` Create a LATAM parameter — Test type: Create. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.
- `90.10.300.550.010.110` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-latam-parameters version: 2.0-typed-source description: Use for exact LTMParameters definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c132738v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c132738v0 ---  # Organization administration > Setup > LATAM > LATAM parameters  ## Description  LATAM parameters provide a centralized configuration surface for Latin America localization behavior in Organization administration. Localization and finance administrators use the page to coordinate regional defaults that apply to the installed country or region functionality. Because the packet does not identify the visible parameter groups, the setup should be approached as a governed localization boundary rather than as evidence for any particular tax, fiscal document, or reporting rule.  Confirm the legal entities, countries or regions, enabled localization components, regulatory owners, and effective dates before changing values. Review the page with local finance and compliance specialists, document every approved decision, and validate representative regional transactions and statutory outputs in a nonproduction environment. Reassess the configuration after regulatory updates or application releases.  Questions to ask include which jurisdictions and business documents are in scope, who interprets regulatory changes, and how regional exceptions are tested. Listen for indicators such as multiple LATAM countries, different legal-entity obligations, manual statutory workarounds, localization updates, or parameters copied between jurisdictions without legal review.  ## Execution contract  Menu path: `Organization administration > Setup > LATAM > LATAM parameters` Menu item: `&mi=LTMParameters`  ## Typed entity source alternative  Exact discovered entity set `LTMParameters` / AOT `LTMParametersEntity`. Accepted catalog menu `&mi=LTMParameters` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Finance`  This root is company-specific. Require explicit `@companyId` matching key `dataAreaId` (String maximum4), plus every other key below. For a future reviewed single-company SQL route bind the same companyId and do not project dataAreaId; no cross-company query is authorized. An absent company or key is not CCUS, an empty string, zero or first-row selection.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `dataAreaId` / `@dataAreaId` | Type="String"; MaxLength=4 | complete primary key | | `ConfigInitialized` / `@ConfigInitialized` | Type="Enum"; EnumType="NoYes"; EnumNamespace="Microsoft.Dynamics.DataEntities" | complete primary key |  ### Review one exact typed definition  Operation key: `source:d6689987c132738v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `dataAreaId`, `ConfigInitialized`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `LTMParameters` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `ConfigInitialized`, `DocumentTypePrefixLength`, `DocumentLetterPrefixLength`, `SetDimThirdParty`, `DimThirdParty`, `BankCreditMandatory`, `LedgerCreditMandatory` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. This is independent exact accepted LATAM132738 metadata, not CXML parameters. SG31 untyped &mi=LTMParameters search did NOT establish an accessible Display alias; retain that UI-entry hold. - 2. Require explicit company dataAreaId<=4 AND exact ConfigInitialized NoYes0/1 for the composite primary key. Do not first-row select, initialize a missing singleton, change/rekey ConfigInitialized or treat its feature flag as a normal update. - 3. Keep DocumentTypePrefixLength and DocumentLetterPrefixLength as distinct Int values with unspecified ranges. Keep all original labels/IDs, including BankCreditMandatory labeled Ledger credit mandatory and LedgerCreditMandatory labeled Bank credit mandatory; do not silently swap/correct them. - 4. SetDimThirdParty and DimThirdParty declare EnumType boolean but no boolean enum values were returned. Preserve raw metadata and report missing domain; do not coerce NoYes values, true/false or0/1 into an assumed contract. - 5. Other NoYes values are explicitly0/1; all exact field constraints remain in the full metadata envelope. No localization, tax, journal, IBAN-validation or financial-policy change was performed.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c132738v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Prepare only the complete typed key and requested comparison/input map above, preserving all create-only identity evidence. - 2. Separate any company singleton, allocated internal ID, packed query or XML/reference content from ordinary assignments; do not synthesize creation or initialization semantics. - 3. Resolve the named essential dependencies below before proposing a mutation route. This input worksheet does not remove any separately grounded existing Create, nor advertise a new generic Create/Update/Delete action.  ## Typed source continuation constraints  UI route, keyed initialization/feature semantics, missing boolean domain and separate public writer review remain unresolved.  Use the fresh exact identity/key/company/projection contract and field validation in case 90.10.300.550.010.120 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `90.10.300.550.010.120` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-latam-parameters version: 2.0-typed-source description: Use for exact LTMParameters definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c132738v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c132738v0 ---  # Organization administration > Setup > LATAM > LATAM parameters  ## Description  LATAM parameters provide a centralized configuration surface for Latin America localization behavior in Organization administration. Localization and finance administrators use the page to coordinate regional defaults that apply to the installed country or region functionality. Because the packet does not identify the visible parameter groups, the setup should be approached as a governed localization boundary rather than as evidence for any particular tax, fiscal document, or reporting rule.  Confirm the legal entities, countries or regions, enabled localization components, regulatory owners, and effective dates before changing values. Review the page with local finance and compliance specialists, document every approved decision, and validate representative regional transactions and statutory outputs in a nonproduction environment. Reassess the configuration after regulatory updates or application releases.  Questions to ask include which jurisdictions and business documents are in scope, who interprets regulatory changes, and how regional exceptions are tested. Listen for indicators such as multiple LATAM countries, different legal-entity obligations, manual statutory workarounds, localization updates, or parameters copied between jurisdictions without legal review.  ## Execution contract  Menu path: `Organization administration > Setup > LATAM > LATAM parameters` Menu item: `&mi=LTMParameters`  ## Typed entity source alternative  Exact discovered entity set `LTMParameters` / AOT `LTMParametersEntity`. Accepted catalog menu `&mi=LTMParameters` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Finance`  This root is company-specific. Require explicit `@companyId` matching key `dataAreaId` (String maximum4), plus every other key below. For a future reviewed single-company SQL route bind the same companyId and do not project dataAreaId; no cross-company query is authorized. An absent company or key is not CCUS, an empty string, zero or first-row selection.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `dataAreaId` / `@dataAreaId` | Type="String"; MaxLength=4 | complete primary key | | `ConfigInitialized` / `@ConfigInitialized` | Type="Enum"; EnumType="NoYes"; EnumNamespace="Microsoft.Dynamics.DataEntities" | complete primary key |  ### Review one exact typed definition  Operation key: `source:d6689987c132738v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `dataAreaId`, `ConfigInitialized`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `LTMParameters` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `ConfigInitialized`, `DocumentTypePrefixLength`, `DocumentLetterPrefixLength`, `SetDimThirdParty`, `DimThirdParty`, `BankCreditMandatory`, `LedgerCreditMandatory` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. This is independent exact accepted LATAM132738 metadata, not CXML parameters. SG31 untyped &mi=LTMParameters search did NOT establish an accessible Display alias; retain that UI-entry hold. - 2. Require explicit company dataAreaId<=4 AND exact ConfigInitialized NoYes0/1 for the composite primary key. Do not first-row select, initialize a missing singleton, change/rekey ConfigInitialized or treat its feature flag as a normal update. - 3. Keep DocumentTypePrefixLength and DocumentLetterPrefixLength as distinct Int values with unspecified ranges. Keep all original labels/IDs, including BankCreditMandatory labeled Ledger credit mandatory and LedgerCreditMandatory labeled Bank credit mandatory; do not silently swap/correct them. - 4. SetDimThirdParty and DimThirdParty declare EnumType boolean but no boolean enum values were returned. Preserve raw metadata and report missing domain; do not coerce NoYes values, true/false or0/1 into an assumed contract. - 5. Other NoYes values are explicitly0/1; all exact field constraints remain in the full metadata envelope. No localization, tax, journal, IBAN-validation or financial-policy change was performed.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c132738v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Prepare only the complete typed key and requested comparison/input map above, preserving all create-only identity evidence. - 2. Separate any company singleton, allocated internal ID, packed query or XML/reference content from ordinary assignments; do not synthesize creation or initialization semantics. - 3. Resolve the named essential dependencies below before proposing a mutation route. This input worksheet does not remove any separately grounded existing Create, nor advertise a new generic Create/Update/Delete action.  ## Typed source continuation constraints  UI route, keyed initialization/feature semantics, missing boolean domain and separate public writer review remain unresolved.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "LTMParameters", "entityName": "LTMParameters", "aotName": "LTMParametersEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 7107, "observedCompany": "CCUS", "requiredFields": [], "missingEnumDomains": [ "boolean" ], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "ConfigInitialized" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "ConfigInitialized": { "Type": "Enum", "Label": "Enable Globalization parameters", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities" } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "ConfigInitialized", "input": "@ConfigInitialized", "constraintSource": "fieldContract.fields.ConfigInitialized.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "ConfigInitialized" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.ConfigInitialized AS [ConfigInitialized] FROM LTMParameters e WHERE e.ConfigInitialized = @ConfigInitialized", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit dataAreaId and ConfigInitialized NoYes key value, never assume Yes or treat it as an ordinary editable setting.", "Requested settings only, exact enum/policy/reference inputs and shared-setting before-image.", "boolean domains for SetDimThirdParty/DimThirdParty were not returned; resolve separately if requested.", "Native localization authority and current public write/source contract; no initialization, bulk enable, ledger/tax processing or key mutation." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "ConfigInitialized" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }
- `90.10.300.550.010.200` View a LATAM parameter — Test type: Read. Starts from the Dynamics 365 home page; each step is one click. LATAM localization; form NOT opened via MCP.

#### Configure LATAM general parameters (90.10.300.550.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > LATAM parameters
- Menu item: &mi=LTMParameters
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-latam-parameters</a> </div>

Test cases:

- `90.10.300.550.100.100` Set a LATAM general parameter — This form is used to define the general configuration parameters required for the localization before starting its specific setup. It centralizes the initial settings that control how the localization behaves and ensures a consistent baseline for further configuration.

### Configure fiscal books in Dynamics 365 Finance (90.10.300.600)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Configure localized fiscal-book codes, financial-institution payment classifications, and state-specific parameters required for statutory reporting in Dynamics 365 Finance.

#### Configure and maintain Additional information codes in Dynamics 365 Human Resources (90.10.300.600.010)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: Fiscal books > Setup > Additional information codes
- Menu item: &mi=Display:FBAdditionalInformationCode_BR
- Functional area: Functional areas > Finance > Accounting > Accounting

Use Additional information codes to perform the observed configuration task. Questions to ask include which business conditions determine State, who owns exceptions affecting Additional information code, and how changes affect downstream operations or reporting.

Test cases:

- `90.10.300.600.010.100` Create Additional information codes — Prerequisites/setup: use an authorized user and representative Additional information codes data. Validate the observed create behavior on Additional information codes; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.010.200` View Additional information codes — Prerequisites/setup: use an authorized user and representative Additional information codes data. Validate the observed view behavior on Additional information codes; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.010.300` Update Additional information codes — Prerequisites/setup: use an authorized user and representative Additional information codes data. Validate the observed update behavior on Additional information codes; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.010.400` Delete Additional information codes — Prerequisites/setup: use an authorized user and representative Additional information codes data. Validate the observed delete behavior on Additional information codes; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Assign payment type to financial institution in Dynamics 365 Supply Chain Management (90.10.300.600.020)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: Fiscal books > Setup > Assign payment type to financial institution
- Menu item: &mi=Display:FBVendToPaymMode_BR
- Functional area: Functional areas > Finance > Accounting > Accounting

Use Assign payment type to financial institution to perform the observed configuration task. Questions to ask include which business conditions determine Method of payment, who owns exceptions affecting Account number, and how changes affect downstream operations or reporting.

Test cases:

- `90.10.300.600.020.100` Create Assign payment type to financial institution — Prerequisites/setup: use an authorized user and representative Assign payment type to financial institution data. Validate the observed create behavior on Assign payment type to financial institution; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.020.200` View Assign payment type to financial institution — Prerequisites/setup: use an authorized user and representative Assign payment type to financial institution data. Validate the observed view behavior on Assign payment type to financial institution; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.020.300` Update Assign payment type to financial institution — Prerequisites/setup: use an authorized user and representative Assign payment type to financial institution data. Validate the observed update behavior on Assign payment type to financial institution; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.020.400` Delete Assign payment type to financial institution — Prerequisites/setup: use an authorized user and representative Assign payment type to financial institution data. Validate the observed delete behavior on Assign payment type to financial institution; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.020.500` Create a payment-type assignment for a financial institution — Test type: Create. Use the captured New and Save actions to assign a project-supplied method of payment to a project-supplied financial institution account.
- `90.10.300.600.020.600` Initiate deletion of a payment-type assignment — Test type: Delete boundary. Select the project-supplied assignment and click the captured Delete control.

#### Configure and maintain Fiscal books parameters per state in Dynamics 365 Human Resources (90.10.300.600.030)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: Fiscal books > Setup > Fiscal books parameters per state
- Menu item: &mi=Display:FBParametersPerState_BR
- Functional area: Functional areas > Finance > Accounting > Accounting

Use Fiscal books parameters per state to perform the observed configuration task. Questions to ask include which business conditions determine State, who owns exceptions affecting By fiscal document, and how changes affect downstream operations or reporting.

Test cases:

- `90.10.300.600.030.100` Create Fiscal books parameters per state — Prerequisites/setup: use an authorized user and representative Fiscal books parameters per state data. Validate the observed create behavior on Fiscal books parameters per state; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.030.200` View Fiscal books parameters per state — Prerequisites/setup: use an authorized user and representative Fiscal books parameters per state data. Validate the observed view behavior on Fiscal books parameters per state; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.030.300` Update Fiscal books parameters per state — Prerequisites/setup: use an authorized user and representative Fiscal books parameters per state data. Validate the observed update behavior on Fiscal books parameters per state; the page must complete the action without unexpected validation or data loss.
- `90.10.300.600.030.400` Delete Fiscal books parameters per state — Prerequisites/setup: use an authorized user and representative Fiscal books parameters per state data. Validate the observed delete behavior on Fiscal books parameters per state; the page must complete the action without unexpected validation or data loss.

#### Create and configure additional information code relation in Dynamics 365 Finance (90.10.300.600.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Fiscal books > Setup > Additional information code relation
- Menu item: FBAdditionalInformationCodeLink_BR
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Additional information code relation surface to create and configure additional information code relation in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.10.300.600.210.100` Create additional information code relation — Prerequisite: open the cached Additional information code relation page and perform one profile-supported objective: Create additional information code relation. Do not infer continuation beyond captured controls.
- `90.10.300.600.210.200` View additional information code relation — Prerequisite: open the cached Additional information code relation page and perform one profile-supported objective: View additional information code relation. Do not infer continuation beyond captured controls.
- `90.10.300.600.210.300` Delete additional information code relation — Prerequisite: open the cached Additional information code relation page and perform one profile-supported objective: Delete additional information code relation. Do not infer continuation beyond captured controls.
