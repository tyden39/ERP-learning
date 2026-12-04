# Develop procurement and sourcing strategy (75.10.000.000)

End-to-end process: **Source to pay** (75.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2 Procure materials and services
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/procure-to-pay-define-procurement-sourcing-strategy-overview

Sourcing and procurement strategies are outlined for both materials and services that are needed within your organization. During this process, the sourcing or procurement teams collaborate with several different departments focusing on three primary areas: price/cost, lead time, and quality.

This business process area mainly covers:

- Defining procurement process to outline overall procurement strategy for both material and services that are needed within your organization
- Defining procurement and sourcing policies to reduce financial risk that organization is taking and ensure compliance requirements are met and proper approvals are completed before any procurement transactions can be processed
- Creating and updating pricing contracts after vendor evaluation and selection, and analyzing product proposals.

Developing procurement and sourcing strategies is a critical step at the beginning of your implementation. However, this will continue to be refined over time as your business and operations change and evolve to support your organization's goals and objectives. It's important to continually evaluate all procurement and sourcing strategies to ensure you're receiving the best pricing, lead time, and quality for your products and services.


## Develop procurement catalogs (75.10.005.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.1 Provide sourcing governance and perform category management
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-define-procurement-catalogs-overview

Develop procurement catalogs establishes a governed, user-friendly buying experience by organizing approved goods and services into internal catalogs, connecting to supplier webstores via punchout, enabling vendor self‑service contributions, and importing supplier product lists to keep content current and compliant.

Scope and intended outcomes This process standardizes how employees discover items during requisitioning, ensures negotiated prices and terms are applied, shortens cycle time, and improves spend compliance. It spans catalog strategy and hierarchy design, internal catalog curation, external punchout enablement (cXML/OCI), vendor self‑service contributions through a portal, and scheduled imports to refresh products and prices.

Core concepts to anchor the design

- Procurement catalogs can expose stock and non‑stock items or category-only lines for services; a category hierarchy supports both itemized and non‑itemized purchasing, and is typically defined early in the ERP program so downstream requisition and PO flows align.
- External (punchout) catalogs let requesters shop on a supplier’s site and return a validated cart to your requisition, commonly via cXML; this avoids duplicating large assortments while keeping approvals and accounting in your system of record.
- Vendor self‑service (supplier collaboration portal) reduces buyer workload by letting vendors maintain item attributes, confirmations, and price lists within governance boundaries.
- Vendor catalog import brings supplier items, pricing, and attributes into your internal catalogs using governed templates and mappings, ensuring searchability and price accuracy at scale.

Catalog types you’ll typically combine

- Internal procurement catalogs: curated lists of items/services with categories, attributes, UOM, approved vendors, and trade/agreement pricing; ideal for frequently purchased goods and internal service menus.
- External punchout catalogs: supplier-hosted assortments accessed from your requisitioning UI; appropriate when assortments change frequently or are too large to maintain internally.
- Hybrid catalogs: internal for core SKUs plus punchout for long tails and specialized categories (e.g., MRO, IT accessories).

Governance decisions and data model Define the procurement category hierarchy (depth, naming, coding), mandatory attributes, and approval policies by category. Establish catalog ownership (Category Manager, Buyer), SLAs for updates, and quality rules for item data (images, tax attributes, UNSPSC, substitutes). Align security so employees see only catalogs relevant to their role, region, cost center, and contract entitlements. Plan import formats and validations (e.g., cXML, CSV) and map supplier attributes to your canonical schema to support search facets and analytical rollups.

Integration and experience design

- Requisition experience: employees browse catalogs filtered by policy; accounting is derived via category mapping and budgets can be checked before approval.
- Punchout: configure the supplier connection, authentication, and return cart mapping; decide which categories route to punchout versus internal items.
- Vendor self‑service: enable selected suppliers to propose items or maintain pricing via the collaboration portal under workflow and audit.

High - level process

- 1.  Assess scope and policies: confirm which categories and suppliers will be catalog‑driven, which will use punchout, and which will remain free‑text or RFQ‑led; confirm approval thresholds and budget rules.
- 2.  Design the catalog hierarchy: define category tree, attribute sets, and required data for items and services (including non‑itemized service categories) to support requisitioning and analytics.
- 3.  Configure internal catalogs: create catalogs, assign products and categories, attach price/trade agreements, and set visibility/security for requester groups.
- 4.  Enable punchout suppliers: establish external catalog connections (e.g., cXML), map categories to the supplier’s scope, and test round‑trip cart and accounting defaults.
- 5.  Set up vendor self‑service: grant portal access, define what vendors can maintain (prices, lead times, substitutions), and route changes through workflow with audit.
- 6.  Import vendor products: agree on file formats and cadence; validate content against your schema; load items and prices; link to catalogs and categories; log exceptions for supplier remediation.
- 7.  Pilot and refine: run a pilot with key requesters and suppliers; measure findability, price coverage, and approval cycle time; adjust hierarchy, attributes, and visibility.
- 8.  Launch with guided buying: publish catalogs, provide “how‑to” tips in the requisition workspace, and communicate when to use internal vs. punchout.
- 9.  Operate and refresh: monitor price accuracy, broken links, and stale items; schedule vendor catalog imports; audit portal changes; retire duplicate or low‑use content.
- 10. Expand coverage: add categories and new punchout partners; introduce supplier-managed content for fast‑moving categories under tighter guardrails.

Roles and responsibilities

- Procurement Category Manager: owns hierarchy, curation standards, and catalog roadmap; approves supplier‑submitted changes.
- Buyer/Procurement Operations: configures catalogs, manages imports, resolves data exceptions, and monitors punchout uptime.
- Supplier (via portal): maintains agreed product and price data; responds to content quality feedback; complies with update schedules.
- Requester: follows catalog policies; uses approved catalogs or punchout; avoids free‑text when catalog coverage exists.

Dynamics 365 product support

- Dynamics 365 Supply Chain Management provides procurement category hierarchies, internal catalog setup, purchasing policies, and the supplier collaboration portal; it supports punchout catalogs and mapping of external carts back to requisitions.
- Vendor catalog import capabilities let you bring in supplier items and prices and attach them to your catalogs with governed templates.
- Source‑to‑pay solution guidance highlights “Punch‑out catalogs” and “Vendor collaboration portal” in the standard capability map, confirming fit within the L2/L3 process model.

Operational controls and KPIs Institute change workflows, reason codes, and periodic reviews; segregate duties between content authors and approvers. Track: catalog coverage (% of spend via catalogs), punchout success rate, search-to-add time, price variance vs. contract, stale item rate, and supplier content SLA adherence.

### Create internal procurement catalogs in Dynamics 365 Supply Chain Management (75.10.005.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs; Procurement and sourcing > Catalogs > Procurement catalogs < Publish catalog button; Procurement and sourcing > Catalogs > Procurement catalogs > Copy catalog; Procurement and sourcing > Catalogs > Procurement catalogs > Deactive catalog button; Procurement and sourcing > Catalogs > Procurement catalogs > Edit; Procurement and sourcing > Catalogs > Procurement catalogs > New procurement catalog; Procurement and sourcing > Vendors > All vendors; Procurement and sourcing > Vendors > All vendors > General > Set up > Categories button; Procurement and sourcing > Vendors > All vendors > General > Set up > Categories button > Add category button; Procurement and sourcing > Vendors > All vendors > General > Set up > Categories button > Expire categories button; Product information management > Products > All products and product masters > Product > Set up > Product categories button; Product information management > Products > All products and product masters > Product > Set up > Product categories button > Delete button; Product information management > Products > All products and product masters > Product > Set up > Product categories button > New button
- Menu item: CatProcureCatalogCloneMIBtn; CatProcureCatalogEditMIBtn; CatProcureCatalogListPage; CatProcureCatalogNewMIBtn; CatProcureCatalogPubCmdBtn; CatProcureCatalogSyncCmdBtn; CommandButtonUnpublish; EcoResProductCategory
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

#### Create procurement catalogs (75.10.005.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs; Procurement and sourcing > Catalogs > Procurement catalogs > Copy catalog; Procurement and sourcing > Catalogs > Procurement catalogs > Edit; Procurement and sourcing > Catalogs > Procurement catalogs > New procurement catalog
- Menu item: CatProcureCatalogCloneMIBtn; CatProcureCatalogEditMIBtn; CatProcureCatalogListPage; CatProcureCatalogNewMIBtn
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs.
- 2. Click New to create a new catalog.
- 3. Enter catalog details and assign products and categories.
- 4. Configure catalog visibility and security as needed.
- 5. Click Save.

Test cases:

- `75.10.005.100.100.100` Create a new procurement catalog manually — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs. 2. Click New. 3. Enter all required catalog details. 4. Click Save and validate catalog visibility for users.
- `75.10.005.100.100.200` Copy a procurement catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs. 2. Select the catalog to copy. 3. Click Copy. 4. Enter new catalog details as needed. 5. Click Save and review the new catalog.
- `75.10.005.100.100.300` Edit a procurement catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs. 2. Select the catalog to edit. 3. Click Edit. 4. Modify products, categories, or attributes as needed. 5. Click Save and validate updates.

#### Maintain products on a procurement catalog (75.10.005.100.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs; Product information management > Products > All products and product masters > Product > Set up > Product categories button; Product information management > Products > All products and product masters > Product > Set up > Product categories button > Delete button; Product information management > Products > All products and product masters > Product > Set up > Product categories button > New button
- Menu item: EcoResProductCategory
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs; https://learn.microsoft.com/dynamics365/commerce/category-management-product-creation; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification; https://learn.microsoft.com/dynamics365/supply-chain/pim/translations-product-related-information

- 1. From the main menu, navigate to Product information management > Products > All products and product masters.
- 2. Select the product to update.
- 3. Click Product > Set up > Product categories.
- 4. Add, update, or remove categories as needed.
- 5. Click Save.

Test cases:

- `75.10.005.100.200.100` Add products to a procurement catalog category — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs. 2. Select the desired catalog. 3. Click Product categories. 4. Select the category and click Add. 5. Choose products to add and click Save.
- `75.10.005.100.200.200` Remove products from a procurement catalog category — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs. 2. Select the catalog and click Product categories. 3. Select the category and choose products to remove. 4. Click Delete and then Save.

#### Maintain vendors on a procurement catalog (75.10.005.100.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors; Procurement and sourcing > Vendors > All vendors > General > Set up > Categories button; Procurement and sourcing > Vendors > All vendors > General > Set up > Categories button > Add category button; Procurement and sourcing > Vendors > All vendors > General > Set up > Categories button > Expire categories button
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors.
- 2. Select the vendor to update.
- 3. Click General > Set up > Categories.
- 4. Add or update categories as needed.
- 5. Click Save.

Test cases:

- `75.10.005.100.300.100` Add vendors to a procurement catalog — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Click General > Set up > Categories. 4. Click Add and select the appropriate catalog category. 5. Click Save.
- `75.10.005.100.300.200` Remove vendors from a procurement catalog — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Click General > Set up > Categories. 4. Select the category to remove and click Delete. 5. Click Save.

#### Create and configure contract management parameter in Dynamics 365 Finance and Operations (75.10.005.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > CLM integration > Contract management parameters
- Menu item: CLMIntegrationParameters
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Contract management parameters surface to create and configure contract management parameter in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.310.100` Update contract management parameter — Perform the profile-supported objective: Update contract management parameter. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.310.200` View contract management parameter — Perform the profile-supported objective: View contract management parameter. Do not infer any continuation beyond controls captured in the cached profile.

#### Create and configure mode of delivery in Dynamics 365 Finance and Operations (75.10.005.100.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Distribution > Modes of delivery
- Menu item: VendDeliveryMode
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Modes of delivery surface to create and configure mode of delivery in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.320.010` View mode of delivery
- `75.10.005.100.320.020` View mode of delivery

#### Add retail channels to mode of delivery in Dynamics 365 Finance and Operations (75.10.005.100.330)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Distribution > Modes of delivery
- Menu item: VendDeliveryMode
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Modes of delivery surface to add retail channels to mode of delivery in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.330.100` Add retail channels to mode of delivery — Perform the profile-supported objective: Add retail channels to mode of delivery. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.330.200` View retail channels for mode of delivery — Perform the profile-supported objective: View retail channels for mode of delivery. Do not infer any continuation beyond controls captured in the cached profile.

#### Add products to mode of delivery in Dynamics 365 Finance and Operations (75.10.005.100.340)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Distribution > Modes of delivery
- Menu item: VendDeliveryMode
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Modes of delivery surface to add products to mode of delivery in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.340.100` Add products to mode of delivery — Perform the profile-supported objective: Add products to mode of delivery. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.340.200` View products for mode of delivery — Perform the profile-supported objective: View products for mode of delivery. Do not infer any continuation beyond controls captured in the cached profile.

#### Add addresses to mode of delivery in Dynamics 365 Finance and Operations (75.10.005.100.350)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Distribution > Modes of delivery
- Menu item: VendDeliveryMode
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Modes of delivery surface to add addresses to mode of delivery in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.350.100` Add addresses to mode of delivery — Perform the profile-supported objective: Add addresses to mode of delivery. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.350.200` View addresses for mode of delivery — Perform the profile-supported objective: View addresses for mode of delivery. Do not infer any continuation beyond controls captured in the cached profile.

#### Maintain related setup for mode of delivery in Dynamics 365 Finance and Operations (75.10.005.100.360)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Distribution > Modes of delivery
- Menu item: VendDeliveryMode
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Modes of delivery surface to maintain related setup for mode of delivery in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.360.100` Update related setup for mode of delivery — Perform the profile-supported objective: Update related setup for mode of delivery. Do not infer any continuation beyond controls captured in the cached profile.

#### Create and configure business justification in Dynamics 365 Finance and Operations (75.10.005.100.370)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Business justifications
- Menu item: PurchReqBusinessJustificationCodes
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Business justifications surface to create and configure business justification in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.370.100` Create business justification — Perform the profile-supported objective: Create business justification. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.370.200` View business justification — Perform the profile-supported objective: View business justification. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.370.300` Delete business justification — Perform the profile-supported objective: Delete business justification. Do not infer any continuation beyond controls captured in the cached profile.

#### Create and configure multisource policy assignment in Dynamics 365 Finance and Operations (75.10.005.100.380)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Multisource policy assignments
- Menu item: MpsMultiSourcePolicyAssignment
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Multisource policy assignment surface to create and configure multisource policy assignment in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.380.100` Create multisource policy assignment — Perform the profile-supported objective: Create multisource policy assignment. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.380.200` View multisource policy assignment — Perform the profile-supported objective: View multisource policy assignment. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.380.300` Delete multisource policy assignment — Perform the profile-supported objective: Delete multisource policy assignment. Do not infer any continuation beyond controls captured in the cached profile.

#### Create and configure purchase agreement classification in Dynamics 365 Finance and Operations (75.10.005.100.390)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Purchase agreement classification
- Menu item: PurchAgreementClassification
- Functional area: Functional areas > Operations > Item management > Product information management

Use the cached Purchase agreement classifications surface to create and configure purchase agreement classification in Dynamics 365 Finance and Operations. Stay within profile-confirmed controls and stop at uncaptured dialog boundaries.

Test cases:

- `75.10.005.100.390.100` Create purchase agreement classification — Perform the profile-supported objective: Create purchase agreement classification. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.390.200` View purchase agreement classification — Perform the profile-supported objective: View purchase agreement classification. Do not infer any continuation beyond controls captured in the cached profile.
- `75.10.005.100.390.300` Delete purchase agreement classification — Perform the profile-supported objective: Delete purchase agreement classification. Do not infer any continuation beyond controls captured in the cached profile.

#### Publish procurement catalogs (75.10.005.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs; Procurement and sourcing > Catalogs > Procurement catalogs < Publish catalog button; Procurement and sourcing > Catalogs > Procurement catalogs > Deactive catalog button
- Menu item: CatProcureCatalogPubCmdBtn; CatProcureCatalogSyncCmdBtn; CommandButtonUnpublish
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs.
- 2. Select the catalog to publish.
- 3. Click Publish.
- 4. Confirm the catalog is available to users.

Test cases:

- `75.10.005.100.400.100` Activate and publish a catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs. 2. Select the catalog. 3. Click Activate and then Publish. - 4. Validate catalog data and user access.
- `75.10.005.100.400.200` Deactivate a procurement catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Procurement catalogs. 2. Select the catalog. 3. Click Deactivate. 4. Confirm the catalog is hidden from new requisitions.

### Create internal procurement catalogs in Dynamics 365 Business Central (75.10.005.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Create internal procurement catalogs in Dynamics 365 Business Central. This scenario describes how to create internal procurement catalogs in Dynamics 365 Business Central using Business Central.

### Create external punch out catalogs in Dynamics 365 Supply Chain Management (75.10.005.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Catalogs > External catalogs > External catalog image button; Procurement and sourcing > Catalogs > External catalogs > New button; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab > Default properties; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab > Delete properties; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab > New property; Procurement and sourcing > Catalogs > External catalogs > Procurement category mapping FastTab; Procurement and sourcing > Catalogs > External catalogs > Procurement category mapping FastTab > Add category button; Procurement and sourcing > Catalogs > External catalogs > Procurement category mapping FastTab > Remove categpry button; Procurement and sourcing > Catalogs > External catalogs > Translation button; Procurement and sourcing > Catalogs > External catalogs > Validate settings button; Procurement and sourcing > Catalogs > External catalogs > Vendor FastTab > Prevent access button
- Menu item: &mi=Display:CatExternalCatalog; AddDefaults; CatCSMLCartLogList; CategoryDelete; CategoryNew; CatExternalCatalogActivateInactivate; CatExternalCatalogEdit; CatExternalCatalogTranslation; EcoResProductImage; PropertyDelete; PropertyNew; RestoreMessageFormat; SystemDefinedNewButton; ValidateSetting
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-image-product; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

External punch out catalogs in Dynamics 365 Supply Chain Management allow organizations to connect directly to supplier-hosted catalogs via standard protocols (e.g., cXML, OCI). Users can "punch out" from Dynamics 365 to the supplier's website, select items, and return the shopping cart to Dynamics 365 for requisition and approval. This approach ensures real-time access to supplier offerings, negotiated pricing, and up-to-date product information, while maintaining control over the procurement process within Dynamics 365. Punch out catalogs support seamless integration with supplier e-commerce platforms, automating data exchange and reducing manual entry errors.

#### Create external catalogs (75.10.005.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Catalogs > External catalogs > External catalog image button; Procurement and sourcing > Catalogs > External catalogs > New button; Procurement and sourcing > Catalogs > External catalogs > Translation button
- Menu item: &mi=Display:CatExternalCatalog; CatExternalCatalogEdit; CatExternalCatalogTranslation; EcoResProductImage; SystemDefinedNewButton
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-image-product

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs.
- 2. Click New.
- 3. Enter supplier and catalog details.
- 4. Configure integration and click Save.

Test cases:

- `75.10.005.200.100.100` Create a new external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Click New. 3. Enter supplier details and catalog configuration. 4. Click Save and test the catalog connection.
- `75.10.005.200.100.200` Add external catalog images — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click External catalog image. 4. Upload or update catalog images as needed. 5. Click Save.
- `75.10.005.200.100.300` Translate the name of an external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Translation. 4. Enter translations for the catalog name as needed. 5. Click Save.

#### Manage external catalog procurement category mapping (75.10.005.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Catalogs > External catalogs > Procurement category mapping FastTab; Procurement and sourcing > Catalogs > External catalogs > Procurement category mapping FastTab > Add category button; Procurement and sourcing > Catalogs > External catalogs > Procurement category mapping FastTab > Remove categpry button
- Menu item: &mi=Display:CatExternalCatalog; CategoryDelete; CategoryNew; CatExternalCatalogEdit
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs.
- 2. Select the external catalog.
- 3. Click Procurement category mapping FastTab.
- 4. Map internal categories to external catalog categories as needed.
- 5. Click Save.

Test cases:

- `75.10.005.200.200.100` Add procurement categories to an external procurement catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Procurement category mapping FastTab. 4. Click Add category and select the appropriate category. 5. Click Save.
- `75.10.005.200.200.200` Remove procurement categories from an external procurement catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Procurement category mapping FastTab. 4. Select the category to remove and click Remove category. 5. Click Save.

#### Manage external catalog order properties (75.10.005.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab > Default properties; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab > Delete properties; Procurement and sourcing > Catalogs > External catalogs > Order properties FastTab > New property
- Menu item: &mi=Display:CatExternalCatalog; AddDefaults; CatExternalCatalogEdit; PropertyDelete; PropertyNew
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs.
- 2. Select the external catalog.
- 3. Click Order properties FastTab.
- 4. Configure order properties as needed.
- 5. Click Save.

Test cases:

- `75.10.005.200.300.100` Create default order properties on an external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Order properties FastTab. 4. Click Default properties to set default order properties. 5. Click Save.
- `75.10.005.200.300.200` Add new order properties to an external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Order properties FastTab. 4. Click New property and enter property details. 5. Click Save.
- `75.10.005.200.300.300` Delete order properties on an external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Order properties FastTab. 4. Select the property to delete and click Delete properties. 5. Click Save.

#### Manage external catalogs (75.10.005.200.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Catalogs > External catalogs > Vendor FastTab > Prevent access button
- Menu item: &mi=Display:CatExternalCatalog; CatExternalCatalogActivateInactivate; CatExternalCatalogEdit; RestoreMessageFormat
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs.
- 2. View, edit, or update external catalog details as needed.
- 3. Click Save after making changes.

Test cases:

- `75.10.005.200.400.100` Activate external catalogs — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Activate to make the catalog available for requisitioning. 4. Click Save.
- `75.10.005.200.400.200` Deactivate external catalogs — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Deactivate to remove the catalog from requisitioning. 4. Click Save.
- `75.10.005.200.400.300` Prevent access on an external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Vendor FastTab. 4. Click Prevent access to restrict vendor access to the catalog. 5. Click Save.
- `75.10.005.200.400.400` Restore message format on an external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Restore message format to reset message formatting. 4. Click Save.

#### Test external catalogs (75.10.005.200.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs; Procurement and sourcing > Catalogs > External catalogs > Validate settings button
- Menu item: &mi=Display:CatExternalCatalog; CatExternalCatalogEdit; ValidateSetting
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs.
- 2. Select the external catalog.
- 3. Click Test to validate catalog integration and settings.
- 4. Click Save.

Test cases:

- `75.10.005.200.500.100` Validate settings on an external catalog — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click Validate settings to check catalog configuration. 4. Click Save.

#### Monitor external catalogs (75.10.005.200.600)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > External catalogs
- Menu item: &mi=Display:CatExternalCatalog; CatCSMLCartLogList; CatExternalCatalogEdit
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs.
- 2. Monitor catalog status and integration logs as needed.

Test cases:

- `75.10.005.200.600.100` Monitor CXML cart message log — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > External catalogs. 2. Select the external catalog. 3. Click CXML cart message log to review punchout session logs.

### Create vendor self-service catalogs in Dynamics 365 Supply Chain Management (75.10.005.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Vendor self-service catalogs in Dynamics 365 Supply Chain Management empower suppliers to manage and update their own catalog offerings via a secure portal. Vendors can submit new products, update pricing, and maintain item details, subject to buyer review and approval. This self-service model reduces administrative overhead, improves data accuracy, and accelerates the onboarding of new items. The portal supports workflow-driven approvals, compliance checks, and integration with procurement processes, ensuring that only validated items are available for requisition.

### Import vendor products into catalogs in Dynamics 365 Supply Chain Management (75.10.005.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Catalogs; Procurement and sourcing > Catalogs > Vendor catalogs; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab > Event log details button; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab > Udetails button; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab > Upload file button; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file status per legal entity FastTab; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Maintain > Disable automated approval; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Maintain > Enable automated approval; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Maintain > Release approved products button; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Related information > Generate catalog templates button; Procurement and sourcing > Catalogs > Vendor catalogs > New
- Menu item: &mi=Display:CatVendorCatalog; CatalogReviewTool; CatVendorCatalog; CatVendorCatalogFileUpload; DisableAutomatedApproval; EnableAutomatedApproval; GenerateCatalogTemplate; ReleaseApprovedProducts; SystemDefinedNewButton
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import

Importing vendor products into procurement catalogs in Dynamics 365 Supply Chain Management enables organizations to efficiently onboard large numbers of items from suppliers. The system supports bulk import via standardized templates, data validation, and mapping to internal catalog structures. Imported products can be reviewed, categorized, and published for internal use, ensuring alignment with procurement policies and negotiated agreements. This capability accelerates catalog creation, reduces manual data entry, and supports ongoing catalog maintenance.

#### Create vendor catalog (75.10.005.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Vendor catalogs; Procurement and sourcing > Catalogs > Vendor catalogs > New
- Menu item: CatVendorCatalog; SystemDefinedNewButton
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Click New to create a new vendor catalog.
- 3. Enter catalog details and upload vendor product lists as needed.
- 4. Click Save.

Test cases:

- `75.10.005.400.100.100` Create new vendor catalog — Select New, enter the required details, and select Save. This test validates the 'Create new vendor catalog' operation in the Create vendor catalog scenario.
- `75.10.005.400.100.125` Edit vendor catalog details — Select the record, update the required details, and select Save. This test validates the 'Edit vendor catalog details' operation in the Create vendor catalog scenario.
- `75.10.005.400.100.150` Delete vendor catalog — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete vendor catalog' operation in the Create vendor catalog scenario.

#### Generate vendor catalog template (75.10.005.400.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Vendor catalogs; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Related information > Generate catalog templates button
- Menu item: &mi=Display:CatVendorCatalog; CatVendorCatalog; GenerateCatalogTemplate
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Click Catalogs > Related information > Generate catalog templates to generate a vendor catalog template.
- 3. Download and distribute the template as needed.

Test cases:

- `75.10.005.400.200.100` Generate the vendor catalog template — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Click Catalogs > Related information > Generate catalog templates to generate a vendor catalog template. 3. Download and distribute the template as needed.

#### Upload vendor catalog file (75.10.005.400.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Catalogs; Procurement and sourcing > Catalogs > Vendor catalogs; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab > Upload file button
- Menu item: &mi=Display:CatVendorCatalog; CatVendorCatalog; CatVendorCatalogFileUpload
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Select the vendor catalog.
- 3. Click Catalog file history FastTab.
- 4. Click Upload file and select the vendor catalog file to upload.
- 5. Click Save.

Test cases:

- `75.10.005.400.300.100` Upload vendor catalog manually from back office — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Catalog file history FastTab. - 4. Click Upload file and select the vendor catalog file to upload. 5. Click Save.
- `75.10.005.400.300.200` Upload vendor catalog as a vendor from the portal — - 1. From the vendor portal, navigate to Catalogs. 2. Click Upload catalog and select the vendor catalog file to upload. 3. Click Submit for review.

#### Approve or reject vendor catalog file (75.10.005.400.310)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Vendor catalogs
- Menu item: &mi=Display:CatVendorCatalog
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Select the vendor catalog file to review.
- 3. Click Approve or Reject as appropriate.

Test cases:

- `75.10.005.400.310.100` Approve uploaded vendor catalog file — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog file to review. 3. Click Approve to approve the uploaded file.
- `75.10.005.400.310.200` Reject uploaded vendor catalog file — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog file to review. 3. Click Reject to reject the uploaded file.

#### Track catalog file history (75.10.005.400.320)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Vendor catalogs
- Menu item: &mi=Display:CatVendorCatalog
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Select the vendor catalog.
- 3. Click Catalog file history FastTab to view upload and approval history.

Test cases:

- `75.10.005.400.320.100` View catalog file upload history — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Catalog file history FastTab to view upload history.

#### Track catalog file status per legal entity (75.10.005.400.330)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Vendor catalogs
- Menu item: &mi=Display:CatVendorCatalog
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Select the vendor catalog.
- 3. Click Catalog file status per legal entity FastTab to view status by entity.

Test cases:

- `75.10.005.400.330.100` View catalog file status for each legal entity — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Catalog file status per legal entity FastTab to view status for each entity.

#### Maintain approved products in catalog (75.10.005.400.340)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Select the vendor catalog.
- 3. Click Maintain to manage approved products in the catalog.
- 4. Click Save after making changes.

#### Manage vendor catalog processing (75.10.005.400.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Vendor catalogs; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Maintain > Disable automated approval; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Maintain > Enable automated approval; Procurement and sourcing > Catalogs > Vendor catalogs > Catalogs > Maintain > Release approved products button
- Menu item: &mi=Display:CatVendorCatalog; CatVendorCatalog; DisableAutomatedApproval; EnableAutomatedApproval; ReleaseApprovedProducts
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Monitor and process vendor catalog files as needed.
- 3. Click Save after making changes.

Test cases:

- `75.10.005.400.400.100` Release approved products manually — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Maintain > Release approved products to release products manually. 4. Click Save.
- `75.10.005.400.400.200` Automatically release approved products — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Maintain > Enable automated approval to enable automatic release of approved products. 4. Click Save.
- `75.10.005.400.400.300` Disable automatic release of approved products — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Maintain > Disable automated approval to disable automatic release of approved products. 4. Click Save.

#### Monitor vendor catalog imports (75.10.005.400.500)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Vendor catalogs; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab > Event log details button; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file history FastTab > Udetails button; Procurement and sourcing > Catalogs > Vendor catalogs > Catalog file status per legal entity FastTab
- Menu item: &mi=Display:CatVendorCatalog; CatalogReviewTool; CatVendorCatalog
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-catalogs-import; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs.
- 2. Monitor catalog import status and logs as needed.

Test cases:

- `75.10.005.400.500.100` View file details for a vendor catalog import — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Catalog file history FastTab. - 4. Click Udetails to view file details for the import.
- `75.10.005.400.500.200` View event log details for a vendor catalog import — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Catalog file history FastTab. - 4. Click Event log details to view event log for the import.
- `75.10.005.400.500.300` View catalog file status per legal entity for a vendor catalog import — - 1. From the main menu, navigate to Procurement and sourcing > Catalogs > Vendor catalogs. 2. Select the vendor catalog. 3. Click Catalog file status per legal entity FastTab to view status for each entity.

#### Configure vendor catalog import parameters in Dynamics 365 Supply Chain Management (75.10.005.400.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Vendors > Vendor catalog import parameters
- Menu item: &mi=Display:CatVendorCatalogImportParameter
- Functional area: Functional areas > Operations > Procurement > Procurement

Set the vendor catalog maximum upload size using the captured parameter field and OK action. During discovery, ask how Maximum upload size should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Maximum upload size, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `75.10.005.400.600.100` Set the maximum vendor catalog upload size — Use only the captured controls and stop at the stated evidence boundary.

### Import vendor products into catalogs in Dynamics 365 Business Central (75.10.005.401)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Import vendor products into catalogs in Dynamics 365 Business Central. This scenario describes how to import vendor products into catalogs in Dynamics 365 Business Central using Business Central.

## Develop supplier segments (75.10.008.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.1 Provide sourcing governance and perform category management
- Functional area: Business process catalog > Source to pay

Develop supplier segments organizes the vendor base into meaningful groups so procurement can target sourcing strategies, enforce policies, track supplier diversity, and optimize buying outcomes across categories, regions, and business units.

This process supports both portal-driven segmentation (via supplier collaboration) and manual maintenance in the ERP, and it explicitly includes supplier diversity attributes and purchasing demographics.

Scope and outcomes The process defines the segmentation framework, enriches suppliers with the attributes that place them into segments, and keeps those segments current as suppliers onboard, update certifications, or performance shifts. Outcomes include clear segment definitions (e.g., strategic vs. transactional), validated diversity classifications, visibility into purchasing demographics (who buys from whom, where, and for what), and segment-specific playbooks for sourcing, risk, and performance management.

Segmentation model (what to capture)

- Business identity: legal entity, parent/child relationships, tax IDs, NAICS/industry, geography.
- Commercial markers: category fit, price lists/trade agreements, contract status, capacity/lead times, delivery lanes.
- Risk and compliance: sanctions/KYC status, insurance, sustainability/ESG attestations, cybersecurity posture.
- Performance: on‑time delivery, quality metrics, responsiveness, dispute rate, claim history.
- Diversity: minority‑owned, women‑owned, veteran‑owned, disability‑owned, LGBTQ+‑owned, small/disadvantaged business, indigenous, local/regional designations; certification bodies; effective/expiry dates.
- Purchasing demographics: spend by business unit/region/cost center, category mix, order frequency, average PO value, tail vs. strategic spend share.

Data sources (how it gets populated)

- Supplier collaboration portal self‑service forms for profile, certifications, banking, sustainability and diversity disclosures, with evidence uploads and dates.
- Manual entry in system for vendor groups, classifications, category assignments, and policy flags when portal is not in scope.
- Controlled imports (CSV/cXML/API) from supplier registries (e.g., diversity certifiers), CLM systems, and performance data from receiving/quality modules.

Operating model

- Portal‑driven segmentation: suppliers submit/maintain profile and certifications; workflows validate and place suppliers into segments automatically based on rules.
- Manual in‑system segmentation: procurement analysts assign vendor groups, risk scores, diversity flags, and category memberships directly in ERP when collaboration is unavailable or during transition.
- Hybrid: start manual to establish baseline, then transition segments to portal upkeep; keep critical attributes under workflow (e.g., bank changes, diversity certification).

High‑level process

- 1.  Define segment taxonomy and rules

- Set the canonical list of segments (e.g., strategic, preferred, qualified, tail), diversity attributes, and risk tiers; publish the decision rules and data dictionary.

- 2.  Configure master data and security

- Create vendor groups/classes, category associations, mandatory attributes, and approval workflows. Set role‑based access for who can view/change sensitive fields.

- 3.  Enable the supplier collaboration portal

- Publish onboarding questionnaires, required documents, and self‑service profile pages for diversity, sustainability, and banking; map each field to ERP attributes.

- 4.  Collect and validate data

- Intake portal submissions and imports; validate certifications (issuer, number, effective/expiry), run basic KYC/sanctions checks, and flag missing or expired evidence.

- 5.  Apply segmentation rules

- Assign segment, risk tier, and diversity status based on rules (e.g., spend thresholds, category fit, performance, certifications). Record effective dates and rationale.

- 6.  Enrich with purchasing demographics

- Link historic and rolling spend by BU/region/category to the supplier record; compute purchase frequency, order size, and tail‑spend indicators to refine segment placement.

- 7.  Approve and publish segments

- Route changes through workflow for procurement/category manager approval; publish segments to sourcing, requisitioning policies, and supplier performance dashboards.

- 8.  Govern usage in downstream processes

- Bind segments to policies (e.g., RFQ routing to “preferred,” auto‑blocks for “not qualified,” diversity‑spend targets in analytics, guided buying recommendations).

- 9.  Monitor and refresh

- Schedule reviews for expiring certifications, material performance shifts, M&A events; automatically notify suppliers via portal to update expiring documents.

- 10. Improve the model

- Review segment drift vs. outcomes (savings, risk incidents, diversity‑spend attainment); refine rules and thresholds; retire unused attributes.

Roles and responsibilities

- Procurement/category manager: owns taxonomy, thresholds, and approvals; resolves exceptions.
- Supplier onboarding/operations: validates submissions, runs checks, and manages workflows.
- Diversity & inclusion lead (or ESG): defines accepted certification bodies and target reporting.
- Risk/compliance: maintains KYC/sanctions rules, approves sensitive changes.
- Finance/AP: verifies banking and tax data; ensures SoD and auditability.
- Business stakeholders: supply purchasing demographics and feedback on supplier fit.

Dynamics 365 support

- Vendor information management and vendor groups/classifications for segments, risk, and policies.
- Supplier collaboration portal for self‑service profile maintenance, confirmations, and document upload.
- Purchasing policies that reference vendor groups/segments to allow/deny categories or enforce RFQs.
- Trade agreements and approved vendor list to bind segments to price/contract usage.
- Analytics via Power BI/Microsoft Fabric to report diversity spend, segment performance, tail spend, and purchasing demographics.

Supplier diversity and purchasing demographics (practical guidance)

- Diversity capture: model diversity as structured fields with certification authority, certificate ID, effective/expiry, and attach artifacts; differentiate self‑attested vs. certified.
- Targets and tracking: define percentage goals (e.g., percent of addressable spend to certified diverse suppliers) by category and region; monitor progress monthly.
- Purchasing demographics: publish a quarterly heatmap showing who buys from which segments by business unit and location; use it to rebalance work to diverse/preferred suppliers without increasing risk.
- Guardrails: enforce evidence-on-file rules for diversity claims and auto‑expire designations upon certificate expiry; route reinstatement through validation workflow.

Operational controls and KPIs

- Controls: maker‑checker for profile changes; workflowed approvals for risk/diversity flags; automated reminders for expiring certifications; audit trails for attribute changes.
- KPIs: percent of spend through preferred/strategic segments; diverse‑supplier spend attainment; number of active diverse suppliers by category/region; average time to validate new supplier; share of tail spend; policy violations avoided; data completeness score for vendor profiles.

Deliverables

- Segmentation taxonomy and data dictionary.
- Configured vendor groups/classifications and workflows.
- Onboarding questionnaires and document lists (portal).
- Diversity certification playbook and accepted issuers list.
- Dashboards: diversity spend, purchasing demographics, segment performance.

### Collect supplier information in the vendor collaboration portal with Dynamics 365 Supply Chain Management (75.10.008.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors; Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

#### Collect vendor details (75.10.008.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open the vendor record.
- 3. Collect and review vendor details including company profile, certifications, and banking information.
- 4. Save changes as needed.

Test cases:

- `75.10.008.100.100.100` Add vendor details in portal — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Company profile. 3. Click Add details and enter required information. 4. Click Save to submit details for review.
- `75.10.008.100.100.200` Edit vendor details in portal — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Company profile. 3. Select the detail to edit and click Edit. 4. Update information and click Save.
- `75.10.008.100.100.300` Delete vendor details in portal — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Company profile. 3. Select the detail to delete and click Delete. 4. Confirm deletion.

#### Manage vendor contacts (75.10.008.100.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors.
- 2. Select the vendor.
- 3. Click Contacts to manage vendor contacts.
- 4. Add, edit, or remove contacts as needed.
- 5. Click Save.

Test cases:

- `75.10.008.100.200.100` Add vendor contact — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Click Contacts and then Add. 4. Enter contact details and click Save.
- `75.10.008.100.200.200` Edit vendor contact — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Click Contacts and select the contact to edit. - 4. Click Edit, update details, and click Save.
- `75.10.008.100.200.300` Delete vendor contact — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Click Contacts and select the contact to delete. 4. Click Delete and confirm deletion.

#### Manage user requests (75.10.008.100.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open User requests to manage user access and requests.
- 3. Review, approve, or reject requests as needed.

Test cases:

- `75.10.008.100.300.100` Submit user request — - 1. Log in to the Vendor collaboration portal. 2. Navigate to User requests. 3. Click Submit request and enter required details. 4. Click Submit for approval.
- `75.10.008.100.300.200` Approve user request — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open User requests. 3. Select the request and click Approve.
- `75.10.008.100.300.300` Reject user request — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open User requests. 3. Select the request and click Reject.

#### Manage category requests (75.10.008.100.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Category requests to manage vendor category access.
- 3. Review, approve, or reject requests as needed.

Test cases:

- `75.10.008.100.400.100` Submit category request — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Category requests. - 3. Click Submit request and enter required details. 4. Click Submit for approval.
- `75.10.008.100.400.200` Approve category request — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Category requests. 3. Select the request and click Approve.
- `75.10.008.100.400.300` Reject category request — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Category requests. 3. Select the request and click Reject.

#### Manage pending bank accounts (75.10.008.100.500)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Pending bank accounts to review and manage bank account requests.

Test cases:

- `75.10.008.100.500.200` Approve bank account — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Pending bank accounts. 3. Select the bank account and click Approve.
- `75.10.008.100.500.300` Reject bank account — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Pending bank accounts. 3. Select the bank account and click Reject.
- `75.10.008.100.500.400` Add bank account — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Bank accounts. 3. Click Add and enter bank account details. 4. Click Save to submit for approval.

#### Manage pending certifications (75.10.008.100.600)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Pending certifications to review and manage certification requests.

Test cases:

- `75.10.008.100.600.100` Add certification — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Certifications. 3. Click Add and enter certification details. 4. Click Save to submit for approval.
- `75.10.008.100.600.200` Approve certification — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Pending certifications. 3. Select the certification and click Approve.
- `75.10.008.100.600.300` Reject certification — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Pending certifications. 3. Select the certification and click Reject.

### Track supplier diversity with Dynamics 365 Supply Chain Management (75.10.008.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

The "Track supplier diversity" scenario in Dynamics 365 Supply Chain Management allows organizations to capture, monitor, and report on supplier diversity attributes such as minority-owned, women-owned, veteran-owned, and other classifications. The system supports the collection of diversity certifications and documentation during onboarding and enables ongoing compliance tracking. Procurement teams can leverage built-in analytics and reporting to assess spend with diverse suppliers, support regulatory and corporate social responsibility initiatives, and inform sourcing strategies. The scenario is designed to facilitate transparency, compliance, and strategic supplier segmentation.

#### Track supplier diversity attributes (75.10.008.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Supplier diversity to track and manage diversity attributes for each supplier.
- 3. Update or review attributes as needed.
- 4. Click Save.

Test cases:

- `75.10.008.200.100.100` Mark supplier as woman owned — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Select the supplier. 3. Open Supplier diversity and select Woman owned. 4. Click Save.
- `75.10.008.200.100.200` Mark supplier as minority owned — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Select the supplier. 3. Open Supplier diversity and select Minority owned. 4. Click Save.
- `75.10.008.200.100.300` Mark supplier as small business — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Select the supplier. 3. Open Supplier diversity and select Small business. 4. Click Save.
- `75.10.008.200.100.400` Mark supplier as locally owned — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Select the supplier. 3. Open Supplier diversity and select Locally owned. 4. Click Save.
- `75.10.008.200.100.500` Mark supplier as 1099 only — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Select the supplier. 3. Open Supplier diversity and select 1099 only. 4. Click Save.
- `75.10.008.200.100.600` Mark supplier as one-time supplier — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Select the supplier. 3. Open Supplier diversity and select One-time supplier. 4. Click Save.

#### Maintain supplier ethnic origin (75.10.008.200.275)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Supplier ethnic origin to manage and update ethnic origin information for suppliers.
- 3. Click Save after making changes.

Test cases:

- `75.10.008.200.275.100` Enter supplier ethnic origin — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Supplier ethnic origin. 3. Click Add and enter ethnic origin details. 4. Click Save.
- `75.10.008.200.275.200` Edit supplier ethnic origin — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Supplier ethnic origin. 3. Select the record to edit and click Edit. 4. Update details and click Save.

#### Maintain supplier purchasing demographics (75.10.008.200.350)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Supplier purchasing demographics to manage and update purchasing demographic information for suppliers.
- 3. Click Save after making changes.

Test cases:

- `75.10.008.200.350.100` Enter supplier purchasing demographics — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Supplier purchasing demographics. 3. Click Add and enter demographic details. 4. Click Save.
- `75.10.008.200.350.200` Edit supplier purchasing demographics — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Supplier purchasing demographics. 3. Select the record to edit and click Edit. 4. Update details and click Save.

#### Report on supplier diversity (75.10.008.200.425)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor collaboration
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Supplier diversity reports to generate and review diversity reports.

Test cases:

- `75.10.008.200.425.100` Generate supplier diversity report — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Supplier diversity reports. 3. Click Generate report and select report parameters. 4. Click Run to generate the report.
- `75.10.008.200.425.200` Export supplier diversity data — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration. 2. Open Supplier diversity reports. 3. Click Export to export diversity data to Excel or PDF.

### Define purchasing demographics with Dynamics 365 Supply Chain Management (75.10.008.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

The "Define purchasing demographics" scenario enables organizations to categorize suppliers and purchasing activities based on demographic data such as industry, size, location, spend category, and other relevant attributes. Dynamics 365 Supply Chain Management supports the configuration of demographic fields, segmentation logic, and analytics to inform procurement strategy, supplier risk assessment, and targeted sourcing initiatives. This scenario helps organizations optimize supplier portfolios, identify opportunities for consolidation or diversification, and align purchasing decisions with business objectives.

#### Maintain line of business list (75.10.008.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Line of business to manage the list of lines of business for suppliers.
- 3. Add, edit, or delete as needed.
- 4. Click Save.

Test cases:

- `75.10.008.300.100.100` Add line of business — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Line of business. - 3. Click Add and enter line of business details. 4. Click Save.
- `75.10.008.300.100.200` Edit line of business — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Line of business. - 3. Select the record to edit and click Edit. 4. Update details and click Save.
- `75.10.008.300.100.300` Delete line of business — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Line of business. - 3. Select the record to delete and click Delete. 4. Confirm deletion.

#### Maintain segment list (75.10.008.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Segment to manage the list of segments for suppliers.
- 3. Add, edit, or delete as needed.
- 4. Click Save.

Test cases:

- `75.10.008.300.200.100` Add segment — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Segment. 3. Click Add and enter segment details. 4. Click Save.
- `75.10.008.300.200.200` Edit segment — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Segment. 3. Select the record to edit and click Edit. 4. Update details and click Save.
- `75.10.008.300.200.300` Delete segment — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Segment. 3. Select the record to delete and click Delete. 4. Confirm deletion.

#### Maintain subsegment list (75.10.008.300.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Subsegment to manage the list of subsegments for suppliers.
- 3. Add, edit, or delete as needed.
- 4. Click Save.

Test cases:

- `75.10.008.300.300.100` Add subsegment — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Subsegment. 3. Click Add and enter subsegment details. 4. Click Save.
- `75.10.008.300.300.200` Edit subsegment — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Subsegment. 3. Select the record to edit and click Edit. 4. Update details and click Save.
- `75.10.008.300.300.300` Delete subsegment — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Subsegment. 3. Select the record to delete and click Delete. 4. Confirm deletion.

#### Maintain chain list (75.10.008.300.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Chain to manage the list of chains for suppliers.
- 3. Add, edit, or delete as needed.
- 4. Click Save.

Test cases:

- `75.10.008.300.400.100` Add chain — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Chain. 3. Click Add and enter chain details. 4. Click Save.
- `75.10.008.300.400.200` Edit chain — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Chain. 3. Select the record to edit and click Edit. 4. Update details and click Save.
- `75.10.008.300.400.300` Delete chain — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Chain. 3. Select the record to delete and click Delete. 4. Confirm deletion.

#### Define vendor purchasing demographics (75.10.008.300.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > Vendor collaboration.
- 2. Open Vendor purchasing demographics to define and manage demographic data for suppliers.
- 3. Click Save after making changes.

Test cases:

- `75.10.008.300.500.100` Enter vendor purchasing demographics — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Vendor purchasing demographics. 3. Click Add and enter demographic details. 4. Click Save.
- `75.10.008.300.500.200` Edit vendor purchasing demographics — - 1. Log in to the Vendor collaboration portal. 2. Navigate to Vendor purchasing demographics. 3. Select the record to edit and click Edit. 4. Update details and click Save.

## Develop procurement policies (75.10.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.1 Provide sourcing governance and perform category management
- Functional area: Business process catalog > Source to pay

Develop supplier segments organizes the vendor base into meaningful groups so procurement can target sourcing strategies, enforce policies, track supplier diversity, and optimize buying outcomes across categories, regions, and business units.

This process supports both portal-driven segmentation (via supplier collaboration) and manual maintenance in the ERP, and it explicitly includes supplier diversity attributes and purchasing demographics.

Scope and outcomes The process defines the segmentation framework, enriches suppliers with the attributes that place them into segments, and keeps those segments current as suppliers onboard, update certifications, or performance shifts. Outcomes include clear segment definitions (e.g., strategic vs. transactional), validated diversity classifications, visibility into purchasing demographics (who buys from whom, where, and for what), and segment-specific playbooks for sourcing, risk, and performance management.

Segmentation model (what to capture)

- Business identity: legal entity, parent/child relationships, tax IDs, NAICS/industry, geography.
- Commercial markers: category fit, price lists/trade agreements, contract status, capacity/lead times, delivery lanes.
- Risk and compliance: sanctions/KYC status, insurance, sustainability/ESG attestations, cybersecurity posture.
- Performance: on‑time delivery, quality metrics, responsiveness, dispute rate, claim history.
- Diversity: minority‑owned, women‑owned, veteran‑owned, disability‑owned, LGBTQ+‑owned, small/disadvantaged business, indigenous, local/regional designations; certification bodies; effective/expiry dates.
- Purchasing demographics: spend by business unit/region/cost center, category mix, order frequency, average PO value, tail vs. strategic spend share.

Data sources (how it gets populated)

- Supplier collaboration portal self‑service forms for profile, certifications, banking, sustainability and diversity disclosures, with evidence uploads and dates.
- Manual entry in system for vendor groups, classifications, category assignments, and policy flags when portal is not in scope.
- Controlled imports (CSV/cXML/API) from supplier registries (e.g., diversity certifiers), CLM systems, and performance data from receiving/quality modules.

Operating model

- Portal‑driven segmentation: suppliers submit/maintain profile and certifications; workflows validate and place suppliers into segments automatically based on rules.
- Manual in‑system segmentation: procurement analysts assign vendor groups, risk scores, diversity flags, and category memberships directly in ERP when collaboration is unavailable or during transition.
- Hybrid: start manual to establish baseline, then transition segments to portal upkeep; keep critical attributes under workflow (e.g., bank changes, diversity certification).

High‑level process

- 1.  Define segment taxonomy and rules

- Set the canonical list of segments (e.g., strategic, preferred, qualified, tail), diversity attributes, and risk tiers; publish the decision rules and data dictionary.

- 2.  Configure master data and security

- Create vendor groups/classes, category associations, mandatory attributes, and approval workflows. Set role‑based access for who can view/change sensitive fields.

- 3.  Enable the supplier collaboration portal

- Publish onboarding questionnaires, required documents, and self‑service profile pages for diversity, sustainability, and banking; map each field to ERP attributes.

- 4.  Collect and validate data

- Intake portal submissions and imports; validate certifications (issuer, number, effective/expiry), run basic KYC/sanctions checks, and flag missing or expired evidence.

- 5.  Apply segmentation rules

- Assign segment, risk tier, and diversity status based on rules (e.g., spend thresholds, category fit, performance, certifications). Record effective dates and rationale.

- 6.  Enrich with purchasing demographics

- Link historic and rolling spend by BU/region/category to the supplier record; compute purchase frequency, order size, and tail‑spend indicators to refine segment placement.

- 7.  Approve and publish segments

- Route changes through workflow for procurement/category manager approval; publish segments to sourcing, requisitioning policies, and supplier performance dashboards.

- 8.  Govern usage in downstream processes

- Bind segments to policies (e.g., RFQ routing to “preferred,” auto‑blocks for “not qualified,” diversity‑spend targets in analytics, guided buying recommendations).

- 9.  Monitor and refresh

- Schedule reviews for expiring certifications, material performance shifts, M&A events; automatically notify suppliers via portal to update expiring documents.

- 10. Improve the model

- Review segment drift vs. outcomes (savings, risk incidents, diversity‑spend attainment); refine rules and thresholds; retire unused attributes.

Roles and responsibilities

- Procurement/category manager: owns taxonomy, thresholds, and approvals; resolves exceptions.
- Supplier onboarding/operations: validates submissions, runs checks, and manages workflows.
- Diversity & inclusion lead (or ESG): defines accepted certification bodies and target reporting.
- Risk/compliance: maintains KYC/sanctions rules, approves sensitive changes.
- Finance/AP: verifies banking and tax data; ensures SoD and auditability.
- Business stakeholders: supply purchasing demographics and feedback on supplier fit.

Dynamics 365 support

- Vendor information management and vendor groups/classifications for segments, risk, and policies.
- Supplier collaboration portal for self‑service profile maintenance, confirmations, and document upload.
- Purchasing policies that reference vendor groups/segments to allow/deny categories or enforce RFQs.
- Trade agreements and approved vendor list to bind segments to price/contract usage.
- Analytics via Power BI/Microsoft Fabric to report diversity spend, segment performance, tail spend, and purchasing demographics.

Supplier diversity and purchasing demographics (practical guidance)

- Diversity capture: model diversity as structured fields with certification authority, certificate ID, effective/expiry, and attach artifacts; differentiate self‑attested vs. certified.
- Targets and tracking: define percentage goals (e.g., percent of addressable spend to certified diverse suppliers) by category and region; monitor progress monthly.
- Purchasing demographics: publish a quarterly heatmap showing who buys from which segments by business unit and location; use it to rebalance work to diverse/preferred suppliers without increasing risk.
- Guardrails: enforce evidence-on-file rules for diversity claims and auto‑expire designations upon certificate expiry; route reinstatement through validation workflow.

Operational controls and KPIs

- Controls: maker‑checker for profile changes; workflow approvals for risk/diversity flags; automated reminders for expiring certifications; audit trails for attribute changes.
- KPIs: percent of spend through preferred/strategic segments; diverse‑supplier spend attainment; number of active diverse suppliers by category/region; average time to validate new supplier; share of tail spend; policy violations avoided; data completeness score for vendor profiles.

Deliverables

- Segmentation taxonomy and data dictionary.
- Configured vendor groups/classifications and workflows.
- Onboarding questionnaires and document lists (portal).
- Diversity certification playbook and accepted issuers list.
- Dashboards: diversity spend, purchasing demographics, segment performance.

### Categorize vendors in Dynamics 365 Supply Chain Management (75.10.010.050)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Categorize vendors in Dynamics 365 Supply Chain Management groups setup activities for this policy area.

#### Create and configure vendor group in Dynamics 365 Finance (75.10.010.050.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Vendors > Vendor groups
- Menu item: VendGroup
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Vendor groups setup surface to configure setup data for Categorize vendors in Dynamics 365 Supply Chain Management.

Test cases:

- `75.10.010.050.310.100` View vendor group — Validate view vendor group using the profiled setup surface.
- `75.10.010.050.310.200` Item posting — Validate item posting using the profiled setup surface.
- `75.10.010.050.310.300` Default account setup — Validate default account setup using the profiled setup surface.
- `75.10.010.050.310.400` Default financial dimensions — Validate default financial dimensions using the profiled setup surface.
- `75.10.010.050.310.500` Deferral defaults — Validate deferral defaults using the profiled setup surface.

#### Review lines of business in finance and operations apps (75.10.010.050.910)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Line of business
- Menu item: LineOfBusiness
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Review lines of business in finance and operations apps is performed by the administrators responsible for Line of business when the business needs to review or maintain this surface. Open Accounts payable > Setup > Line of business from the home page. Relevant captured information includes Company, Line of business, Description. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Company, Line of business, Description is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Company, Line of business, Description values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `75.10.010.050.910.100` View line of business — Start at the Dynamics 365 home page with access to Accounts payable > Setup > Line of business. Use an authorized test context and project-supplied values when a record is required. Objective: View line of business. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `75.10.010.050.910.200` Open in Microsoft Office — Start at the Dynamics 365 home page with access to Accounts payable > Setup > Line of business. Use an authorized test context and project-supplied values when a record is required. Objective: Open in Microsoft Office. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Determine Advanced Shipping Notice (ASN) requirements in Dynamics 365 Supply Chain Management (75.10.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory and warehouse management parameters; Procurement and sourcing > Setup > Parameters; Warehouse management > Setup > Warehouse management parameters
- Menu item: &mi=Display:InventParameters; &mi=Display:WHSParameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-admin; https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-home-page; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-new-warehouse-layout; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/define-inventory-counting-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/maintain-barcode-types; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-rewave-shipments; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-transfer-order-receiving-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-or-modify-an-inbound-load; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-rule; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/reservations-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/sales-returns-unannounced; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-wave-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-cycle-counting-microsoft-dynamics-365-finance-operations-enterprise-edition-july-2017; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-transactions; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehousing-mobile-device-app-license-plate-receiving; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-execution-notifications; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-example; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-external-erp; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-external-shared-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-setup; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-shared-and-external-detail-use; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-unannounced-returns-setup

#### Configure ASN receiving expectation (75.10.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Parameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/import-asn-data-entity

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Parameters.
- 2. Open ASN receiving expectation settings.
- 3. Configure expectations for receiving items from ASN.
- 4. Click Save.

Test cases:

- `75.10.010.100.100.100` Set expectation of receiving items from ASN — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Parameters. 2. Open ASN receiving expectation settings. 3. Set the expectation for receiving items from ASN. 4. Click Save.
- `75.10.010.100.100.200` Change expectation of receiving items from ASN — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Parameters. 2. Open ASN receiving expectation settings. 3. Change the expectation for receiving items from ASN as needed. 4. Click Save.

#### Configure transfer order receiving process (75.10.010.100.175)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory and warehouse management parameters
- Menu item: &mi=Display:InventParameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/transfer-orders-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-admin; https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-home-page; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-new-warehouse-layout; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/define-inventory-counting-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/maintain-barcode-types

- 1. From the main menu, navigate to Inventory management > Setup > Inventory and warehouse management parameters.
- 2. Open Transfer order receiving process settings.
- 3. Configure the process as needed.
- 4. Click Save.

Test cases:

- `75.10.010.100.175.100` Set transfer order receiving process — - 1. From the main menu, navigate to Inventory management > Setup > Inventory and warehouse management parameters. 2. Open Transfer order receiving process settings. 3. Set the process for transfer order receiving. 4. Click Save.
- `75.10.010.100.175.200` Change transfer order receiving process — - 1. From the main menu, navigate to Inventory management > Setup > Inventory and warehouse management parameters. 2. Open Transfer order receiving process settings. 3. Change the process for transfer order receiving as needed. 4. Click Save.

#### Configure transfer order receiving ASN cleanup (75.10.010.100.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory and warehouse management parameters
- Menu item: &mi=Display:InventParameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/transfer-orders-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-admin; https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-home-page; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-new-warehouse-layout; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/define-inventory-counting-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/maintain-barcode-types

- 1. From the main menu, navigate to Inventory management > Setup > Inventory and warehouse management parameters.
- 2. Open ASN cleanup settings for transfer order receiving.
- 3. Configure cleanup parameters as needed.
- 4. Click Save.

Test cases:

- `75.10.010.100.250.100` Set transfer order receiving ASN cleanup — - 1. From the main menu, navigate to Inventory management > Setup > Inventory and warehouse management parameters. 2. Open ASN cleanup settings for transfer order receiving. 3. Set cleanup parameters as needed. 4. Click Save.
- `75.10.010.100.250.200` Change transfer order receiving ASN cleanup — - 1. From the main menu, navigate to Inventory management > Setup > Inventory and warehouse management parameters. 2. Open ASN cleanup settings for transfer order receiving. 3. Change cleanup parameters as needed. 4. Click Save.

#### Configure license plate receiving history (75.10.010.100.325)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse management parameters
- Menu item: &mi=Display:WHSParameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-rewave-shipments; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-transfer-order-receiving-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/create-or-modify-an-inbound-load; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/release-to-warehouse-rule; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/reservations-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/sales-returns-unannounced; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-wave-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-cycle-counting-microsoft-dynamics-365-finance-operations-enterprise-edition-july-2017; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-configuration; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-transactions; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehousing-mobile-device-app-license-plate-receiving; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-execution-notifications; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-processing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-example; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-external-erp; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-external-shared-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-setup; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-shared-and-external-detail-use; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-unannounced-returns-setup

- 1. From the main menu, navigate to Warehouse management > Setup > Warehouse management parameters.
- 2. Open License plate receiving history settings.
- 3. Configure parameters as needed.
- 4. Click Save.

Test cases:

- `75.10.010.100.325.100` Enable license plate receiving history — - 1. From the main menu, navigate to Warehouse management > Setup > Warehouse management parameters. 2. Open License plate receiving history settings. 3. Enable license plate receiving history. 4. Click Save.
- `75.10.010.100.325.200` Disable license plate receiving history — - 1. From the main menu, navigate to Warehouse management > Setup > Warehouse management parameters. 2. Open License plate receiving history settings. 3. Disable license plate receiving history. 4. Click Save.

### Determine Advanced Shipping Notice (ASN) requirements in Dynamics 365 Business Central (75.10.010.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Determine if Advanced Ship Notice EDI transactions from VENDORS are used.  How many and which vendors?  Existing trading relationships or new?  Direct data exchange or true EDI through VAN?

### Determine Electronic Data Interchange (EDI) requirements and processes  in Dynamics 365 Supply Chain Management (75.10.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Inquiries > EDI transactions; Organization administration > Setup > EDI integration
- Functional area: Functional areas > Operations > Procurement > Procurement

Determine if EDI is used with suppliers.  Which EDI transaction sets (PO's, acknowledgements, invoices, ASN's, etc.)?  How many / which suppliers? Existing trading partners or new? Direct data exchange or true EDI through VAN?

#### Configure EDI solution integration (75.10.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > EDI integration
- Functional area: Functional areas > Operations > Procurement > Procurement

- 1. From the main menu, navigate to Organization administration > Setup > EDI integration.
- 2. Configure EDI solution integration settings as needed.
- 3. Click Save.

Test cases:

- `75.10.010.200.100.100` Install and enable EDI solution — - 1. From the main menu, navigate to Organization administration > Setup > EDI integration. 2. Click Install to install the EDI solution. 3. Enable the EDI solution as required. 4. Click Save.
- `75.10.010.200.100.200` Configure EDI communication protocol (AS2/SFTP) — - 1. From the main menu, navigate to Organization administration > Setup > EDI integration. 2. Open Communication protocols. 3. Configure AS2 or SFTP protocol settings as needed. 4. Click Save.

#### Maintain trading partner profiles (75.10.010.200.175)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > EDI integration
- Functional area: Functional areas > Operations > Procurement > Procurement

- 1. From the main menu, navigate to Organization administration > Setup > EDI integration.
- 2. Open Trading partner profiles to manage trading partners.
- 3. Add, edit, or delete profiles as needed.
- 4. Click Save.

Test cases:

- `75.10.010.200.175.100` Add trading partner profile — - 1. From the main menu, navigate to Organization administration > Setup > EDI integration. 2. Click Add in Trading partner profiles. 3. Enter profile details and click Save.
- `75.10.010.200.175.200` Edit trading partner profile — - 1. From the main menu, navigate to Organization administration > Setup > EDI integration. 2. Select the trading partner profile to edit. 3. Click Edit, update details, and click Save.
- `75.10.010.200.175.300` Delete trading partner profile — - 1. From the main menu, navigate to Organization administration > Setup > EDI integration. 2. Select the trading partner profile to delete. 3. Click Delete and confirm deletion.

#### Configure EDI document formats (75.10.010.200.275)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > EDI integration
- Functional area: Functional areas > Operations > Procurement > Procurement

- 1. From the main menu, navigate to Organization administration > Setup > EDI integration.
- 2. Open Document formats to configure EDI document types and mappings.
- 3. Click Save after making changes.

Test cases:

- `75.10.010.200.275.100` Map EDI document type to D365 business document — - 1. From the main menu, navigate to Organization administration > Setup > EDI integration. 2. Open Document formats. 3. Map EDI document types to D365 business documents as needed. 4. Click Save.
- `75.10.010.200.275.200` Configure document transformation rules — - 1. From the main menu, navigate to Organization administration > Setup > EDI integration. 2. Open Document transformation rules. 3. Configure transformation rules as needed. 4. Click Save.

#### Monitor and test EDI transactions (75.10.010.200.350)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Inquiries > EDI transactions
- Functional area: Functional areas > Operations > Procurement > Procurement

- 1. From the main menu, navigate to Organization administration > Inquiries > EDI transactions.
- 2. Monitor and test EDI transactions as needed.

Test cases:

- `75.10.010.200.350.100` Send test EDI transaction — - 1. From the main menu, navigate to Organization administration > Inquiries > EDI transactions. 2. Click Send test transaction and enter required details. 3. Click Send.
- `75.10.010.200.350.200` Monitor EDI transaction status — - 1. From the main menu, navigate to Organization administration > Inquiries > EDI transactions. 2. Review transaction status and logs as needed.
- `75.10.010.200.350.300` Resolve EDI transaction errors — - 1. From the main menu, navigate to Organization administration > Inquiries > EDI transactions. 2. Identify errors in transaction logs. 3. Resolve errors as needed and reprocess transactions.

### Determine Electronic Data Interchange (EDI) requirements and processes  in Dynamics 365 Business Central (75.10.010.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Determine if EDI is used with suppliers.  Which EDI transaction sets (PO's, acknowledgements, invoices, ASN's, etc.)?  How many / which suppliers? Existing trading partners or new? Direct data exchange or true EDI through VAN?   Related to #7630 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/7630/]

### Define on time delivery policies in Dynamics 365 Supply Chain Management (75.10.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Inquiries > Vendor performance; Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Procurement and sourcing > Vendors > All vendors; Sales and marketing > Sales orders > All sales orders; Sales and marketing > Setup > Sales orders > Delivery date control
- Menu item: $mi=SalesTableListPage; &mi=Display:VendReviewCriterion
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

On time delivery policies in Dynamics 365 finance and operations apps establish expectations and rules for vendors regarding delivery timelines. These policies are used to monitor vendor performance, enforce contractual obligations, and trigger alerts or penalties for late deliveries. Dynamics 365 can track planned vs. actual delivery dates and support reporting on delivery performance.

#### Configure transport days in Dynamics 365 Supply Chain Management (75.10.010.300.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Distribution > Transport days
- Menu item: &mi=Display:InventFallbackWarehouse
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Configure and maintain Inventory management > Setup > Distribution > Transport days for the parent scenario.

Test cases:

- `75.10.010.300.020.100` Create fallback warehouse for site — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.300.020.200` View fallback warehouse for site — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.300.020.300` Delete fallback warehouse for site — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure delivery date control methods (75.10.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Sales orders > Delivery date control
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

- 1. From the main menu, navigate to Sales and marketing > Setup > Sales orders > Delivery date control.
- 2. Configure delivery date control methods as needed (ATP, CTP, sales lead time).
- 3. Click Save.

Test cases:

- `75.10.010.300.100.100` Set delivery date control to ATP — - 1. From the main menu, navigate to Sales and marketing > Setup > Sales orders > Delivery date control. 2. Select Available to promise (ATP) as the delivery date control method. 3. Click Save.
- `75.10.010.300.100.200` Set delivery date control to CTP — - 1. From the main menu, navigate to Sales and marketing > Setup > Sales orders > Delivery date control. 2. Select Capable to promise (CTP) as the delivery date control method. 3. Click Save.
- `75.10.010.300.100.300` Set delivery date control to sales lead time — - 1. From the main menu, navigate to Sales and marketing > Setup > Sales orders > Delivery date control. 2. Select Sales lead time as the delivery date control method. 3. Click Save.

#### Maintain delivery schedules (75.10.010.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales orders > All sales orders
- Menu item: $mi=SalesTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/delivery-schedules

- 1. From the main menu, navigate to Sales and marketing > Setup > Sales orders > Delivery schedules.
- 2. Maintain delivery schedules for orders as needed.
- 3. Click Save.

Test cases:

- `75.10.010.300.200.100` Create delivery schedule for order — - 1. From the main menu, navigate to Sales and marketing > Sales orders > All sales orders. 2. Select the sales order. 3. Click Delivery schedule and create a new schedule. 4. Click Save.
- `75.10.010.300.200.200` Edit delivery schedule — - 1. From the main menu, navigate to Sales and marketing > Sales orders > All sales orders. 2. Select the sales order. 3. Click Delivery schedule and select the schedule to edit. 4. Update details and click Save.
- `75.10.010.300.200.300` Delete delivery schedule — - 1. From the main menu, navigate to Sales and marketing > Sales orders > All sales orders. 2. Select the sales order. 3. Click Delivery schedule and select the schedule to delete. 4. Click Delete and confirm deletion.

#### Configure vendor evaluation criteria for on-time delivery (75.10.010.300.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Procurement and sourcing > Vendors > All vendors
- Menu item: &mi=Display:VendReviewCriterion
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria.
- 2. Configure evaluation criteria for on-time delivery as needed.
- 3. Click Save.

Test cases:

- `75.10.010.300.300.100` Add on-time delivery as vendor evaluation criterion — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria. 2. Click Add to create a new criterion. 3. Enter details for on-time delivery as the evaluation criterion. 4. Click Save.
- `75.10.010.300.300.200` Score vendor on on-time delivery — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Click Evaluation and select the on-time delivery criterion. 4. Enter the score and click Save.

#### Monitor vendor on-time delivery performance (75.10.010.300.375)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Inquiries > Vendor performance
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

- 1. From the main menu, navigate to Procurement and sourcing > Inquiries > Vendor performance.
- 2. Review on-time delivery KPIs and performance metrics for vendors.

Test cases:

- `75.10.010.300.375.100` Run vendor on-time delivery performance report — - 1. From the main menu, navigate to Procurement and sourcing > Inquiries > Vendor performance. 2. Select the vendor and time period. 3. Click Run report to generate the on-time delivery performance report.
- `75.10.010.300.375.200` Analyze vendor delivery KPIs — - 1. From the main menu, navigate to Procurement and sourcing > Inquiries > Vendor performance. 2. Select the vendor and review delivery KPIs such as on-time, in-full, and OTIF metrics.

#### Create and maintain destination codes in Dynamics 365 Supply Chain Management (75.10.010.300.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Distribution > Destination codes
- Menu item: $mi=Display:CustDestinationCode
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create destination codes used to classify delivery destinations consistently. Ask which operational or reporting distinctions the codes must support, who owns naming, and how replaced values retain historical meaning. Listen for duplicate labels, codes that mirror addresses, and inconsistent use across distribution reporting.

Test cases:

- `75.10.010.300.400.100` Create a destination code — Create one row using only the captured New, Destination code, and Description controls.
- `75.10.010.300.400.200` View a destination code — Read the two captured controls on an existing destination code row.
- `75.10.010.300.400.300` Delete a destination code — Invoke the exact captured Delete action and stop before any uncaptured confirmation surface.

#### Create and maintain reasons for delivery values in Dynamics 365 Supply Chain Management (75.10.010.300.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Distribution > Reasons for delivery
- Menu item: $mi=Display:DeliveryReason
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create and maintain controlled reasons that describe the business purpose of deliveries. Ask sales, logistics, tax, customs, and regional reporting owners which purposes must be distinguished and who governs changes. Listen for ambiguous reasons, near-duplicates, free-text workarounds, and historical codes whose meaning has changed.

Test cases:

- `75.10.010.300.500.100` Create a reason for delivery — Use the captured New action and grid controls to enter one reason for delivery row. No uncaptured Save or confirmation action is asserted.
- `75.10.010.300.500.200` View a reason for delivery — Read the captured fields on an existing reason for delivery row without changing it.
- `75.10.010.300.500.300` Delete a reason for delivery — Invoke the exact captured Delete action for a selected reason for delivery row and stop before any uncaptured confirmation surface.

### Define ship complete policies in Dynamics 365 Supply Chain Management (75.10.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Workflow > Workflow configurations; Procurement and sourcing > Purchase orders > All purchase orders; Sales and marketing > Sales orders > All sales orders; Sales and marketing > Sales orders > All sales orders or Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: $mi=SalesTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Determine if there are any procured items that are required to be ship complete only. If so, PIM master data must reflect this.

#### Configure ship complete policy on orders (75.10.010.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Workflow > Workflow configurations; Procurement and sourcing > Purchase orders > All purchase orders; Sales and marketing > Sales orders > All sales orders; Sales and marketing > Sales orders > All sales orders or Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: $mi=SalesTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

- 1. From the main menu, navigate to Sales and marketing > Setup > Sales orders > Ship complete policy.
- 2. Configure ship complete policy settings for sales and purchase orders.
- 3. Click Save.

Test cases:

- `75.10.010.400.100.100` Set ship complete policy on sales order — - 1. From the main menu, navigate to Sales and marketing > Sales orders > All sales orders. 2. Select the sales order. 3. Click Header > Ship complete policy and set the policy as required. 4. Click Save.
- `75.10.010.400.100.200` Set ship complete policy on purchase order — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order. 3. Click Header > Ship complete policy and set the policy as required. 4. Click Save.
- `75.10.010.400.100.300` Enforce ship complete policy via workflow — - 1. From the main menu, navigate to Organization administration > Setup > Workflow > Workflow configurations. 2. Configure workflow rules to enforce ship complete policy on orders. 3. Click Save.
- `75.10.010.400.100.400` Override ship complete policy for exception — - 1. From the main menu, navigate to Sales and marketing > Sales orders > All sales orders or Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the order. 3. Click Header > Ship complete policy and override the policy for the exception. 4. Click Save.

### Define ship complete policies in Dynamics 365 Business Central (75.10.010.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Determine if there are any procured items that are required to be ship complete only. If so, PIM master data must reflect this.

### Define labeling policies in Dynamics 365 Supply Chain Management (75.10.010.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Label printing > Label layout; Warehouse management > Setup > Label printing > Label printing setup
- Functional area: Functional areas > Operations > Procurement > Procurement

Define labeling policies in Dynamics 365 Supply Chain Management. This scenario describes how to define labeling policies in Dynamics 365 Supply Chain Management using Supply Chain Management.

#### Configure warehouse labeling policy (75.10.010.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Label printing > Label layout; Warehouse management > Setup > Label printing > Label printing setup
- Functional area: Functional areas > Operations > Procurement > Procurement

- 1. From the main menu, navigate to Warehouse management > Setup > Warehouse management parameters.
- 2. Open Label printing settings and configure policies as needed.
- 3. Click Save.

Test cases:

- `75.10.010.500.100.100` Set up label printing for receiving — - 1. From the main menu, navigate to Warehouse management > Setup > Label printing > Label printing setup. 2. Configure label printing for receiving processes. 3. Click Save.
- `75.10.010.500.100.200` Set up label printing for shipping — - 1. From the main menu, navigate to Warehouse management > Setup > Label printing > Label printing setup. 2. Configure label printing for shipping processes. 3. Click Save.
- `75.10.010.500.100.300` Set up label printing for production — - 1. From the main menu, navigate to Warehouse management > Setup > Label printing > Label printing setup. 2. Configure label printing for production processes. 3. Click Save.
- `75.10.010.500.100.400` Configure label format and layout — - 1. From the main menu, navigate to Warehouse management > Setup > Label printing > Label layout. 2. Configure label formats and layouts as needed. 3. Click Save.
- `75.10.010.500.100.500` Trigger label printing based on event — - 1. From the main menu, navigate to Warehouse management > Setup > Label printing > Label printing setup. 2. Configure triggers for label printing based on warehouse events. 3. Click Save.

#### Configure container label routing in Dynamics 365 Supply Chain Management (75.10.010.500.140)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Container label routing
- Menu item: &mi=Display:WHSContainerLabelRouting
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

A warehouse configuration owner maintains container label routing when packing locations, customer label requirements or printer-selection arrangements change. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Document routing > Container label routing. Sequence number determines evaluation order, and the system uses the first routing whose criteria match, so review overlapping rules before a broad rule takes precedence over a specific one. Use Name to explain the routing purpose and coordinate criteria such as Warehouse, Worker, Mobile device user ID, Container type, Account number and Carrier with the packing flow. The documented selection can also distinguish packing location and container status; not every printing entry point supplies the same worker or mobile-user context. For example, a customer-specific container design can need a different layout from the general packing-station label. The routing's printer lines link the selected layout to a printer choice: an explicitly configured Always printer bypasses dynamic selection, while a fallback choice is used only when dynamic selection finds no more specific printer. Coordinate layout and printer-stock compatibility with the printing owner rather than assuming that a routing record alone makes a printer available. The trigger for printing at container creation, closure or a worker request is configured in the relevant packing or mobile flow, separately from this routing's selection purpose. Questions to ask include how label destinations differ by packing location or customer, where rules overlap, and who reviews fixed versus dynamic printer choices. Listen for indicators such as a general rule masking a customer exception, labels sent to a distant station, or a fixed printer unintentionally preventing dynamic selection.

Test cases:

- `75.10.010.500.140.100` Create container label routing — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.140.200` View container label routing — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.140.300` Update container label routing — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.140.400` Delete container label routing — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.140.500` Edit container label routing query — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.140.600` Reset container label routing query — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure default label printers in Dynamics 365 Supply Chain Management (75.10.010.500.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Default label printers
- Menu item: &mi=Display:WHSDefaultLabelPrinter
- Functional area: Functional areas > Operations > Procurement > Procurement

Configure and maintain Warehouse management > Setup > Document routing > Default label printers for the parent scenario.

Test cases:

- `75.10.010.500.150.100` Create default label printer — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.150.200` View default label printer — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.150.300` Update default label printer — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.150.400` Delete default label printer — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure document routing layouts in Dynamics 365 Supply Chain Management (75.10.010.500.160)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing> Document routing layouts
- Menu item: &mi=Display:WHSDocumentRoutingLayout
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/document-routing-layout-for-license-plates; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/dynamic-printing-selection; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing

A warehouse labeling administrator maintains document routing layouts when the information or presentation required on warehouse labels changes. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Document routing > Document routing layouts and identify the design by Layout ID and Description. A layout defines the label's content and arrangement; printing trigger points belong to the relevant mobile device menu items and work templates. Coordinate the selected label data with the designer responsible for the printer-language text, because the printing device must be able to interpret the resulting content. Field references are replaced with actual values during label generation, so a reusable design should distinguish fixed wording from the transaction data that belongs on each label. For example, the same quantity or date can require a different display format for a trading partner without changing the underlying stored value. The documented formatting supports numeric, string and date/time presentation as well as selecting an individual line from multiline data. Review the intended format and data references with the owners of the routing or wave-label configuration that consumes the design. A layout change is not by itself a change to when printing runs or proof that a barcode meets an external identification standard. Questions to ask include which information recipients rely on, where date or number presentation differs, and how shared designs are reviewed before a format changes. Listen for indicators such as ambiguous dates, missing transaction values, unreadable printer output, or a design change being mistaken for a print-trigger change.

Test cases:

- `75.10.010.500.160.100` Create document routing layout — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.160.200` View document routing layout — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.160.300` Update document routing layout — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.160.400` Delete document routing layout — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.160.500` Insert text into document routing layout — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure label printers in Dynamics 365 Supply Chain Management (75.10.010.500.170)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Label printers
- Menu item: &mi=Display:WHSSysCorpNetPrinters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/dynamic-printing-selection

Configure and maintain Warehouse management > Setup > Document routing > Label printers for the parent scenario.

Test cases:

- `75.10.010.500.170.100` Create label printer — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.170.200` View label printer — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.170.300` Update label printer — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.170.400` Delete label printer — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure license plate label build configuration in Dynamics 365 Supply Chain Management (75.10.010.500.180)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing> License plate label build configuration
- Menu item: &mi=Display:WHSLicensePlateLabelBuildConfig
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/document-routing-layout-for-license-plates; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing

Configure and maintain Warehouse management > Setup > Document routing > License plate label build configuration for the parent scenario.

Test cases:

- `75.10.010.500.180.100` Create license plate label build configuration — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.180.200` View license plate label build configuration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.180.300` Update license plate label build configuration — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.180.400` Delete license plate label build configuration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.180.500` Add field to license plate label build configuration — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.180.600` Remove field from license plate label build configuration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure printer stock types in Dynamics 365 Supply Chain Management (75.10.010.500.190)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Printer stock types
- Menu item: &mi=Display:WHSPrinterStockType
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/dynamic-printing-selection

A warehouse labeling administrator maintains printer stock types when introducing or changing the label media used by warehouse printers. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Document routing > Printer stock types. Review Printer stock type and Description so that people configuring printers and layouts can recognize the intended paper or label medium, such as a particular label size. The stock type describes the medium a printer uses and the medium a label layout should print on; it is not the printer itself or the label's data design. For example, two label formats that need different paper sizes should not be treated as interchangeable merely because both printers are available. For dynamic printer selection of license plate and container labels, the relevant printer and label layout must have matching stock-type setup. That capability requires Supply Chain Management version 10.0.36 or later; the stock-type reference alone does not establish that the wider printing flow is ready. Coordinate the new reference with the owners of label-printer, layout and default-printer assignments before operational use. If no eligible override, default or fallback printer is found in the documented dynamic-selection flow, no label is printed. Questions to ask include how media compatibility is identified, where different stations use different paper sizes, and who keeps printer and layout assignments aligned. Listen for indicators such as labels sent to incompatible media, similar stock names with different meanings, or a new type that has not been associated with the relevant printers and layouts.

Test cases:

- `75.10.010.500.190.100` Create printer stock type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.190.200` View printer stock type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.190.300` Update printer stock type — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.190.400` Delete printer stock type — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.190.500` Attempt to create a printer stock type without printer stock type — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure wave label layouts in Dynamics 365 Supply Chain Management (75.10.010.500.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing> Wave label layouts
- Menu item: &mi=Display:WHSWaveLabelLayout
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/reprint-and-void-wave-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

A warehouse labeling administrator maintains wave label layouts when labels must be prepared as part of wave processing, before workers complete the associated warehouse work. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Document routing > Wave label layouts. Review Label layout ID and Description to distinguish the intended design, then coordinate its Header section, Body section and Footer section with the person responsible for the Zebra Programming Language content. The layout determines what appears on the label, while the wave label template supplies the layout selection and printing context. Dynamic row settings determine the repeating content and pagination for the chosen design. For example, a container-content design can repeat work-line information, whereas a record-based wave-label design can present one generated label record at a time. Those designs use different data and row arrangements, so their row settings and queries should not be assumed interchangeable. Agree the relevant field references and selection/grouping design before handing the layout to the owners of the consuming wave label template and printer. Creating the layout alone neither adds the printing method to a wave template nor establishes the number of labels for every flow. Questions to ask include which information repeats on a label, where a new page or label is needed, and how carton, pallet or container-content designs differ. Listen for indicators such as clipped repeating lines, unexpected extra pages, or one layout being reused across incompatible wave-label and work-line designs.

Test cases:

- `75.10.010.500.200.100` Create wave label layout — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@labelLayoutID` | `WHSWaveLabelLayout_LabelLayoutId` | Label layout ID | | `@description` | `WHSWaveLabelLayout_Description` | Description |  For Update, `@updatedDescription` is an explicit string bound to `WHSWaveLabelLayout_Description`; `@labelLayoutID` remains the immutable nonempty string selector. Layout command text is not assigned through Description.  ### Create Wave label layouts  Expected result: The new exact-key setup row is read back with the reviewed input values; dependent business processing is not implied.  - 1. Open Display menu item `WHSWaveLabelLayout` from `Warehouse management > Setup > Document routing> Wave label layouts`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Check for an existing row where `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) equal to `@labelLayoutID`. A collision or uncertain identity stops Create without editing an existing row. - 3. Select `SystemDefinedNewButton` (New) to start the source-described new row. - 4. Set `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) to the explicitly supplied `@labelLayoutID`. - 5. Set `WHSWaveLabelLayout_Description` (Description) to the explicitly supplied `@description`. - 6. Select `SystemDefinedSaveButton` (Save) once. Retain any validation error without substituting values or replaying the write. - 7. Leave and reopen this same menu item without changing the legal entity. Locate exactly `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) equal to `@labelLayoutID` and compare `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) against `@labelLayoutID`, `WHSWaveLabelLayout_Description` (Description) against `@description` to the reviewed inputs. Only the same-key matching read-back satisfies persistence; Save alone is not success. Report missing, ambiguous or mismatching rows without another write.
- `75.10.010.500.200.200` View wave label layout — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@labelLayoutID` | `WHSWaveLabelLayout_LabelLayoutId` | Label layout ID | | `@description` | `WHSWaveLabelLayout_Description` | Description |  For Update, `@updatedDescription` is an explicit string bound to `WHSWaveLabelLayout_Description`; `@labelLayoutID` remains the immutable nonempty string selector. Layout command text is not assigned through Description.  ### View Wave label layouts  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WHSWaveLabelLayout` from `Warehouse management > Setup > Document routing> Wave label layouts`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) equal to `@labelLayoutID`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Read `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) against `@labelLayoutID`, `WHSWaveLabelLayout_Description` (Description) against `@description` without editing the selected record. - 4. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `75.10.010.500.200.300` Update wave label layout — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@labelLayoutID` | `WHSWaveLabelLayout_LabelLayoutId` | Label layout ID | | `@description` | `WHSWaveLabelLayout_Description` | Description |  For Update, `@updatedDescription` is an explicit string bound to `WHSWaveLabelLayout_Description`; `@labelLayoutID` remains the immutable nonempty string selector. Layout command text is not assigned through Description.  ### Update Wave label layouts  Expected result: The original exact-key row shows the approved changed values after reopening, with its identity unchanged.  - 1. Open Display menu item `WHSWaveLabelLayout` from `Warehouse management > Setup > Document routing> Wave label layouts`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. For Update, require explicit string `@updatedDescription` for `WHSWaveLabelLayout_Description`; preserve Label layout ID and retain existing label command text unchanged. - 3. Select exactly the existing row where `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) equal to `@labelLayoutID`; capture its before-image. Preserve every business-key component. - 4. Set `WHSWaveLabelLayout_Description` (Description) to the explicitly supplied `@updatedDescription`. - 5. Select `SystemDefinedSaveButton` (Save) once. Retain any validation error without substituting values or replaying the write. - 6. Leave and reopen this same menu item without changing the legal entity. Locate exactly `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) equal to `@labelLayoutID` and compare `WHSWaveLabelLayout_LabelLayoutId` (Label layout ID) against `@labelLayoutID`, `WHSWaveLabelLayout_Description` (Description) against `@updatedDescription` to the reviewed inputs. Only the same-key matching read-back satisfies persistence; Save alone is not success. Report missing, ambiguous or mismatching rows without another write.
- `75.10.010.500.200.400` Delete wave label layout — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.200.500` Insert text into wave label layout — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.200.600` Update wave label layout printer text and pick-label rows — Update wave label layout printer text and pick-label rows. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure wave label templates in Dynamics 365 Supply Chain Management (75.10.010.500.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing> Wave label templates
- Menu item: &mi=Display:WHSWaveLabelTemplate
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/reprint-and-void-wave-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

A warehouse configuration owner maintains wave label templates when deciding how a wave-processing label step should select a label design and printing destination. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Document routing > Wave label templates. Review Label template name, Description, Warehouse and Wave step code together with the corresponding wave template. The wave template must include the waveLabelPrinting method, and its wave step code links the method instance to the intended wave label template. The documented template details associate a Label layout ID with a printer and can use selection criteria for a particular customer or label design. For example, carton and pallet labels can require different templates and layouts rather than one undifferentiated design. For a design that generates wave-label records, Wave label type links the template to the relevant unit-sequence setup. A separate containerization design can leave that type blank to avoid generating wave-label records, so the type is not a universal prerequisite for every wave-label template. Coordinate layout, selection, grouping and printer requirements with their configuration owners; the header alone does not replace the complete wave-method and printing setup. Questions to ask include when labels are needed relative to picking, how different label levels are selected, and which customer-specific designs need separate handling. Listen for indicators such as an unmatched wave step code, an expectation that every design creates wave-label records, or a template pointing to a design intended for a different label level.

Test cases:

- `75.10.010.500.210.100` Create wave label template — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@waveLabelType` is an explicit existing identifier for read-only comparison with `PrintingParametersGroup_WaveLabelTypeId`, not a write to a link.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@labelTemplateName` | `WHSWaveLabelTemplate_LabelTemplateName` | Label template name | | `@description` | `WHSWaveLabelTemplate_LabelTemplateDescription` | Description | | `@warehouse` | `WHSWaveLabelTemplate_InventLocationId` | Warehouse | | `@waveStepCode` | `WHSWaveLabelTemplate_WaveStepCode` | Wave step code |  `@labelTemplateName`, `@warehouse` and `@waveStepCode` are nonempty strings forming the reviewed selection scope; `@warehouse` references an existing warehouse. `@waveLabelType` is an optional existing-identifier comparison against the selected template, never a silent default.  ### Create Wave label templates  Expected result: The new exact-key setup row is read back with the reviewed input values; dependent business processing is not implied.  - 1. Open Display menu item `WHSWaveLabelTemplate` from `Warehouse management > Setup > Document routing> Wave label templates`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Resolve the explicit Warehouse identifier within `@dataAreaId` before any assignment, and preserve the complete Label template name + Warehouse + Wave step code scope. If `@waveLabelType` is supplied for comparison, compare the selected template's `PrintingParametersGroup_WaveLabelTypeId`; do not follow its link or use it as an assignment. - 3. Check for an existing row where `WHSWaveLabelTemplate_LabelTemplateName` (Label template name) equal to `@labelTemplateName` and `WHSWaveLabelTemplate_InventLocationId` (Warehouse) equal to `@warehouse` and `WHSWaveLabelTemplate_WaveStepCode` (Wave step code) equal to `@waveStepCode`. A collision or uncertain identity stops Create without editing an existing row. - 4. Select `SystemDefinedNewButton` (New) to start the source-described new row. - 5. Set `WHSWaveLabelTemplate_LabelTemplateName` (Label template name) to the explicitly supplied `@labelTemplateName`. - 6. Set `WHSWaveLabelTemplate_LabelTemplateDescription` (Description) to the explicitly supplied `@description`. - 7. Set `WHSWaveLabelTemplate_InventLocationId` (Warehouse) to the explicitly supplied `@warehouse`. - 8. Set `WHSWaveLabelTemplate_WaveStepCode` (Wave step code) to the explicitly supplied `@waveStepCode`. - 9. Select `SystemDefinedSaveButton` (Save) once. Retain any validation error without substituting values or replaying the write. - 10. Leave and reopen this same menu item without changing the legal entity. Locate exactly `WHSWaveLabelTemplate_LabelTemplateName` (Label template name) equal to `@labelTemplateName` and `WHSWaveLabelTemplate_InventLocationId` (Warehouse) equal to `@warehouse` and `WHSWaveLabelTemplate_WaveStepCode` (Wave step code) equal to `@waveStepCode` and compare `WHSWaveLabelTemplate_LabelTemplateName` (Label template name) against `@labelTemplateName`, `WHSWaveLabelTemplate_LabelTemplateDescription` (Description) against `@description`, `WHSWaveLabelTemplate_InventLocationId` (Warehouse) against `@warehouse`, `WHSWaveLabelTemplate_WaveStepCode` (Wave step code) against `@waveStepCode` to the reviewed inputs. Only the same-key matching read-back satisfies persistence; Save alone is not success. Report missing, ambiguous or mismatching rows without another write.
- `75.10.010.500.210.200` View wave label template — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@waveLabelType` is an explicit existing identifier for read-only comparison with `PrintingParametersGroup_WaveLabelTypeId`, not a write to a link.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@labelTemplateName` | `WHSWaveLabelTemplate_LabelTemplateName` | Label template name | | `@description` | `WHSWaveLabelTemplate_LabelTemplateDescription` | Description | | `@warehouse` | `WHSWaveLabelTemplate_InventLocationId` | Warehouse | | `@waveStepCode` | `WHSWaveLabelTemplate_WaveStepCode` | Wave step code |  `@labelTemplateName`, `@warehouse` and `@waveStepCode` are nonempty strings forming the reviewed selection scope; `@warehouse` references an existing warehouse. `@waveLabelType` is an optional existing-identifier comparison against the selected template, never a silent default.  ### View Wave label templates  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WHSWaveLabelTemplate` from `Warehouse management > Setup > Document routing> Wave label templates`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `WHSWaveLabelTemplate_LabelTemplateName` (Label template name) equal to `@labelTemplateName` and `WHSWaveLabelTemplate_InventLocationId` (Warehouse) equal to `@warehouse` and `WHSWaveLabelTemplate_WaveStepCode` (Wave step code) equal to `@waveStepCode`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Read `WHSWaveLabelTemplate_LabelTemplateName` (Label template name) against `@labelTemplateName`, `WHSWaveLabelTemplate_LabelTemplateDescription` (Description) against `@description`, `WHSWaveLabelTemplate_InventLocationId` (Warehouse) against `@warehouse`, `WHSWaveLabelTemplate_WaveStepCode` (Wave step code) against `@waveStepCode` without editing the selected record. - 4. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `75.10.010.500.210.300` Update wave label template — Update wave label template details and enumeration grouping. Use only the supplied complete request and exact existing owner/context; preserve unrelated setup. Open the exact existing template in Warehouse management > Setup > Document routing > Wave label templates; capture the header, type, full detail routing and current grouping/query before-image. Confirm the supplied Wave step code is the one used by the separately configured wave method, without changing that method here. Set only explicitly reviewed header/General values. Use a wave label type for wave-label-record enumeration; leave it explicitly blank for the documented containerization design. On Wave label template details add the reviewed detail rows and set Label layout ID, Printer name and Run query. Save using the retained page action. For an explicitly customer-specific detail, select that exact detail's Edit query and set Range: Shipments / Shipments / Account number / supplied account; select OK. For the explicitly selected enumeration design only, open the Action Pane Edit query, add Sorting: Work lines / Work lines / Reference load line id (Record-ID) / Ascending, and select OK. The documentation identifies a grouping-reset confirmation: select Yes only when that reset is part of the reviewed change; otherwise stop without changing grouping. For that enumeration design select Wave label template group; select the Reference field name = Reference load line id row and select Label build ID. Do not apply this scenario-specific grouping when the caller selected containerization. Save the template, leave and reopen it in the same company. Independently reopen detail queries, the template query and grouping dialog; compare the exact header/type, full routing list, account range, sort and Label build ID setting against the selected design.
- `75.10.010.500.210.400` Delete wave label template — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure wave label types in Dynamics 365 Supply Chain Management (75.10.010.500.220)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing> Wave label types
- Menu item: &mi=Display:WHSWaveLabelType
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/reprint-and-void-wave-labels

A warehouse configuration owner maintains wave label types when the labeling design must distinguish levels such as cartons and pallets during wave processing. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Document routing > Wave label types. Review Wave label type and Description so that the people responsible for units and templates can recognize the intended label level. A wave label type links a wave label template to a unit on the unit sequence group lines used by the relevant items. For example, carton and pallet designs can use different types so that the matching templates relate to the appropriate packaging units. The selected unit and its conversions influence how the work quantity relates to generated label records, so a type should not be treated as a fixed number of labels per order. Coordinate the reference with the owners of unit sequence groups and the consuming wave label templates before operational use. The type identifies a label level; layout content, printer choice and number-sequence design are separate setup decisions. Containerization designs that intentionally avoid wave-label records can omit the template's type, so this reference is not required for every wave-label printing scenario. Questions to ask include which packaging levels need separate identification, how units are converted for those levels, and who reviews changes to shared unit/template links. Listen for indicators such as carton and pallet units being confused, unexpected label quantities after a conversion change, or a requirement for record-free container labeling being treated as record-based wave labels.

Test cases:

- `75.10.010.500.220.100` Create wave label type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.220.200` View wave label type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.220.300` Update wave label type — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.220.400` Delete wave label type — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure barcode data application identifiers in Dynamics 365 Supply Chain Management (75.10.010.500.230)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > GS1 > Barcode data application identifiers
- Menu item: &mi=Display:WHSGS1ParsingSetup
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/gs1-barcodes

A logistics manager maintains GS1 application identifiers when the warehouse introduces or reviews label formats that workers will scan in the Warehouse Management mobile app. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > GS1 > Barcode data application identifiers. An application identifier tells the parser what the following data element means, such as an item identifier, batch number or expiration date; this setup interprets incoming barcode data rather than generating or printing labels. Review Application identifier, Description, Fixed length, Length and Type against the formats that trading partners actually provide. Length defines the maximum value length, or the exact expected length when Fixed length is selected; use Fixed length only for identifiers that have predefined lengths under the GS1 specifications. Coordinate variable-length data and separator expectations with the global GS1 settings and the people responsible for scanning equipment. For example, a label carrying both a batch and an expiration date needs definitions that distinguish those data elements before field mappings can use them. Generic mappings and menu-item barcode policies then connect the parsed values to mobile inputs, so review those consumers when an identifier's meaning changes. Create default setup deletes all currently defined application identifiers and replaces them with the standard list; it is a destructive reset, not an additive way to introduce one identifier. Questions to ask include how label formats are agreed with suppliers, who owns nonstandard identifiers, and how existing mappings are reviewed before shared definitions change. Listen for indicators such as batch values interpreted as another data type, inconsistent separators, or a proposed default reset that would erase custom definitions.

Test cases:

- `75.10.010.500.230.100` Create barcode data application identifier — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.230.200` View barcode data application identifier — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.230.300` Update barcode data application identifier — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.230.400` Delete barcode data application identifier — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.010.500.230.500` Create default barcode data application identifier setup — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.

#### Configure barcode data generic setup in Dynamics 365 Supply Chain Management (75.10.010.500.240)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > GS1 > Barcode data generic setup
- Menu item: &mi=Display:WHSGS1GenericSetup
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/gs1-barcodes

A logistics manager configures generic GS1 mappings when agreeing how scanned label data should populate common inputs in warehouse mobile flows. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > GS1 > Barcode data generic setup. Each mapping connects a Field to an Application identifier defined in the application-identifier setup. Field is the actual input field key used by the mobile flow, not the display name that workers see; coordinate the correct key with the implementation owner when the visible label is not sufficient. For example, an item input and a batch input require mappings to the appropriate parsed data elements rather than an assumption that their display labels identify the technical fields. Generic setup normally fills only the input selected when the worker scans, so a barcode containing several values does not by itself populate every available field. A barcode data policy assigned to a particular menu item can provide additional captured values and field-specific mapping overrides; review the generic and policy mappings together. Coordinate identifier definitions, the incoming label format and the target input keys before handing the setup to the people responsible for mobile-flow validation. Create default setup deletes existing generic mappings and loads the standard setup; it replaces the current collection rather than adding a missing mapping without affecting the rest. Questions to ask include how field keys are confirmed for each flow, which inputs should be captured separately or together, and who reviews shared mapping changes. Listen for indicators such as display labels entered as field keys, an expectation that one generic scan fills multiple inputs, or custom mappings at risk from a default reset.

Test cases:

- `75.10.010.500.240.100` View barcode data generic setup — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure barcode data policy in Dynamics 365 Supply Chain Management (75.10.010.500.250)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > GS1 > Barcode data policy
- Menu item: &mi=Display:WHSGS1PolicyTable
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/gs1-barcodes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-user-sessions

A logistics manager configures GS1 barcode data policies when a warehouse mobile flow needs additional values from a single scanned label instead of repeated single-field scans. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > GS1 > Barcode data policy. Review Policy name and Description, then consider Field value capturing method and Auto submit in relation to the intended flow. The generic setup supplies the mapping for the selected input; a policy associated with the relevant mobile device menu item can capture additional fields through its field-key and application-identifier mappings. Field keys must match the actual mobile inputs, not merely their displayed names. Process immediately passes identifier values to the next mobile step and can disrupt a flow that does not expect those values then; Save as default retains values within the menu-item flow for steps that require the mapped fields. Auto submit is available only with Save as default and submits a step automatically only when all its fields are set, not simply because a policy exists. For example, a label containing item, batch and expiration information needs a policy whose mappings and timing match the receiving flow rather than a blanket expectation that every value will be accepted at every step. Review custom policies across the intended flow before operational use because their timing can cause unexpected behavior. Create default setup deletes all currently defined policies and replaces them with the standard set; it is a destructive reset, not a harmless addition of one policy. Questions to ask include which values should be carried to later steps, where worker confirmation remains necessary, and who reviews the effects of changing a shared policy. Listen for indicators such as premature step submission, values appearing at unexpected points in a flow, or custom policies that would be lost by loading defaults.

Test cases:

- `75.10.010.500.250.100` View barcode data policy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure label layout in Dynamics 365 Supply Chain Management (75.10.010.500.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Label layout
- Menu item: WHSLabelLayout
- Functional area: Functional areas > Operations > Procurement > Procurement

Configure the captured Label layout setup surface for the owning scenario. Use only the cached profile controls for `WHSLabelLayout` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `75.10.010.500.710.100` Create label layout — Prerequisite: open the committed Label layout surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Label layout record; no uncaptured persistence outcome beyond Save is asserted.
- `75.10.010.500.710.200` Delete label layout — Prerequisite: open the committed Label layout surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Label layout record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `75.10.010.500.710.300` Update label layout — Prerequisite: open the committed Label layout surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Label layout fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

#### Configure label layout data source in Dynamics 365 Supply Chain Management (75.10.010.500.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Label layout data source
- Menu item: WHSLabelLayoutDataSource
- Functional area: Functional areas > Operations > Procurement > Procurement

Configure the captured Label layout data source setup surface for the owning scenario. Use only the cached profile controls for `WHSLabelLayoutDataSource` and keep the task within configuration setup; transactional warehouse execution remains outside this system process.

Test cases:

- `75.10.010.500.720.010` Inspect visible Label layout data source columns in Dynamics 365 Supply Chain Management — Prerequisite: the Label layout data source page must display at least one record the tester is authorized to inspect. Supply this visible-record context before testing; stop if the list is empty or access is not authorized. This procedure does not select, filter, or open a specific record. Review only the displayed Label layout data source ID, Description, Label layout type, Custom label root table, Join type columns without changing values or asserting a specific record identity.
- `75.10.010.500.720.100` Create label layout data source — Prerequisite: open the committed Label layout data source surface in USMF and use the captured `New` control. Verify one concrete objective: The captured New and Save controls are used to create a Label layout data source record; no uncaptured persistence outcome beyond Save is asserted.
- `75.10.010.500.720.200` Delete label layout data source — Prerequisite: open the committed Label layout data source surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Label layout data source record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `75.10.010.500.720.300` Update label layout data source — Prerequisite: open the committed Label layout data source surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Label layout data source fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.

### Define labeling policies in Dynamics 365 Business Central (75.10.010.501)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/planned-cross-docking
https://learn.microsoft.com/en-us/dynamics365/business-central/warehouse-how-to-cross-dock-items

Define labeling policies in Dynamics 365 Business Central. This scenario describes how to define labeling policies in Dynamics 365 Business Central using Business Central.

### Create purchasing policies in Dynamics 365 Supply Chain Management (75.10.010.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Purchasing policies
- Menu item: &mi=Display:PurchPolicyListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Determine any purchasing policy rules that apply: Image [https://dev.azure.com/BDODigitalDynamicsDemo/602a115c-bf6b-42ea-af58-9f542415bf3c/_apis/wit/attachments/bf8aca63-22eb-46d5-a81e-52db4a1fb1ca?fileName=image.png]

#### Create purchasing policy (75.10.010.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Purchasing policies
- Menu item: &mi=Display:PurchPolicyListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchasing-policies

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Purchasing policies.
- 2. Click New to create a new policy.
- 3. Enter policy details and configure rules as needed.
- 4. Click Save.

Test cases:

- `75.10.010.600.100.100` Create new purchasing policy for requisitions — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Purchasing policies. 2. Click New to create a new policy. 3. Configure the policy for requisitions and click Save.
- `75.10.010.600.100.200` Create new purchasing policy for catalogs — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Purchasing policies. 2. Click New to create a new policy. 3. Configure the policy for catalogs and click Save.
- `75.10.010.600.100.300` Set up category access policy — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Purchasing policies. 2. Select the policy and configure category access rules. - 3. Click Save.
- `75.10.010.600.100.400` Configure approval workflow for purchasing policy — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Purchasing policies. 2. Select the policy and configure approval workflow rules. - 3. Click Save.
- `75.10.010.600.100.500` Edit existing purchasing policy — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Purchasing policies. 2. Select the policy to edit. 3. Click Edit, update details, and click Save.
- `75.10.010.600.100.600` Delete purchasing policy — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Purchasing policies. 2. Select the policy to delete. 3. Click Delete and confirm deletion.
- `75.10.010.600.100.700` Read an existing purchasing policy list entry — Independently review the exact existing purchasing policy list row by requested company and displayed Name. Return actual Name, Description and Active text, comparing only supplied expectations. Do not open an editor, retire the policy, enter a rule dialog or save. Name is a guarded UI locator, not a declared unique database key.

### Create purchasing policies in Dynamics 365 Business Central (75.10.010.601)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Determine any purchasing policy rules that apply: Image [https://dev.azure.com/BDODigitalDynamicsDemo/602a115c-bf6b-42ea-af58-9f542415bf3c/_apis/wit/attachments/bf8aca63-22eb-46d5-a81e-52db4a1fb1ca?fileName=image.png]

### Define vendor rebate approval process in Dynamics 365 Supply Chain Management (75.10.010.650)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements; Procurement and sourcing > Rebate management > Vendor rebate agreements; Procurement and sourcing > Rebate management > Vendor rebates; Procurement and sourcing > Setup > Rebate management > Rebate approval workflow
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates

Vendor rebate approval processes in Dynamics 365 finance and operations apps manage the review and authorization of rebates offered by vendors. The system supports tracking rebate agreements, calculating eligible amounts, and automating approval workflows.

#### Configure vendor rebate approval workflow (75.10.010.650.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate management > Vendor rebates; Procurement and sourcing > Setup > Rebate management > Rebate approval workflow
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Rebate management > Rebate approval workflow.
- 2. Configure the approval workflow for vendor rebates as needed.
- 3. Click Save.

Test cases:

- `75.10.010.650.100.100` Set up vendor rebate approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Rebate management > Rebate approval workflow. 2. Click New to set up a new approval workflow. 3. Configure workflow steps and click Save.
- `75.10.010.650.100.200` Submit vendor rebate for approval — - 1. From the main menu, navigate to Procurement and sourcing > Rebate management > Vendor rebates. 2. Select the rebate to submit. 3. Click Submit for approval.
- `75.10.010.650.100.300` Approve vendor rebate — - 1. From the main menu, navigate to Procurement and sourcing > Rebate management > Vendor rebates. 2. Select the rebate to approve. 3. Click Approve.
- `75.10.010.650.100.400` Reject vendor rebate — - 1. From the main menu, navigate to Procurement and sourcing > Rebate management > Vendor rebates. 2. Select the rebate to reject. 3. Click Reject and enter a reason if required.

#### Maintain vendor rebate agreements (75.10.010.650.225)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements; Procurement and sourcing > Rebate management > Vendor rebate agreements
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

- 1. From the main menu, navigate to Procurement and sourcing > Rebate management > Vendor rebate agreements.
- 2. Add, edit, or delete rebate agreements as needed.
- 3. Click Save.

Test cases:

- `75.10.010.650.225.200` Edit vendor rebate agreement — - 1. From the main menu, navigate to Procurement and sourcing > Rebate management > Vendor rebate agreements. 2. Select the agreement to edit. 3. Click Edit, update details, and click Save.
- `75.10.010.650.225.300` Delete vendor rebate agreement — - 1. From the main menu, navigate to Procurement and sourcing > Rebate management > Vendor rebate agreements. 2. Select the agreement to delete. 3. Click Delete and confirm deletion.
- `75.10.010.650.225.400` Create vendor rebate agreement — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Define rebate agreement header and lines; Click Save.

### Define vendor rebate approval process in Dynamics 365 Business Central (75.10.010.651)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Define vendor rebate approval process in Dynamics 365 Business Central. This scenario describes how to define vendor rebate approval process in Dynamics 365 Business Central using Business Central.

### Define procurement contract policies in Dynamics 365 Supply Chain Management (75.10.010.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Define procurement contract policy ownership and review the contract types available for CLM integration.

#### Review procurement contract types in Dynamics 365 Supply Chain Management (75.10.010.700.910)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > CLM integration > Contract types
- Menu item: CLMIntegrationContractType
- Functional area: Functional areas > Operations > Procurement > Procurement

Review procurement contract types in Dynamics 365 Supply Chain Management is performed by procurement policy owners when the business needs to review or maintain this surface. Open Procurement and sourcing > Setup > CLM integration > Contract types from the home page. Relevant captured information includes Name, Description. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how contract templates are approved, what exceptions change approval ownership, and where integration discrepancies are investigated. Listen for indicators such as unavailable contract types, inconsistent template descriptions, and unclear integration ownership.

Test cases:

- `75.10.010.700.910.100` View contract type — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > CLM integration > Contract types. Use an authorized test context and project-supplied values when a record is required. Objective: View contract type. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `75.10.010.700.910.200` Open in Microsoft Office — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > CLM integration > Contract types. Use an authorized test context and project-supplied values when a record is required. Objective: Open in Microsoft Office. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Define procurement signing/approval limits in Dynamics 365 Supply Chain Management (75.10.010.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Approval workflows; Procurement and sourcing > Setup > Policies > Signing limit policies
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Define signing and approval limits in Procurement for Requisitions and purchase orders. (invoices???)

#### Configure procurement approval limits (75.10.010.800.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Signing limit policies
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchasing-policies

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policies.
- 2. Configure approval limits as needed for users, roles, and financial dimensions.
- 3. Click Save.

Test cases:

- `75.10.010.800.100.100` Set approval limit for user — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policies. 2. Select the user and set the approval limit. 3. Click Save.
- `75.10.010.800.100.200` Set approval limit for role — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policies. 2. Select the role and set the approval limit. 3. Click Save.
- `75.10.010.800.100.300` Set approval limit by financial dimension — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policies. 2. Select the financial dimension and set the approval limit. 3. Click Save.

#### Configure procurement approval workflow (75.10.010.800.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Approval workflows
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchasing-policies

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Approval workflows.
- 2. Configure approval workflow rules as needed.
- 3. Click Save.

Test cases:

- `75.10.010.800.200.100` Create approval workflow for procurement — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Approval workflows. 2. Click New to create a new workflow. 3. Configure workflow steps and click Save.
- `75.10.010.800.200.200` Edit approval workflow for procurement — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Approval workflows. 2. Select the workflow to edit. 3. Click Edit, update details, and click Save.
- `75.10.010.800.200.300` Delete approval workflow for procurement — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Approval workflows. 2. Select the workflow to delete. 3. Click Delete and confirm deletion.

### Define procurement signing/approval limits in Dynamics 365 Business Central (75.10.010.801)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Define signing and approval limits in Procurement for Requisitions and purchase orders. (invoices???)

### Establish lead times in Dynamics 365 Supply Chain Management (75.10.010.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Calendars; Procurement and sourcing > Vendors > All vendors; Product information management > Released products
- Functional area: Functional areas > Operations > Item management > Product information management

Define how lead times are established and where they are stored - Default order settings (Site) and/or Item Coverage (whse)..

#### Maintain item lead times (75.10.010.900.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Released products
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Product information management > Released products.
- 2. Select the product.
- 3. Open Lead time settings and update as needed.
- 4. Click Save.

Test cases:

- `75.10.010.900.100.100` Set default lead time for item — - 1. From the main menu, navigate to Product information management > Released products. 2. Select the product. 3. Open Lead time settings and set the default lead time. 4. Click Save.
- `75.10.010.900.100.200` Edit lead time for item — - 1. From the main menu, navigate to Product information management > Released products. 2. Select the product. 3. Open Lead time settings and edit as needed. - 4. Click Save.

#### Maintain vendor lead times (75.10.010.900.175)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview

- 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors.
- 2. Select the vendor.
- 3. Open Lead time settings and update as needed.
- 4. Click Save.

Test cases:

- `75.10.010.900.175.100` Set lead time for vendor — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Open Lead time settings and set the lead time for the vendor. 4. Click Save.
- `75.10.010.900.175.200` Edit lead time for vendor — - 1. From the main menu, navigate to Procurement and sourcing > Vendors > All vendors. 2. Select the vendor. 3. Open Lead time settings and edit as needed. 4. Click Save.

#### Maintain lead time calendars (75.10.010.900.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Calendars
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning

- 1. From the main menu, navigate to Organization administration > Setup > Calendars.
- 2. Open Lead time calendars to manage calendars for lead time calculations.
- 3. Add, edit, or delete as needed.
- 4. Click Save.

Test cases:

- `75.10.010.900.250.100` Create lead time calendar — - 1. From the main menu, navigate to Organization administration > Setup > Calendars. 2. Click New to create a new lead time calendar. 3. Enter calendar details and click Save.
- `75.10.010.900.250.200` Edit lead time calendar — - 1. From the main menu, navigate to Organization administration > Setup > Calendars. 2. Select the calendar to edit. 3. Click Edit, update details, and click Save.

### Establish lead times in Dynamics 365 Business Central (75.10.010.901)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

Define how lead times are established and where they are stored - Default order settings (Site) and/or Item Coverage (whse)..

### Define allowed vendors in Dynamics 365 Supply Chain Management (75.10.010.950)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Approved vendor list; Procurement and sourcing > Setup > Disallowed vendors; Procurement and sourcing > Setup > Embargoed countries/regions
- Functional area: Functional areas > Operations > Item management

Determine if an approved vendor list is used for qualifying vendors per item. At what level is the qualification (no check, warning only, not allowed)?

#### Maintain approved vendor list (75.10.010.950.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Approved vendor list
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list.
- 2. Add, edit, or remove approved vendors as needed.
- 3. Click Save.

Test cases:

- `75.10.010.950.100.100` Add vendor to approved vendor list — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list. 2. Click New to add a vendor to the approved list. 3. Enter vendor details and click Save.
- `75.10.010.950.100.200` Remove vendor from approved vendor list — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Approved vendor list. 2. Select the vendor to remove. 3. Click Delete and confirm deletion.

#### Maintain disallowed vendors (75.10.010.950.175)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Disallowed vendors
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Disallowed vendors.
- 2. Add, edit, or remove disallowed vendors as needed.
- 3. Click Save.

Test cases:

- `75.10.010.950.175.100` Add vendor to disallowed vendors — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Disallowed vendors. 2. Click New to add a vendor to the disallowed list. 3. Enter vendor details and click Save.
- `75.10.010.950.175.200` Remove vendor from disallowed vendors — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Disallowed vendors. 2. Select the vendor to remove. 3. Click Delete and confirm deletion.

#### Maintain embargoed countries/regions (75.10.010.950.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Embargoed countries/regions
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Embargoed countries/regions.
- 2. Add, edit, or remove embargoed countries or regions as needed.
- 3. Click Save.

Test cases:

- `75.10.010.950.250.100` Add embargoed country/region — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Embargoed countries/regions. 2. Click New to add a country or region to the embargoed list. 3. Enter details and click Save.
- `75.10.010.950.250.200` Remove embargoed country/region — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Embargoed countries/regions. 2. Select the country or region to remove. 3. Click Delete and confirm deletion.

### Define allowed vendors in Dynamics 365 Business Central (75.10.010.951)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

Determine if an approved vendor list is used for qualifying vendors per item. At what level is the qualification (no check, warning only, not allowed)?

### Determine the change order management process for purchase orders in Dynamics 365 Supply Chain Management (75.10.010.955)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders; Procurement and sourcing > Setup > Procurement and sourcing parameters
- Menu item: &mi=Display:SrmParameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/landed-cost-procurement-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates

Change order management in Dynamics 365 finance and operations apps enables controlled modifications to purchase orders after creation, including quantity, price, and delivery date changes. The system supports approval workflows, audit trails, and communication with vendors.

#### Configure purchase order change management (75.10.010.955.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders; Procurement and sourcing > Setup > Procurement and sourcing parameters
- Menu item: &mi=Display:SrmParameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-changes-after-confirmation; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/landed-cost-procurement-parameters; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement and sourcing parameters.
- 2. Open Change management settings and enable as needed.
- 3. Click Save.

Test cases:

- `75.10.010.955.100.100` Enable change management for purchase orders — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement and sourcing parameters. 2. Enable Change management for purchase orders. 3. Click Save.
- `75.10.010.955.100.200` Submit change order for purchase order — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order. 3. Click Submit change order and enter required details. 4. Click Submit.
- `75.10.010.955.100.300` Approve change order for purchase order — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order with a pending change order. - 3. Click Approve to approve the change order.
- `75.10.010.955.100.400` Reject change order for purchase order — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order with a pending change order. - 3. Click Reject to reject the change order.
- `75.10.010.955.100.500` View purchase order change-management parameters — Read only the two actual change-management parameter flags under the existing approved configuration owner. Do not borrow numbering or unrelated parameter sections from the shared physical form.

#### Create and configure purchase transport day in Dynamics 365 Supply Chain Management (75.10.010.955.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Distribution > Purchase transport days
- Menu item: VendCustTransportPoint2Point
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Purchase transport days setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.10.010.955.110.100` Create purchase transport day — Perform the profile-supported operation "Create purchase transport day" for Purchase transport days from the cached VendCustTransportPoint2Point surface; do not infer continuation beyond captured controls.
- `75.10.010.955.110.200` Delete purchase transport day — Perform the profile-supported operation "Delete purchase transport day" for Purchase transport days from the cached VendCustTransportPoint2Point surface; do not infer continuation beyond captured controls.

#### Create and configure purchase order expenditure reviewer in Dynamics 365 Supply Chain Management (75.10.010.955.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Purchase order expenditure reviewers
- Menu item: PurchWorkflowParticipantProviderExpend
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Purchase order expenditure reviewers setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.10.010.955.120.100` Create purchase order expenditure reviewer — Perform the profile-supported operation "Create purchase order expenditure reviewer" for Purchase order expenditure reviewers from the cached PurchWorkflowParticipantProviderExpend surface; do not infer continuation beyond captured controls.
- `75.10.010.955.120.200` View purchase order expenditure reviewer — Perform the profile-supported operation "View purchase order expenditure reviewer" for Purchase order expenditure reviewers from the cached PurchWorkflowParticipantProviderExpend surface; do not infer continuation beyond captured controls.
- `75.10.010.955.120.300` Delete purchase order expenditure reviewer — Perform the profile-supported operation "Delete purchase order expenditure reviewer" for Purchase order expenditure reviewers from the cached PurchWorkflowParticipantProviderExpend surface; do not infer continuation beyond captured controls.

#### Create and configure confirming PO code in Dynamics 365 Supply Chain Management (75.10.010.955.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Purchase orders > Confirming PO codes
- Menu item: ConfirmingPOCodes
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Confirming PO codes setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.10.010.955.130.100` Create confirming PO code — Perform the profile-supported operation "Create confirming PO code" for Confirming PO codes from the cached ConfirmingPOCodes surface; do not infer continuation beyond captured controls.
- `75.10.010.955.130.200` View confirming PO code — Perform the profile-supported operation "View confirming PO code" for Confirming PO codes from the cached ConfirmingPOCodes surface; do not infer continuation beyond captured controls.
- `75.10.010.955.130.300` Delete confirming PO code — Perform the profile-supported operation "Delete confirming PO code" for Confirming PO codes from the cached ConfirmingPOCodes surface; do not infer continuation beyond captured controls.

#### Track purchase order revisions (75.10.010.955.225)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-changes-after-confirmation

- 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders.
- 2. Select the purchase order.
- 3. Click Revisions to track and manage purchase order revisions.

Test cases:

- `75.10.010.955.225.100` View purchase order revision history — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order. 3. Click Revisions and view the revision history.
- `75.10.010.955.225.200` Compare purchase order revisions — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order. 3. Click Revisions and compare different revisions as needed.

### Determine the change order management process for purchase orders in Dynamics 365 Business Central (75.10.010.956)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Determine the change order management process for purchase orders in Dynamics 365 Business Central. This scenario describes how to determine the change order management process for purchase orders in Dynamics 365 Business Central using Business Central.

### Define the review and approval process for purchase agreements in Dynamics 365 Supply Chain Management (75.10.010.960)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements; Procurement and sourcing > Setup > Agreements > Classifications; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement

Purchase agreement review and approval in Dynamics 365 finance and operations apps governs the creation and authorization of long-term procurement contracts with vendors. The system supports workflow-based approvals, compliance checks, and agreement tracking.

#### Configure purchase agreement approval workflow (75.10.010.960.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > All purchase agreements; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows.
- 2. Configure the approval workflow for purchase agreements as needed.
- 3. Click Save.

Test cases:

- `75.10.010.960.100.100` Set up purchase agreement approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows. 2. Click New to set up a new approval workflow for purchase agreements. 3. Configure workflow steps and click Save.
- `75.10.010.960.100.200` Submit purchase agreement for approval — - 1. From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements. 2. Select the purchase agreement to submit. 3. Click Submit for approval.
- `75.10.010.960.100.300` Approve purchase agreement — - 1. From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements. 2. Select the purchase agreement to approve. 3. Click Approve.
- `75.10.010.960.100.400` Reject purchase agreement — - 1. From the main menu, navigate to Procurement and sourcing > Purchase agreements > All purchase agreements. 2. Select the purchase agreement to reject. 3. Click Reject and enter a reason if required.

#### Maintain purchase agreement classifications (75.10.010.960.225)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Agreements > Classifications
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Agreements > Classifications.
- 2. Add, edit, or delete purchase agreement classifications as needed.
- 3. Click Save.

Test cases:

- `75.10.010.960.225.100` Add purchase agreement classification — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Agreements > Classifications. 2. Click New to add a new classification. 3. Enter classification details and click Save.
- `75.10.010.960.225.200` Edit purchase agreement classification — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Agreements > Classifications. 2. Select the classification to edit. 3. Click Edit, update details, and click Save.
- `75.10.010.960.225.300` Delete purchase agreement classification — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Agreements > Classifications. 2. Select the classification to delete. 3. Click Delete and confirm deletion.

### Define the review and approval process for purchase agreements in Dynamics 365 Business Central (75.10.010.961)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Define the review and approval process for purchase agreements in Dynamics 365 Business Central. This scenario describes how to define the review and approval process for purchase agreements in Dynamics 365 Business Central using Business Central.

### Define the review and approval process for purchase orders using workflow in Dynamics 365 Supply Chain Management (75.10.010.965)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement

Purchase order review and approval workflows in Dynamics 365 finance and operations apps automate the authorization of purchase orders, enforcing compliance with organizational policies and approval limits. The system supports multi-level approvals, notifications, and audit trails.

#### Configure purchase order approval workflow (75.10.010.965.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-changes-after-confirmation

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows.
- 2. Configure the approval workflow for purchase orders as needed.
- 3. Click Save.

Test cases:

- `75.10.010.965.100.100` Set up purchase order approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows. 2. Click New to set up a new approval workflow for purchase orders. 3. Configure workflow steps and click Save.
- `75.10.010.965.100.200` Submit purchase order for approval — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order to submit. 3. Click Submit for approval.
- `75.10.010.965.100.300` Approve purchase order — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order to approve. 3. Click Approve.
- `75.10.010.965.100.400` Reject purchase order — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order to reject. 3. Click Reject and enter a reason if required.
- `75.10.010.965.100.500` Escalate purchase order for additional approval — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order to escalate. 3. Click Escalate for additional approval as per workflow rules.

#### Configure purchase order line approval workflow (75.10.010.965.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-changes-after-confirmation

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows.
- 2. Configure the approval workflow for purchase order lines as needed.
- 3. Click Save.

Test cases:

- `75.10.010.965.250.100` Set up purchase order line approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows. 2. Click New to set up a new approval workflow for purchase order lines. 3. Configure workflow steps and click Save.
- `75.10.010.965.250.200` Approve purchase order line — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order and line to approve. 3. Click Approve.
- `75.10.010.965.250.300` Reject purchase order line — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order and line to reject. 3. Click Reject and enter a reason if required.

### Define the review and approval process for purchase orders using workflow in Dynamics 365 Business Central (75.10.010.966)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: See menu path for Open PO lines report(s).

Define the review and approval process for purchase orders using workflow in Dynamics 365 Business Central. This scenario describes how to define the review and approval process for purchase orders using workflow in Dynamics 365 Business Central using Business Central.

### Define the review and approval process for purchase requisitions using workflow in Dynamics 365 Supply Chain Management (75.10.010.970)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement

Purchase requisition review and approval workflows in Dynamics 365 finance and operations apps automate the authorization of purchase requests before they become purchase orders. The system supports configurable approval hierarchies, notifications, and compliance checks.

#### Configure purchase requisition approval workflow (75.10.010.970.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-requisitions-workflow

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows.
- 2. Configure the approval workflow for purchase requisitions as needed.
- 3. Click Save.

Test cases:

- `75.10.010.970.100.100` Set up purchase requisition approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows. 2. Click New to set up a new approval workflow for purchase requisitions. 3. Configure workflow steps and click Save.
- `75.10.010.970.100.200` Submit purchase requisition for approval — - 1. From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions. 2. Select the purchase requisition to submit. 3. Click Submit for approval.
- `75.10.010.970.100.300` Approve purchase requisition — - 1. From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions. 2. Select the purchase requisition to approve. 3. Click Approve.
- `75.10.010.970.100.400` Reject purchase requisition — - 1. From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions. 2. Select the purchase requisition to reject. 3. Click Reject and enter a reason if required.
- `75.10.010.970.100.500` Escalate purchase requisition for additional approval — - 1. From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions. 2. Select the purchase requisition to escalate. 3. Click Escalate for additional approval as per workflow rules.

#### Configure purchase requisition line approval workflow (75.10.010.970.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-requisitions-workflow

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows.
- 2. Configure the approval workflow for purchase requisition lines as needed.
- 3. Click Save.

Test cases:

- `75.10.010.970.250.100` Set up purchase requisition line approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows. 2. Click New to set up a new approval workflow for purchase requisition lines. 3. Configure workflow steps and click Save.
- `75.10.010.970.250.200` Approve purchase requisition line — - 1. From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions. 2. Select the purchase requisition and line to approve. 3. Click Approve.
- `75.10.010.970.250.300` Reject purchase requisition line — - 1. From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions. 2. Select the purchase requisition and line to reject. 3. Click Reject and enter a reason if required.

#### Create and configure purchase requisition permission in Dynamics 365 Supply Chain Management (75.10.010.970.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Purchase requisition permissions
- Menu item: PurchReqAuthorization
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the captured Purchase requisition permissions setup surface to configure setup data for Define the review and approval process for purchase requisitions using workflow in Dynamics 365 Supply Chain Management.

Test cases:

- `75.10.010.970.310.100` View purchase requisition permission — Validate view purchase requisition permission using the profiled setup surface.
- `75.10.010.970.310.200` Record info — Validate record info using the profiled setup surface.
- `75.10.010.970.310.300` Revert — Validate revert using the profiled setup surface.
- `75.10.010.970.310.400` 0 — Validate 0 using the profiled setup surface.
- `75.10.010.970.310.500` Always open for editing — Validate always open for editing using the profiled setup surface.

### Define the review and approval process for purchase requisitions using workflow in Dynamics 365 Business Central (75.10.010.971)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Define the review and approval process for purchase requisitions using workflow in Dynamics 365 Business Central. This scenario describes how to define the review and approval process for purchase requisitions using workflow in Dynamics 365 Business Central using Business Central.

### Define the review and approval process for Request for Quotations (RFQs) using workflow in Dynamics 365 Supply Chain Management (75.10.010.975)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement

RFQ review and approval workflows in Dynamics 365 finance and operations apps manage the process of soliciting, evaluating, and approving vendor quotations. The system supports automated workflows, compliance checks, and documentation of vendor responses.

#### Configure RFQ approval workflow (75.10.010.975.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows.
- 2. Configure the approval workflow for RFQs as needed.
- 3. Click Save.

Test cases:

- `75.10.010.975.100.100` Set up RFQ approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows. 2. Click New to set up a new approval workflow for RFQs. - 3. Configure workflow steps and click Save.
- `75.10.010.975.100.200` Submit RFQ for approval — - 1. From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs. 2. Select the RFQ to submit. 3. Click Submit for approval.
- `75.10.010.975.100.300` Approve RFQ — - 1. From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs. 2. Select the RFQ to approve. 3. Click Approve.
- `75.10.010.975.100.400` Reject RFQ — - 1. From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs. 2. Select the RFQ to reject. 3. Click Reject and enter a reason if required.
- `75.10.010.975.100.500` Escalate RFQ for additional approval — - 1. From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs. 2. Select the RFQ to escalate. 3. Click Escalate for additional approval as per workflow rules.

#### Configure RFQ line approval workflow (75.10.010.975.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Requests for quotations > All RFQs; Procurement and sourcing > Setup > Procurement workflows
- Functional area: Functional areas > Operations > Procurement > Procurement

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows.
- 2. Configure the approval workflow for RFQ lines as needed.
- 3. Click Save.

Test cases:

- `75.10.010.975.250.100` Set up RFQ line approval workflow — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Procurement workflows. 2. Click New to set up a new approval workflow for RFQ lines. 3. Configure workflow steps and click Save.
- `75.10.010.975.250.200` Approve RFQ line — - 1. From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs. 2. Select the RFQ and line to approve. 3. Click Approve.
- `75.10.010.975.250.300` Reject RFQ line — - 1. From the main menu, navigate to Procurement and sourcing > Requests for quotations > All RFQs. 2. Select the RFQ and line to reject. 3. Click Reject and enter a reason if required.

### Define the review and approval process for Request for Quotations (RFQs) using workflow in Dynamics 365 Business Central (75.10.010.976)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Define the review and approval process for Request for Quotations (RFQs) using workflow in Dynamics 365 Business Central. This scenario describes how to define the review and approval process for Request for Quotations (RFQs) using workflow in Dynamics 365 Business Central using Business Central.

## Define accounts payable policies (75.10.015.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.1 Provide sourcing governance and perform category management
- Functional area: Business process catalog > Source to pay

Define accounts payable policies establishes a single, governed rulebook for how your organization receives, validates, approves, pays, and accounts for supplier invoices—covering invoice matching, exceptions, cash discounts, payment methods, prepayments, rebates/allowances, and audit controls so AP is fast, compliant, and predictable.

Scope and objectives

- Standardize AP across legal entities for invoicing, payments, cash discounting, prepayments, supplier rebates/allowances, and exceptions, with clear approval matrices and segregation of duties (SoD).
- Encode policies as system behavior (workflows, tolerances, holds, and validations) in Dynamics 365 Finance to reduce cycle time and errors.

Invoicing policies

- Invoice intake channels and requirements: define accepted channels (EDI/PEPPOL, vendor portal, email/OCR), mandatory header/line data, tax/VAT rules, and duplicate detection. In Dynamics 365 Finance, use invoice matching (two‑way/three‑way/totals) with variance tolerances; breaches route to workflow before posting.
- Matching and tolerances: set price/quantity/total thresholds by category or vendor; use three‑way matching where receiving is required; log and resolve discrepancies before posting.
- Non‑PO invoice policy: strictly limit categories that may bypass matching; enforce specialty approval and SoD; document required supporting evidence.
- Dispute management: define timelines and roles to resolve price/quantity defects and short‑shipments; hold invoices from payment until resolved.

Payment policies

- Payment run cadence and proposal rules: standardize weekly/biweekly runs using payment proposals (due‑date and cash‑discount date logic) with review/approval checkpoints.
- Methods of payment: permit ACH/wire/promissory notes; define positive pay and file formats; restrict checks and mandate treasury review for new methods/partners. Configure Positive Pay and payment types/fees in AP.
- Centralized payments and cross‑company: enable centralized AP where appropriate; set bank validation and reversal policies; log approvals for manual wires.
- Single Payment Requests (ad hoc): prohibit use when a PO is required; enforce privacy/SSPA and anti‑corruption controls; require controller approval for prepayments.

Cash discounting policies

- Terms and calculations: define standard terms, discount bases (tax included/excluded), and treatment of under/over‑payments; permit “outside window” discounts only under defined approvals. Configure “cash discount is calculated including tax” and cash‑discount administration settings.
- Payment selection: use payment proposals to prioritize invoices by discount date, then due date.

Prepayments and advances

- Distinguish prepayment invoices vs. prepayments; require controller approval, proof‑of‑execution after service, and recovery for undelivered goods—no “parking of funds.”

Supplier rebates and trade allowances

- Define eligibility, accrual method, required evidence, approval flow, and settlement cadence; align AP handling with procurement contracts/rebate programs.

Data governance, risk, and compliance

- Vendor master controls: workflow for vendor creation and bank changes, SSPA/privacy prerequisites, sanctions screening, and diversity classifications where required.
- SoD and auditability: dual control for bank edits and payments over threshold; versioned policy repository; retention and traceable approvals (MSApprovals).

KPIs and guardrails

- First‑pass match rate; invoice exception rate; average days to approve; on‑time payment rate; cash discount captured vs. lost; positive pay exceptions; duplicate‑invoice prevention rate; prepayment recovery rate.

High - level process 1) Define policy framework and decision rights (owners, SoD, approval matrices). Publish a versioned AP Policy Handbook and change process.
- 2) Translate policies into system controls: configure matching methods/tolerances, required fields, workflows, and holds in AP.
- 3) Set payment governance: payment proposal criteria, payment methods, positive pay, centralized payments, and reversal rules.
- 4) Establish cash‑discount rules and selection logic; align treasury calendars to capture discounts.
- 5) Define prepayment controls and documentation (controller approvals, POE collection, recovery rules).
- 6) Codify non‑PO invoice exceptions and specialty categories; enforce workflows and documentation.
- 7) Implement vendor governance: onboarding, bank validation workflows, SSPA/privacy sanctions checks.
- 8) Roll out training, supplier guides (invoicing requirements, e‑invoice/EDI specs, positive pay remittance details).
- 9) Monitor and improve: track KPIs, audit exceptions, and refine thresholds; run quarterly policy reviews.

Roles and responsibilities

- AP Manager: owns daily operations, exception queues, and KPI reporting; maintains matching and tolerance policies.
- Controller: owns approval matrices, prepayment and non‑PO exception governance, and audit readiness.
- Treasury: owns payment methods, bank relationships, positive pay, and wire approvals.
- Procurement: aligns invoice requirements to contracts, vendor terms, and rebates; ensures PO integrity and change‑management workflows.
- Risk/Compliance: monitors SoD, sanctions/privacy adherence, and policy enforcement.

Dynamics 365 configuration pointers

- Accounts payable home: vendor payment setup (methods, fees, terms); positive pay; payment proposals; centralized payments; reversals.
- Invoice matching: define totals/two‑way/three‑way matching with variance icons and tolerance thresholds; block posting outside tolerance.
- Payment proposals: select by due date or cash‑discount date; schedule and review prior to posting.
- Cash discounts: configure discount codes/series, tax‑inclusive calculation, and under/over‑payment handling.

Deliverables

- AP Policy Handbook (version‑controlled) and Approval/Signing Limit Matrix; Supplier Invoicing Guide; Payment Methods Playbook; Prepayment & POE Checklist; Matching & Tolerance Matrix; KPIs dashboard (Power BI).

### Define landed cost vendor tolerance policies in Dynamics 365 Supply Chain Management (75.10.015.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure landed cost vendor over and under tolerance policies in Dynamics 365 Supply Chain Management to govern acceptable receipt quantity variances and their handling for vendors.

#### Configure landed cost vendor over and under tolerance groups in Dynamics 365 Supply Chain Management (75.10.015.010.010)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Landed cost
- Products: Supply Chain Management
- Menu path: Landed cost > Over/under setup > Vendor over/under tolerance groups
- Menu item: &mi=Display:ITMOverUnderToleranceGroup_Vend
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/over-under-transactions

Configure and maintain Landed cost > Over/under setup > Vendor over/under tolerance groups for the parent scenario.

Test cases:

- `75.10.015.010.010.100` Create vendor over/under tolerance group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.015.010.010.200` View vendor over/under tolerance group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `75.10.015.010.010.300` Delete vendor over/under tolerance group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define invoicing policies in Dynamics 365 Finance (75.10.015.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Vendor invoice policy violations; Accounts payable > Setup > Accounts payable parameters; Accounts payable > Setup > Vendor invoice policies
- Menu item: &mi=Display:VendParameters
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/research-resolve-exceptions; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/set-up-accounts-payable-invoice-matching-validation; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-invoice-dates; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/automatic-settlement-prioritization; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/set-up-vendor-invoice-policies; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discount-handling-overpayments; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/configure-settlement; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/use-fiscal-data-from-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-3-3; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-4-0; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books; https://learn.microsoft.com/dynamics365/finance/localizations/japan/consolidated-invoice-parameters-setup-accounts-payable; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-transactions-settlement-date; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-fiscal-data-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-intra-community-vat; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-promissory-note-options; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-unrealized-vat; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/emea-bel-journal-reports

#### Configure vendor invoice policies (75.10.015.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries > Vendor invoice policy violations; Accounts payable > Setup > Vendor invoice policies
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/set-up-vendor-invoice-policies

- 1. From the main menu, navigate to Accounts payable > Setup > Vendor invoice policies.
- 2. Configure vendor invoice policy rules as needed.
- 3. Click Save.

Test cases:

- `75.10.015.100.100.100` Create vendor invoice policy rule type — - 1. From the main menu, navigate to Accounts payable > Setup > Vendor invoice policies. 2. Click New to create a new policy rule type. 3. Enter rule details and click Save.
- `75.10.015.100.100.200` Define and assign a vendor invoice policy to organizations — - 1. From the main menu, navigate to Accounts payable > Setup > Vendor invoice policies. 2. Click New to define a new policy. 3. Assign the policy to organizations as needed and click Save.
- `75.10.015.100.100.300` Run policy checks and view Policy violations — - 1. From the main menu, navigate to Accounts payable > Inquiries > Vendor invoice policy violations. 2. Run policy checks and review any violations.

#### Configure invoice matching validation (A/P parameters) (75.10.015.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Accounts payable parameters; Accounts payable > Setup > Vendor invoice policies
- Menu item: &mi=Display:VendParameters
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching; https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/research-resolve-exceptions; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/set-up-accounts-payable-invoice-matching-validation; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-invoice-dates; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/automatic-settlement-prioritization; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/set-up-vendor-invoice-policies; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discount-handling-overpayments; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/configure-settlement; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/use-fiscal-data-from-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-3-3; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-4-0; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books; https://learn.microsoft.com/dynamics365/finance/localizations/japan/consolidated-invoice-parameters-setup-accounts-payable; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-transactions-settlement-date; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-fiscal-data-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-intra-community-vat; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-promissory-note-options; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-unrealized-vat; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/emea-bel-journal-reports

- 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters.
- 2. Configure invoice matching validation settings as needed.
- 3. Click Save.

Test cases:

- `75.10.015.100.200.100` Set default 2â€‘way/3â€‘way matching at legal entity — - 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters. 2. Set the default invoice matching policy to 2-way or 3-way at the legal entity level. 3. Click Save.
- `75.10.015.100.200.200` Configure tolerance percentages/amounts — - 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters. 2. Open Invoice matching settings. 3. Configure tolerance percentages and amounts for invoice matching. 4. Click Save.
- `75.10.015.100.200.300` Override matching policy at vendor/item/category — - 1. From the main menu, navigate to Accounts payable > Setup > Vendor invoice policies. 2. Select the vendor, item, or category to override the matching policy. 3. Set the desired matching policy and click Save.

#### Create and configure charges tolerance in Dynamics 365 Finance (75.10.015.100.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoice matching setup > Charges tolerances
- Menu item: MarkupTolerance_Vend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Charges tolerances surface to create and configure charges tolerance in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.100.210.100` View charges tolerance — Prerequisite: open the cached Charges tolerances page and perform one profile-supported objective: View charges tolerance. Do not infer continuation beyond captured controls.
- `75.10.015.100.210.200` Open in Microsoft Office — Prerequisite: open the cached Charges tolerances page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Create and configure invoice totals tolerance in Dynamics 365 Finance (75.10.015.100.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoice matching setup > Invoice totals tolerances
- Menu item: VendTotalPriceTolerance
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Invoice totals tolerances surface to create and configure invoice totals tolerance in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.100.220.100` Create invoice totals tolerance — Prerequisite: open the cached Invoice totals tolerances page and perform one profile-supported objective: Create invoice totals tolerance. Do not infer continuation beyond captured controls.
- `75.10.015.100.220.200` View invoice totals tolerance — Prerequisite: open the cached Invoice totals tolerances page and perform one profile-supported objective: View invoice totals tolerance. Do not infer continuation beyond captured controls.
- `75.10.015.100.220.300` Delete invoice totals tolerance — Prerequisite: open the cached Invoice totals tolerances page and perform one profile-supported objective: Delete invoice totals tolerance. Do not infer continuation beyond captured controls.

#### Create and configure matching policy in Dynamics 365 Finance (75.10.015.100.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoice matching setup > Matching policy
- Menu item: PurchLineMatchingPolicy
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Matching policy surface to create and configure matching policy in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.100.230.100` View matching policy — Prerequisite: open the cached Matching policy page and perform one profile-supported objective: View matching policy. Do not infer continuation beyond captured controls.
- `75.10.015.100.230.200` Add — Prerequisite: open the cached Matching policy page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `75.10.015.100.230.300` OK — Prerequisite: open the cached Matching policy page and perform one profile-supported objective: OK. Do not infer continuation beyond captured controls.
- `75.10.015.100.230.400` Delete matching policy — Prerequisite: open the cached Matching policy page and perform one profile-supported objective: Delete matching policy. Do not infer continuation beyond captured controls.

#### Create and configure price tolerance in Dynamics 365 Finance (75.10.015.100.240)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoice matching setup > Price tolerances
- Menu item: PurchPriceTolerance
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Price tolerances surface to create and configure price tolerance in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.100.240.100` Create price tolerance — Prerequisite: open the cached Price tolerances page and perform one profile-supported objective: Create price tolerance. Do not infer continuation beyond captured controls.
- `75.10.015.100.240.200` View price tolerance — Prerequisite: open the cached Price tolerances page and perform one profile-supported objective: View price tolerance. Do not infer continuation beyond captured controls.
- `75.10.015.100.240.300` Delete price tolerance — Prerequisite: open the cached Price tolerances page and perform one profile-supported objective: Delete price tolerance. Do not infer continuation beyond captured controls.

#### Set invoice posting/validation behavior (A/P parameters) (75.10.015.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Accounts payable parameters
- Menu item: &mi=Display:VendParameters
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching; https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/research-resolve-exceptions; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/set-up-accounts-payable-invoice-matching-validation; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-invoice-dates; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/automatic-settlement-prioritization; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/set-up-vendor-invoice-policies; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discount-handling-overpayments; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/configure-settlement; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/use-fiscal-data-from-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-3-3; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-4-0; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books; https://learn.microsoft.com/dynamics365/finance/localizations/japan/consolidated-invoice-parameters-setup-accounts-payable; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-transactions-settlement-date; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-fiscal-data-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-intra-community-vat; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-promissory-note-options; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-unrealized-vat; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/emea-bel-journal-reports

- 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters.
- 2. Configure invoice posting and validation behavior as needed.
- 3. Click Save.

Test cases:

- `75.10.015.100.300.100` Control Post invoice with discrepancies setting — - 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters. 2. Open Invoice matching settings. 3. Set the Post invoice with discrepancies option as required. 4. Click Save.
- `75.10.015.100.300.200` Control Automatically update invoice header status — - 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters. 2. Open Invoice matching settings. 3. Set the Automatically update invoice header status option as required. 4. Click Save.

#### Create and configure post recurring invoice in Dynamics 365 Finance (75.10.015.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoices > Recurring invoices > Post pending vendor recurring invoices
- Menu item: VendRecurrenceInvoiceGroup
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Post recurring invoices setup surface to configure setup data for Define invoicing policies in Dynamics 365 Finance.

Test cases:

- `75.10.015.100.310.100` View post recurring invoice — Validate view post recurring invoice using the profiled setup surface.
- `75.10.015.100.310.200` Totals — Validate totals using the profiled setup surface.
- `75.10.015.100.310.300` Post and transfer — Validate post and transfer using the profiled setup surface.

#### Create and configure vendor invoice template in Dynamics 365 Finance (75.10.015.100.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoices > Recurring invoices > Vendor invoice templates
- Menu item: VendInvoiceTemplate
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Vendor invoice templates setup surface to configure setup data for Define invoicing policies in Dynamics 365 Finance.

Test cases:

- `75.10.015.100.320.100` Create vendor invoice template — Validate create vendor invoice template using the profiled setup surface.
- `75.10.015.100.320.200` View vendor invoice template — Validate view vendor invoice template using the profiled setup surface.
- `75.10.015.100.320.300` Copy — Validate copy using the profiled setup surface.
- `75.10.015.100.320.400` Charges — Validate charges using the profiled setup surface.
- `75.10.015.100.320.500` Assigned Vendors — Validate assigned vendors using the profiled setup surface.

#### Create and configure vendor posting profile in Dynamics 365 Finance (75.10.015.100.330)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Vendor posting profiles
- Menu item: VendPosting
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Vendor posting profiles setup surface to configure setup data for Define invoicing policies in Dynamics 365 Finance.

Test cases:

- `75.10.015.100.330.100` Create vendor posting profile — Validate create vendor posting profile using the profiled setup surface.
- `75.10.015.100.330.200` Record info — Validate record info using the profiled setup surface.
- `75.10.015.100.330.300` Read mode — Validate read mode using the profiled setup surface.
- `75.10.015.100.330.400` Revert — Validate revert using the profiled setup surface.
- `75.10.015.100.330.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure vendor invoice policy rule types in Dynamics 365 Finance (75.10.015.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Policy setup > Vendor invoice policy rule types
- Menu item: &mi=Display:VendInvoicePolicyRuleType
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Create a vendor invoice policy rule type from the captured grid columns. During discovery, ask which control objective each rule represents, who governs query selection, and how rule types are assigned to policies. Listen for duplicate rule purposes, unclear document scope, or query ownership gaps.

Test cases:

- `75.10.015.100.400.100` Create a vendor invoice policy rule type — Use only the captured New, grid-column, and Save controls.

#### Create and configure automatic charge in Dynamics 365 Finance (75.10.015.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Charges setup > Automatic charges
- Menu item: MarkupAutoSetup_Vend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Auto charges profile to maintain the automatic charge setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.100.910.100` Create automatic charge — Perform the profile-supported operation 'Create automatic charge' for Auto charges. Do not infer continuation beyond captured controls.
- `75.10.015.100.910.200` View automatic charge — Perform the profile-supported operation 'View automatic charge' for Auto charges. Do not infer continuation beyond captured controls.
- `75.10.015.100.910.300` Add — Perform the profile-supported operation 'Add' for Auto charges. Do not infer continuation beyond captured controls.
- `75.10.015.100.910.400` Remove — Perform the profile-supported operation 'Remove' for Auto charges. Do not infer continuation beyond captured controls.
- `75.10.015.100.910.500` Delete automatic charge — Perform the profile-supported operation 'Delete automatic charge' for Auto charges. Do not infer continuation beyond captured controls.

#### Create and configure charges code in Dynamics 365 Finance (75.10.015.100.920)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Charges setup > Charges code
- Menu item: MarkupTable_Vend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Charges codes profile to maintain the charges code setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.100.920.100` Create charges code — Perform the profile-supported operation 'Create charges code' for Charges codes. Do not infer continuation beyond captured controls.
- `75.10.015.100.920.200` View charges code — Perform the profile-supported operation 'View charges code' for Charges codes. Do not infer continuation beyond captured controls.
- `75.10.015.100.920.300` Translations — Perform the profile-supported operation 'Translations' for Charges codes. Do not infer continuation beyond captured controls.
- `75.10.015.100.920.400` External codes — Perform the profile-supported operation 'External codes' for Charges codes. Do not infer continuation beyond captured controls.
- `75.10.015.100.920.500` Delete charges code — Perform the profile-supported operation 'Delete charges code' for Charges codes. Do not infer continuation beyond captured controls.

#### Maintain post recurring invoice in Dynamics 365 Finance (75.10.015.100.930)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Recurring invoices > Post pending vendor recurring invoices
- Menu item: VendRecurrenceInvoiceGroup
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Post recurring invoices profile to maintain the post recurring invoice setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.100.930.100` Update post recurring invoice — Perform the profile-supported operation 'Update post recurring invoice' for Post recurring invoices. Do not infer continuation beyond captured controls.
- `75.10.015.100.930.200` View post recurring invoice — Perform the profile-supported operation 'View post recurring invoice' for Post recurring invoices. Do not infer continuation beyond captured controls.
- `75.10.015.100.930.300` Totals — Perform the profile-supported operation 'Totals' for Post recurring invoices. Do not infer continuation beyond captured controls.
- `75.10.015.100.930.400` Post and transfer — Perform the profile-supported operation 'Post and transfer' for Post recurring invoices. Do not infer continuation beyond captured controls.

#### Create and configure vendor invoice template in Dynamics 365 Finance (75.10.015.100.940)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Invoices > Recurring invoices > Vendor invoice templates
- Menu item: VendInvoiceTemplate
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Vendor invoice templates profile to maintain the vendor invoice template setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.100.940.100` Create vendor invoice template — Perform the profile-supported operation 'Create vendor invoice template' for Vendor invoice templates. Do not infer continuation beyond captured controls.
- `75.10.015.100.940.200` View vendor invoice template — Perform the profile-supported operation 'View vendor invoice template' for Vendor invoice templates. Do not infer continuation beyond captured controls.
- `75.10.015.100.940.300` Copy vendor invoice template — Perform the profile-supported operation 'Copy vendor invoice template' for Vendor invoice templates. Do not infer continuation beyond captured controls.
- `75.10.015.100.940.400` Charges — Perform the profile-supported operation 'Charges' for Vendor invoice templates. Do not infer continuation beyond captured controls.
- `75.10.015.100.940.500` Assigned Vendors — Perform the profile-supported operation 'Assigned Vendors' for Vendor invoice templates. Do not infer continuation beyond captured controls.
- `75.10.015.100.940.600` Delete vendor invoice template — Perform the profile-supported operation 'Delete vendor invoice template' for Vendor invoice templates. Do not infer continuation beyond captured controls.

#### Create and configure form note in Dynamics 365 Finance (75.10.015.100.950)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Forms > Form notes
- Menu item: VendFormLetterRemarks
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Form notes profile to maintain the form note setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.100.950.100` Create form note — Perform the profile-supported operation 'Create form note' for Form notes. Do not infer continuation beyond captured controls.
- `75.10.015.100.950.200` View form note — Perform the profile-supported operation 'View form note' for Form notes. Do not infer continuation beyond captured controls.
- `75.10.015.100.950.300` Delete form note — Perform the profile-supported operation 'Delete form note' for Form notes. Do not infer continuation beyond captured controls.

#### Maintain form setup in Dynamics 365 Finance (75.10.015.100.960)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Forms > Form setup
- Menu item: VendFormletterParameters
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Form setup profile to maintain the form setup setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.100.960.100` Update form setup — Perform the profile-supported operation 'Update form setup' for Form setup. Do not infer continuation beyond captured controls.
- `75.10.015.100.960.200` View form setup — Perform the profile-supported operation 'View form setup' for Form setup. Do not infer continuation beyond captured controls.
- `75.10.015.100.960.300` Print management — Perform the profile-supported operation 'Print management' for Form setup. Do not infer continuation beyond captured controls.

#### Create and configure vendor posting profile in Dynamics 365 Finance (75.10.015.100.970)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Vendor posting profiles
- Menu item: VendPosting
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Vendor posting profiles profile to maintain the vendor posting profile setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.100.970.100` Create vendor posting profile — Perform the profile-supported operation 'Create vendor posting profile' for Vendor posting profiles. Do not infer continuation beyond captured controls.
- `75.10.015.100.970.200` View vendor posting profile — Perform the profile-supported operation 'View vendor posting profile' for Vendor posting profiles. Do not infer continuation beyond captured controls.
- `75.10.015.100.970.300` Open Profile in Excel — Perform the profile-supported operation 'Open Profile in Excel' for Vendor posting profiles. Do not infer continuation beyond captured controls.
- `75.10.015.100.970.400` Add — Perform the profile-supported operation 'Add' for Vendor posting profiles. Do not infer continuation beyond captured controls.
- `75.10.015.100.970.500` Remove — Perform the profile-supported operation 'Remove' for Vendor posting profiles. Do not infer continuation beyond captured controls.
- `75.10.015.100.970.600` Delete vendor posting profile — Perform the profile-supported operation 'Delete vendor posting profile' for Vendor posting profiles. Do not infer continuation beyond captured controls.

#### Create and configure form setup in Dynamics 365 Supply Chain Management (75.10.015.100.980)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Forms > Form setup
- Menu item: PurchFormLetterParameters
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Create and configure form setup in Dynamics 365 Supply Chain Management is performed by the administrators responsible for Form setup when the business needs to review or maintain this surface. Open Procurement and sourcing > Setup > Forms > Form setup from the home page. Relevant captured information includes External item description, Include both name and description, Print product dimensions, Product dimension separator. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of External item description, Include both name and description, Print product dimensions, Product dimension separator is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent External item description, Include both name and description, Print product dimensions, Product dimension separator values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `75.10.015.100.980.100` Update form setup — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > Forms > Form setup. Use an authorized test context and project-supplied values when a record is required. Objective: Update form setup. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `75.10.015.100.980.200` View form setup — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > Forms > Form setup. Use an authorized test context and project-supplied values when a record is required. Objective: View form setup. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `75.10.015.100.980.300` Print management — Start at the Dynamics 365 home page with access to Procurement and sourcing > Setup > Forms > Form setup. Use an authorized test context and project-supplied values when a record is required. Objective: Print management. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Define invoicing policies in Dynamics 365 Business Central (75.10.015.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Define invoicing policies in Dynamics 365 Business Central. This scenario describes how to define invoicing policies in Dynamics 365 Business Central using Business Central.

### Defining payment policies in Dynamics 365 Finance (75.10.015.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal; Accounts payable > Payments > Payment journal; Accounts payable > Payments setup  > Terms of payment; Accounts payable > Setup > Accounts payable parameters; Accounts payable > Setup > Payment > Methods of payment; Accounts payable > Setup > Payment > Payment days; Accounts payable > Setup > Payment > Payment schedules; Accounts payable > Setup > Payment > Terms of payment; Accounts payable > Setup > Payment > Vendor groups; Accounts payable > Setup > Payment > Vendor payment proposal automation; Accounts payable > Vendors > All vendors; Electronic reporting > Repositories > Global; Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: $mi=LedgerJournalTable5; &mi=Display:VendParameters; &mi=Display:VendTableListPage; &mi=PaymTermLTMLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/research-resolve-exceptions; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/set-up-accounts-payable-invoice-matching-validation; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-invoice-dates; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/automatic-settlement-prioritization; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/set-up-vendor-invoice-policies; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discount-handling-overpayments; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/configure-settlement; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/europe/use-fiscal-data-from-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-3-3; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-4-0; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books; https://learn.microsoft.com/dynamics365/finance/localizations/japan/consolidated-invoice-parameters-setup-accounts-payable; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-transactions-settlement-date; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-fiscal-data-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-intra-community-vat; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-promissory-note-options; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-unrealized-vat; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/emea-bel-journal-reports; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

Defining payment policies in Dynamics 365 Finance encompasses setting rules for how and when supplier payments are processed. This includes establishing payment terms (e.g., net 30), payment methods (ACH, check, wire), approval requirements, batch processing schedules, and compliance with regulatory and audit controls. The system enables automated payment runs, positive pay file generation, segregation of duties, and integration with banking platforms. Payment policies also cover exception handling for failed payments, manual payments, and recurring payments. The objective is to ensure timely, accurate, and secure disbursement of funds, minimize risk, and maintain auditability.

#### Maintain terms of payment (75.10.015.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/define-vendor-payment-terms

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Terms of payment.
- 2. Add, edit, or delete terms of payment as needed.
- 3. Click Save.

Test cases:

- `75.10.015.200.100.020` Create terms of payment — - 1. From the main menu, navigate to Accounts payable > Payments > Payment journal. 2. Select the payment journal line. 3. Change the method of payment and click Save.
- `75.10.015.200.100.100` Update terms of payment — - 1. From the main menu, navigate to Accounts payable > Payments > Payment journal. 2. Select the payment journal line. 3. Clear the method of payment assignment and click Save.

#### Configure the tax application for terms of payment (75.10.015.200.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments setup  > Terms of payment
- Menu item: &mi=PaymTermLTMLTMTaxApplicationRelation
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-tax-application

You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

Test cases:

- `75.10.015.200.110.100` Create a tax application record for a term of payment — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `75.10.015.200.110.200` Edit a tax application record for a term of payment — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.
- `75.10.015.200.110.300` Delete a tax application record for a term of payment — You can register fiscal codes to identify finance entities on the file reports that are required by fiscal authorities.

#### Maintain payment days (75.10.015.200.125)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Payment days
- Functional area: Functional areas > Finance > Accounting > Accounting

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment days.
- 2. Add, edit, or delete payment days as needed.
- 3. Click Save.

Test cases:

- `75.10.015.200.125.100` Create payment day — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment days. 2. Click New to create a new payment day. 3. Enter details and click Save.
- `75.10.015.200.125.200` Update payment day — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment days. 2. Select the payment day to update. 3. Click Edit, update details, and click Save.
- `75.10.015.200.125.300` Delete payment day — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment days. 2. Select the payment day to delete. 3. Click Delete and confirm deletion.

#### Maintain payment schedules (75.10.015.200.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Payment schedules
- Functional area: Functional areas > Finance > Accounting > Accounting

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment schedules.
- 2. Add, edit, or delete payment schedules as needed.
- 3. Click Save.

Test cases:

- `75.10.015.200.150.100` Create payment schedule — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment schedules. 2. Click New to create a new payment schedule. 3. Enter details and click Save.
- `75.10.015.200.150.200` Update payment schedule — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment schedules. 2. Select the payment schedule to update. 3. Click Edit, update details, and click Save.
- `75.10.015.200.150.300` Delete payment schedule — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment schedules. 2. Select the payment schedule to delete. 3. Click Delete and confirm deletion.

#### Configure method of payments (75.10.015.200.175)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Methods of payment; Electronic reporting > Repositories > Global
- Functional area: Functional areas > Finance > Accounting > Accounting

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment.
- 2. Add, edit, or delete methods of payment as needed.
- 3. Click Save.

Test cases:

- `75.10.015.200.175.100` Create method of payment (Check) — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Click New to create a new method of payment. 3. Select Check as the type and enter details. 4. Click Save.
- `75.10.015.200.175.200` Create method of payment (ACH/NACHA) (type Electronic; select file format) — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Click New to create a new method of payment. 3. Select Electronic as the type and choose ACH/NACHA file format. 4. Click Save.
- `75.10.015.200.175.300` Import ISO20022 ER configuration (Electronic reporting > Repositories > Global) — - 1. From the main menu, navigate to Electronic reporting > Repositories > Global. - 2. Import the ISO20022 ER configuration as needed.
- `75.10.015.200.175.400` Create method of payment (ISO20022) (set type Electronic; link ER format) — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Click New to create a new method of payment. 3. Select Electronic as the type and link the ISO20022 ER format. 4. Click Save.
- `75.10.015.200.175.500` Create method of payment (SEPA); link SEPA ER format (pain.001) — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Click New to create a new method of payment. 3. Select Electronic as the type and link the SEPA ER format (pain.001). 4. Click Save.
- `75.10.015.200.175.600` Create method of payment (Wire) — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Click New to create a new method of payment. 3. Select Wire as the type and enter details. 4. Click Save.
- `75.10.015.200.175.700` Create method of payment (Credit card) — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Click New to create a new method of payment. 3. Select Credit card as the type and enter details. 4. Click Save.
- `75.10.015.200.175.800` Update method of payment — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Select the method of payment to update. 3. Click Edit, update details, and click Save.
- `75.10.015.200.175.900` Delete method of payment — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Methods of payment. 2. Select the method of payment to delete. 3. Click Delete and confirm deletion.

#### Assign method of payment to vendor (75.10.015.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Vendors > All vendors
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

- 1. From the main menu, navigate to Accounts payable > Vendors > All vendors.
- 2. Select the vendor.
- 3. Open Payment FastTab and assign the method of payment.
- 4. Click Save.

Test cases:

- `75.10.015.200.200.100` Set method of payment on vendor — - 1. From the main menu, navigate to Accounts payable > Vendors > All vendors. 2. Select the vendor. 3. Open Payment FastTab and set the method of payment. 4. Click Save.
- `75.10.015.200.200.200` Change method of payment on vendor — - 1. From the main menu, navigate to Accounts payable > Vendors > All vendors. 2. Select the vendor. 3. Open Payment FastTab and change the method of payment. 4. Click Save.
- `75.10.015.200.200.300` Clear method of payment on vendor (delete assignment) — - 1. From the main menu, navigate to Accounts payable > Vendors > All vendors. 2. Select the vendor. 3. Open Payment FastTab and clear the method of payment assignment. 4. Click Save.

#### Create and configure payment calendar configuration - vendor in Dynamics 365 Finance (75.10.015.200.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Payment calendar configuration
- Menu item: PaymCalendarRuleVendor
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Payment calendar configuration - vendors surface to create and configure payment calendar configuration - vendor in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.210.100` Create payment calendar configuration - vendor — Prerequisite: open the cached Payment calendar configuration - vendors page and perform one profile-supported objective: Create payment calendar configuration - vendor. Do not infer continuation beyond captured controls.
- `75.10.015.200.210.200` View payment calendar configuration - vendor — Prerequisite: open the cached Payment calendar configuration - vendors page and perform one profile-supported objective: View payment calendar configuration - vendor. Do not infer continuation beyond captured controls.
- `75.10.015.200.210.300` Delete payment calendar configuration - vendor — Prerequisite: open the cached Payment calendar configuration - vendors page and perform one profile-supported objective: Delete payment calendar configuration - vendor. Do not infer continuation beyond captured controls.

#### Create and configure payment day in Dynamics 365 Finance (75.10.015.200.220)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Payment days
- Menu item: PaymDay
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Payment days surface to create and configure payment day in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.220.100` Create payment day — Prerequisite: open the cached Payment days page and perform one profile-supported objective: Create payment day. Do not infer continuation beyond captured controls.
- `75.10.015.200.220.200` View payment day — Prerequisite: open the cached Payment days page and perform one profile-supported objective: View payment day. Do not infer continuation beyond captured controls.
- `75.10.015.200.220.300` Add — Prerequisite: open the cached Payment days page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `75.10.015.200.220.400` Remove — Prerequisite: open the cached Payment days page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `75.10.015.200.220.500` Delete payment day — Prerequisite: open the cached Payment days page and perform one profile-supported objective: Delete payment day. Do not infer continuation beyond captured controls.

#### Assign method of payment to vendor group (75.10.015.200.225)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Vendor groups
- Functional area: Functional areas > Finance > Accounting > Accounting

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor groups.
- 2. Select the vendor group.
- 3. Assign the method of payment as needed.
- 4. Click Save.

Test cases:

- `75.10.015.200.225.100` Set method of payment on vendor group — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor groups. 2. Select the vendor group. 3. Set the method of payment and click Save.
- `75.10.015.200.225.200` Change method of payment on vendor group — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor groups. 2. Select the vendor group. 3. Change the method of payment and click Save.
- `75.10.015.200.225.300` Clear method of payment on vendor group — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor groups. 2. Select the vendor group. 3. Clear the method of payment assignment and click Save.

#### Create and configure payment fee in Dynamics 365 Finance (75.10.015.200.230)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Payment fee
- Menu item: VendPaymFee
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Payment fee surface to create and configure payment fee in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.230.100` Create payment fee — Prerequisite: open the cached Payment fee page and perform one profile-supported objective: Create payment fee. Do not infer continuation beyond captured controls.
- `75.10.015.200.230.200` View payment fee — Prerequisite: open the cached Payment fee page and perform one profile-supported objective: View payment fee. Do not infer continuation beyond captured controls.
- `75.10.015.200.230.300` Delete payment fee — Prerequisite: open the cached Payment fee page and perform one profile-supported objective: Delete payment fee. Do not infer continuation beyond captured controls.

#### Create and configure payment schedule in Dynamics 365 Finance (75.10.015.200.240)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Payment schedules
- Menu item: PaymSched
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Payment schedules surface to create and configure payment schedule in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.240.100` Create payment schedule — Prerequisite: open the cached Payment schedules page and perform one profile-supported objective: Create payment schedule. Do not infer continuation beyond captured controls.
- `75.10.015.200.240.200` View payment schedule — Prerequisite: open the cached Payment schedules page and perform one profile-supported objective: View payment schedule. Do not infer continuation beyond captured controls.
- `75.10.015.200.240.300` Delete payment schedule — Prerequisite: open the cached Payment schedules page and perform one profile-supported objective: Delete payment schedule. Do not infer continuation beyond captured controls.

#### Assign method of payment on purchase order (75.10.015.200.250)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Functional area: Functional areas > Finance > Accounting > Accounting

- 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders.
- 2. Select the purchase order.
- 3. Open Header > Payment and assign the method of payment.
- 4. Click Save.

Test cases:

- `75.10.015.200.250.100` Set method of payment on PO header — Set the required value and select Save. This test validates the 'Set method of payment on PO header' operation in the Assign method of payment on purchase order scenario.
- `75.10.015.200.250.200` Change method of payment on PO header — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order. 3. Open Header > Payment and change the method of payment. 4. Click Save.
- `75.10.015.200.250.300` Clear method of payment on PO header — - 1. From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders. 2. Select the purchase order. 3. Open Header > Payment and clear the method of payment assignment. 4. Click Save.

#### Create and configure process automation in Dynamics 365 Finance (75.10.015.200.260)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Process automations
- Menu item: VendPaymProcessScheduleSeries
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Process automations surface to create and configure process automation in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.260.100` View process automation — Prerequisite: open the cached Process automations page and perform one profile-supported objective: View process automation. Do not infer continuation beyond captured controls.
- `75.10.015.200.260.200` Create new process automation — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Create new process automation. Do not infer continuation beyond captured controls.
- `75.10.015.200.260.300` Initialize process automations — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Initialize process automations. Do not infer continuation beyond captured controls.
- `75.10.015.200.260.400` Edit — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Edit. Do not infer continuation beyond captured controls.
- `75.10.015.200.260.500` View occurrences — Prerequisite: open the cached Process automations page and perform one profile-supported objective: View occurrences. Do not infer continuation beyond captured controls.

#### Create and configure return format error code in Dynamics 365 Finance (75.10.015.200.270)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Return format error codes
- Menu item: BankReturnFormatErrorCodes_W
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Return format error codes surface to create and configure return format error code in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.270.100` View return format error code — Prerequisite: open the cached Return format error codes page and perform one profile-supported objective: View return format error code. Do not infer continuation beyond captured controls.
- `75.10.015.200.270.200` Open in Microsoft Office — Prerequisite: open the cached Return format error codes page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Assign method of payment on vendor payment journal (75.10.015.200.275)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounting > Accounting

- 1. From the main menu, navigate to Accounts payable > Payments > Payment journal.
- 2. Select the payment journal line.
- 3. Assign the method of payment as needed.
- 4. Click Save.

Test cases:

- `75.10.015.200.275.100` Set method of payment on payment journal line — - 1. From the main menu, navigate to Accounts payable > Payments > Payment journal. 2. Select the payment journal line. 3. Set the method of payment and click Save.

#### Create and configure return format status mapping in Dynamics 365 Finance (75.10.015.200.280)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Return format status mapping
- Menu item: VendPaymReconciliationReturnStatus_W
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Return format status mapping surface to create and configure return format status mapping in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.280.100` Create return format status mapping — Prerequisite: open the cached Return format status mapping page and perform one profile-supported objective: Create return format status mapping. Do not infer continuation beyond captured controls.
- `75.10.015.200.280.200` View return format status mapping — Prerequisite: open the cached Return format status mapping page and perform one profile-supported objective: View return format status mapping. Do not infer continuation beyond captured controls.
- `75.10.015.200.280.300` Delete return format status mapping — Prerequisite: open the cached Return format status mapping page and perform one profile-supported objective: Delete return format status mapping. Do not infer continuation beyond captured controls.

#### Create and configure vendor invoice expenditure reviewer in Dynamics 365 Finance (75.10.015.200.290)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Policy setup > Vendor invoice expenditure reviewers
- Menu item: VendInvoiceWorkflowParticipantExpenToken
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Vendor invoice expenditure reviewers surface to create and configure vendor invoice expenditure reviewer in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.015.200.290.100` Create vendor invoice expenditure reviewer — Prerequisite: open the cached Vendor invoice expenditure reviewers page and perform one profile-supported objective: Create vendor invoice expenditure reviewer. Do not infer continuation beyond captured controls.
- `75.10.015.200.290.200` View vendor invoice expenditure reviewer — Prerequisite: open the cached Vendor invoice expenditure reviewers page and perform one profile-supported objective: View vendor invoice expenditure reviewer. Do not infer continuation beyond captured controls.
- `75.10.015.200.290.300` Delete vendor invoice expenditure reviewer — Prerequisite: open the cached Vendor invoice expenditure reviewers page and perform one profile-supported objective: Delete vendor invoice expenditure reviewer. Do not infer continuation beyond captured controls.

#### Assign payment schedule (75.10.015.200.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal; Accounts payable > Setup > Payment > Terms of payment; Accounts payable > Vendors > All vendors
- Menu item: &mi=Display:VendTableListPage
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-copy; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-compensation-customer-vendor-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00015-registration-vendor-vat-id; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-vendor-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-diot-declaration-statement; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00008-vendor-registration-ids; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/create-vendor-account-attach-invoice-declaration-category; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-settle-transactions; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-payment-fee-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/emea-gbr-cis-construction-industry-scheme; https://learn.microsoft.com/dynamics365/finance/localizations/usa/noam-usa-form-1099-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/plan-one-time-vendors-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/add-certification-type-vendor-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/vendors-landed-cost-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supplier-requested-confirmed-dates; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/supply-chain-calendars-master-planning; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-products; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-account; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-vendor-bank-account; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-charges; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-set-up-vendors-customers-items; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Payment schedules.
- 2. Assign payment schedules as needed to vendors, terms, or journals.
- 3. Click Save.

Test cases:

- `75.10.015.200.300.100` Assign schedule on terms of payment — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Terms of payment. 2. Select the term of payment. 3. Assign the payment schedule and click Save.
- `75.10.015.200.300.200` Assign schedule on vendor — - 1. From the main menu, navigate to Accounts payable > Vendors > All vendors. 2. Select the vendor. 3. Assign the payment schedule and click Save.
- `75.10.015.200.300.300` Assign schedule on vendor invoice journal — - 1. From the main menu, navigate to Accounts payable > Invoices > Invoice journal. 2. Select the invoice journal line. 3. Assign the payment schedule and click Save.

#### Create and configure vendor posting profile in Dynamics 365 Finance (75.10.015.200.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Setup > Vendor posting profiles
- Menu item: VendPosting
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Vendor posting profiles setup surface to configure setup data for Defining payment policies in Dynamics 365 Finance.

Test cases:

- `75.10.015.200.310.100` Create vendor posting profile — Validate create vendor posting profile using the profiled setup surface.
- `75.10.015.200.310.200` Record info — Validate record info using the profiled setup surface.
- `75.10.015.200.310.300` Read mode — Validate read mode using the profiled setup surface.
- `75.10.015.200.310.400` Revert — Validate revert using the profiled setup surface.
- `75.10.015.200.310.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure cover page for payments report in Dynamics 365 Finance (75.10.015.200.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Cover page for payments report
- Menu item: VendCoverPageSetup
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Cover page for payments report setup surface to configure setup data for Defining payment policies in Dynamics 365 Finance.

Test cases:

- `75.10.015.200.320.100` View cover page for payments report — Validate view cover page for payments report using the profiled setup surface.
- `75.10.015.200.320.200` Company logo — Validate company logo using the profiled setup surface.
- `75.10.015.200.320.300` Print test — Validate print test using the profiled setup surface.

#### Configure centralized payments (75.10.015.200.325)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Accounts payable parameters; Accounts payable > Setup > Payment > Terms of payment
- Menu item: &mi=Display:VendParameters
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/set-up-centralized-payments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/research-resolve-exceptions; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/set-up-accounts-payable-invoice-matching-validation; https://learn.microsoft.com/dynamics365/finance/accounts-payable/vendor-invoice-dates; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/automatic-settlement-prioritization; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/set-up-vendor-invoice-policies; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discount-handling-overpayments; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/configure-settlement; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/use-fiscal-data-from-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-3-3; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-cfdi-4-0; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-fiscal-books; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-sales-tax-books; https://learn.microsoft.com/dynamics365/finance/localizations/japan/consolidated-invoice-parameters-setup-accounts-payable; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-transactions-settlement-date; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-fiscal-data-invoice-account; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-intra-community-vat; https://learn.microsoft.com/dynamics365/finance/localizations/spain/emea-esp-promissory-note-options; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/apac-tha-unrealized-vat; https://learn.microsoft.com/dynamics365/finance/localizations/thailand/emea-bel-journal-reports

- 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters.
- 2. Open Centralized payments settings and configure as needed.
- 3. Click Save.

Test cases:

- `75.10.015.200.325.100` Enable centralized payments — - 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters. 2. Enable Centralized payments as required. 3. Click Save.
- `75.10.015.200.325.200` Update centralized payment posting options — - 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters. 2. Open Centralized payments settings. 3. Update posting options as needed and click Save.
- `75.10.015.200.325.300` Disable centralized payments — - 1. From the main menu, navigate to Accounts payable > Setup > Accounts payable parameters. 2. Disable Centralized payments as required. 3. Click Save.
- `75.10.015.200.325.400` Create terms of payment — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Terms of payment. 2. Click New to create a new term of payment. 3. Enter details and click Save.

#### Configure vendor payment proposal automation (75.10.015.200.350)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Terms of payment; Accounts payable > Setup > Payment > Vendor payment proposal automation
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/create-vendor-payments-payment-proposal

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor payment proposal automation.
- 2. Configure automation settings as needed.
- 3. Click Save.

Test cases:

- `75.10.015.200.350.100` Create process automation occurrence — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor payment proposal automation. 2. Click New to create a new process automation occurrence. 3. Enter details and click Save.
- `75.10.015.200.350.200` Update process automation occurrence — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor payment proposal automation. 2. Select the occurrence to update. 3. Click Edit, update details, and click Save.
- `75.10.015.200.350.300` Delete process automation occurrence — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Vendor payment proposal automation. 2. Select the occurrence to delete. 3. Click Delete and confirm deletion.
- `75.10.015.200.350.400` Update terms of payment — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Terms of payment. 2. Select the term to update. 3. Click Edit, update details, and click Save.
- `75.10.015.200.350.500` Delete terms of payment — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Terms of payment. 2. Select the term to delete. 3. Click Delete and confirm deletion.

#### Create and configure terms of payment in Dynamics 365 Finance (75.10.015.200.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payment setup > Terms of payment
- Menu item: &mi=Display:PaymTerm
- Functional area: Functional areas > Finance > Accounting > Accounting

Create a payment term and configure its captured Setup values. During discovery, ask how due dates, payment days, schedules, and defaulting should work and who owns changes. Listen for conflicting calendars, broad defaulting, and dependencies on cash discounts or contractual terms.

Test cases:

- `75.10.015.200.400.100` Create a term of payment — Use only the captured New, field, Setup tab, and Save controls.

#### Maintain cover page for payments report in Dynamics 365 Finance (75.10.015.200.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Payment setup > Cover page for payments report
- Menu item: VendCoverPageSetup
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the cached Cover page for payments report profile to maintain the cover page for payments report setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `75.10.015.200.910.100` Update cover page for payments report — Perform the profile-supported operation 'Update cover page for payments report' for Cover page for payments report. Do not infer continuation beyond captured controls.
- `75.10.015.200.910.200` View cover page for payments report — Perform the profile-supported operation 'View cover page for payments report' for Cover page for payments report. Do not infer continuation beyond captured controls.
- `75.10.015.200.910.300` Company logo — Perform the profile-supported operation 'Company logo' for Cover page for payments report. Do not infer continuation beyond captured controls.
- `75.10.015.200.910.400` Print test — Perform the profile-supported operation 'Print test' for Cover page for payments report. Do not infer continuation beyond captured controls.

### Defining payment policies in Dynamics 365 Business Central (75.10.015.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Defining payment policies in Dynamics 365 Business Central. This scenario describes how to defining payment policies in Dynamics 365 Business Central using Business Central.

### Define cash discounting policies in Dynamics 365 Finance (75.10.015.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Cash discounts; Accounts payable > Vendors > All vendors or Accounts receivable > Customers > All customers
- Menu item: $mi=CustTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Defining cash discounting policies in Dynamics 365 Finance involves configuring rules that incentivize early payment to suppliers, such as offering discounts for payments made within a specified period (e.g., 2% 10, net 30). The system allows for automated calculation and application of discounts based on invoice terms, tracks eligibility, and ensures accurate posting of discounts taken. Policies can be tailored per vendor or vendor group, and reporting tools provide visibility into discount utilization and missed opportunities. The aim is to optimize working capital, reduce costs, and strengthen supplier relationships.

#### Maintain Cash discounts (75.10.015.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Cash discounts; Accounts payable > Vendors > All vendors or Accounts receivable > Customers > All customers
- Menu item: $mi=CustTableListPage
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discounts

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Cash discounts.
- 2. Add, edit, or delete cash discounts as needed.
- 3. Click Save.

Test cases:

- `75.10.015.300.100.100` Create cash discount code — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Cash discounts. 2. Click New to create a new cash discount code. 3. Enter details and click Save.
- `75.10.015.300.100.200` Assign cash discount in vendor/customer context — - 1. From the main menu, navigate to Accounts payable > Vendors > All vendors or Accounts receivable > Customers > All customers. 2. Select the vendor or customer. 3. Assign the cash discount code as needed and click Save.

#### Configure cash discount posting accounts (75.10.015.300.175)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Cash discounts
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discounts

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Cash discounts.
- 2. Open Posting accounts and configure as needed.
- 3. Click Save.

Test cases:

- `75.10.015.300.175.100` Set Accounts for automatic transactions and posting priority — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Cash discounts. 2. Open Posting accounts and set accounts for automatic transactions and posting priority. 3. Click Save.

#### Configure cash discount behaviors (75.10.015.300.225)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > Payment > Cash discounts
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/cash-discounts

- 1. From the main menu, navigate to Accounts payable > Setup > Payment > Cash discounts.
- 2. Configure cash discount behaviors as needed.
- 3. Click Save.

Test cases:

- `75.10.015.300.225.100` Enable partialâ€‘payment discounts and admin handling — - 1. From the main menu, navigate to Accounts payable > Setup > Payment > Cash discounts. 2. Enable partial-payment discounts and admin handling as required. - 3. Click Save.

### Define cash discounting policies in Dynamics 365 Business Central (75.10.015.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Define cash discounting policies in Dynamics 365 Business Central. This scenario describes how to define cash discounting policies in Dynamics 365 Business Central using Business Central.

### Define broker policies in Dynamics 365 Finance (75.10.015.350)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Define broker policies in Dynamics 365 Finance groups setup activities for this policy area.

#### Create and configure differential reason in Dynamics 365 Finance (75.10.015.350.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Broker and royalties > Differential reasons
- Menu item: MCRBrokerDifferentialReason
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the captured Differential reasons setup surface to configure setup data for Define broker policies in Dynamics 365 Finance.

Test cases:

- `75.10.015.350.310.100` Create differential reason — Validate create differential reason using the profiled setup surface.
- `75.10.015.350.310.200` View differential reason — Validate view differential reason using the profiled setup surface.
- `75.10.015.350.310.300` Delete differential reason — Validate delete differential reason using the profiled setup surface.

## Define vendor classifications (75.10.050.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Source to pay

### Manage vendor sets in Dynamics 365 Finance (75.10.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > LATAM > Vendors set
- Menu item: &mi=LTMVendAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.

#### Configure vendor sets (75.10.050.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > LATAM > Vendors set
- Menu item: &mi=LTMVendAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: <div><a href="ltm-core-vendors-set">ltm-core-vendors-set</a> </div>

Test cases:

- `75.10.050.100.100.100` Create a vendor set — You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.
- `75.10.050.100.100.200` Edit a vendor set — You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.
- `75.10.050.100.100.300` Delete a vendor set — You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.

#### Configure vendor sets authorized document classes (75.10.050.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > LATAM > Vendors set
- Menu item: &mi=LTMVendAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: <div><a href="ltm-core-vendors-set">ltm-core-vendors-set</a> </div>

Test cases:

- `75.10.050.100.200.100` Add an authorized document class in a vendor set — You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.
- `75.10.050.100.200.200` Remove an authorized document class in a vendor set — You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.

#### Configure vendor sets default document classes (75.10.050.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Setup > LATAM > Vendors set
- Menu item: &mi=LTMVendAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: <div><a href="ltm-core-vendors-set">ltm-core-vendors-set</a> </div>

Test cases:

- `75.10.050.100.300.100` Add a document class as default for specific transactions — You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.
- `75.10.050.100.300.200` Edit a document class as default for specific transactions — You can define which document classes are allowed in transactions for vendors assigned to this vendor set. Additionally, you can predefine default document classes for each transaction type.

## Develop spend strategy (75.10.060.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.1 Provide sourcing governance and perform category management
- Functional area: Business process catalog > Source to pay

Develop spend strategy aligns procurement budgets to business goals, enforces budget control and signing limits, and governs in‑year budget transfers so sourcing and purchasing decisions stay compliant, timely, and cost‑effective.

Scope and objectives This process defines how procurement dollars are planned, approved, and steered across categories, business units, and regions. It codifies the rules for budget authoring and phasing, budget control checks during requisition and purchase order creation, monetary approval thresholds (signing limits), and the mechanics for budget transfers and amendments. Outcomes include predictable spend, higher budget adherence, fewer last‑minute waivers, and faster approvals without sacrificing control.

Core policy levers

- Budget ownership and structure: Define who owns category and cost‑center budgets; align to fiscal calendar, entities, and dimensions (business unit, region, category).
- Spend guardrails: Set signing limits by role, risk, and category; require competitive sourcing or RFQ above thresholds; define change‑order time fences.
- Control mode: Choose hard‑stop (block over‑budget) vs. soft‑warning (allow with justification) with consistent exception handling and audit.
- Transfers and amendments: Permit controlled in‑year moves across cost centers/categories, with pre‑set caps, justification, and approvals.
- Cash discounting and payment timing: Encourage early‑pay where economics are favorable and within cash/working‑capital targets.
- Diversity and sustainability aims: Reserve portions of category budgets or set targets that influence award decisions without breaching policy.

Budgeting model (planning and phasing) Start with a top‑down target by category and business unit, refine bottom‑up with forecast demand (projects, run‑rate, seasonality), and phase monthly or quarterly. Map contract commitments and blanket POs to budgets, and separate controllable OpEx vs. pass‑throughs. Maintain a controlled “contingency” slice for urgent/unplanned demand.

Budget control at point of spend Enable budget checks at requisition, purchase order confirmation, and change order. Controls should evaluate the correct accounting dimensions, recognize pre‑encumbrance/encumbrance where used, and consider open commitments. Define tolerances (for price variances, freight, taxes) and what triggers a re‑approval vs. warning. For centrally negotiated contracts, reserve capacity to reduce approval churn.

Signing limits and approvals Publish a single signing‑limit matrix that considers amount, risk (e.g., non‑standard terms), and category. Drive approvals from category and monetary thresholds, not individual preferences. Require dual approval for high‑risk items (e.g., prepayments, new vendor, non‑PO spend). Enforce Segregation of Duties so requesters cannot approve their own spend or vendor master/bank changes.

Budget transfers and in‑year adjustments Allow controlled transfers between cost centers/categories with:

- Clear reasons (demand shift, price change, project acceleration).
- Caps (e.g., ≤10% of original budget without CFO OK).
- Traceable journal entries, effective dates, and audit trails.
- A quarterly rebasing cadence to avoid constant micro‑moves. Emergency top‑ups should be routed via a short, documented approval path with post‑facto review.

Change‑order and variance governance Define which changes (quantity, price, schedule) require re‑approval and which can be auto‑accepted within tolerances. Log root causes (scope change, supplier lead time, FX) to continuously improve planning and supplier performance.

Data model and analytics Standardize dimensions for budget, commitment, and actuals (entity, BU, cost center, category, supplier). Provide spend dashboards for: budget vs. actuals vs. commitments, forecast‑to‑complete, contract utilization, early‑pay savings, and approval lead times. Track exceptions (over‑budget, rejections, waivers) and drill to transaction.

High - level process

- 1. Define strategy and targets: Set fiscal targets by category/BU, phasing, reserve and contingency rules, and exception policy.
- 2. Allocate and publish budgets: Distribute to owners and load approved amounts with dimensions and phasing.
- 3. Configure controls and limits: Turn on budget control points, tolerances, signing limits, and workflows.
- 4. Execute with control: Run requisitions/POs against budgets; apply sourcing thresholds; use contracts/agreements to preserve rates and capacity.
- 5. Monitor performance: Review budget burn, commitments, and variances; surface at‑risk lines and approval bottlenecks.
- 6. Manage changes: Process budget transfers and amendments; enforce change‑order re‑approvals; document rationale.
- 7. Optimize for value: Capture early‑pay discounts, rebalance categories, and shift spend to preferred/diverse suppliers within policy.
- 8. Review and improve: Quarterly retrospective on policy hits, cycle time, and savings; adjust limits, tolerances, and targets.

Roles and responsibilities

- Chief Procurement Officer: Owns policy, targets, and exception governance; approves large transfers and high‑risk waivers.
- Category Manager: Builds category budgets, monitors burn and savings, drives rebalancing and supplier mix.
- Finance Controller/FP&A: Sets fiscal guardrails, approves budget journals/transfers, ensures accounting integrity and audit trails.
- Procurement Operations: Configures controls, runs approval workflows, and maintains signing‑limit matrices.
- Budget Owners (BU/Cost Center): Plan bottom‑up needs, approve local spend within limits, request in‑year transfers.
- Treasury/AP: Aligns payment timing and cash discount policies with working‑capital goals.

Dynamics 365 configuration pointers

- Budgeting and Budget Control: Define budget models, codes, cycles, and budget control rules at the correct dimension set; enable checks at requisition/PO.
- Procurement policies: Enforce catalog/category access, RFQ thresholds, and re‑approval rules on PO changes.
- Signing limits and workflows: Implement monetary thresholds and conditional logic (category, risk, prepayment) for requisitions, agreements, POs, and change orders.
- Budget transfers: Use budget register entries and transfer journals with workflow, attachments, and effective dates.
- Analytics: Publish Power BI reports for budget vs. actuals vs. commitments, approval SLA, and exception management.

Operational controls and KPIs

- Controls: Hard/soft budget checks at PR/PO, dual approval for high‑risk, SoD on vendor/bank updates, documented budget‑transfer journals, quarterly policy review.
- KPIs: Budget adherence %, commitment coverage %, approval cycle time, waiver rate, % spend under contract, early‑pay savings realized, rework due to change‑order rejections, exception rate (over‑budget attempts), share to preferred/diverse suppliers within target.

Deliverables

- Spend Strategy Playbook (targets, phasing, sourcing thresholds).
- Signing‑Limit Matrix and Approval Routes.
- Budget Control and Tolerance Settings (by category/entity).
- Budget Transfer Policy and Journal Templates.
- Quarterly Spend Review Pack (variance bridges, actions, owners, due dates).

### Create procurement budgets with Dynamics 365 Finance (75.10.060.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries; Budgeting > Setup > Basic budgeting > Budget allocation terms; Budgeting > Setup > Basic budgeting > Budget parameters; Budgeting > Setup > Budgets > Budget codes; Budgeting > Setup > Budgets > Budget cycles; Budgeting > Setup > Budgets > Budget models
- Menu item: $mi=BudgetAllocationTerm; $mi=BudgetCycleTimeSpan; $mi=BudgetModel; $mi=BudgetTransactionCode; $mi=BudgetTransactions
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Maintain budget models (75.10.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budgets > Budget models
- Menu item: $mi=BudgetModel
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget models.
- 2. Add, edit, or delete budget models as needed.
- 3. Click Save.

Test cases:

- `75.10.060.100.100.100` Create budget model — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget models. - 2. Click New to create a new budget model. 3. Enter details and click Save.
- `75.10.060.100.100.200` Update budget model — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget models. - 2. Select the budget model to update. 3. Click Edit, update details, and click Save.
- `75.10.060.100.100.300` Delete budget model — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget models. - 2. Select the budget model to delete. 3. Click Delete and confirm deletion.

#### Maintain budget codes (75.10.060.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budgets > Budget codes
- Menu item: $mi=BudgetTransactionCode
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget codes.
- 2. Add, edit, or delete budget codes as needed.
- 3. Click Save.

Test cases:

- `75.10.060.100.200.100` Create budget code — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget codes. - 2. Click New to create a new budget code. 3. Enter details and click Save.
- `75.10.060.100.200.200` Update budget code — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget codes. - 2. Select the budget code to update. 3. Click Edit, update details, and click Save.
- `75.10.060.100.200.300` Delete budget code — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget codes. - 2. Select the budget code to delete. 3. Click Delete and confirm deletion.

#### Maintain budget cycles (75.10.060.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budgets > Budget cycles
- Menu item: $mi=BudgetCycleTimeSpan
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget cycles.
- 2. Add, edit, or delete budget cycles as needed.
- 3. Click Save.

Test cases:

- `75.10.060.100.300.100` Create budget cycle — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget cycles. - 2. Click New to create a new budget cycle. 3. Enter details and click Save.
- `75.10.060.100.300.200` Update budget cycle — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget cycles. - 2. Select the budget cycle to update. 3. Click Edit, update details, and click Save.
- `75.10.060.100.300.300` Delete budget cycle — - 1. From the main menu, navigate to Budgeting > Setup > Budgets > Budget cycles. - 2. Select the budget cycle to delete. 3. Click Delete and confirm deletion.

#### Maintain dimensions for budgeting (75.10.060.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget parameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget parameters.
- 2. Maintain financial dimensions for budgeting as needed.
- 3. Click Save.

Test cases:

- `75.10.060.100.400.100` Set budgeting dimensions — - 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget parameters. 2. Set the financial dimensions for budgeting and click Save.
- `75.10.060.100.400.200` Change budgeting dimensions — - 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget parameters. 2. Change the financial dimensions for budgeting as needed and click Save.

#### Maintain budget allocation terms (75.10.060.100.475)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget allocation terms
- Menu item: $mi=BudgetAllocationTerm
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget allocation terms.
- 2. Add, edit, or delete allocation terms as needed.
- 3. Click Save.

Test cases:

- `75.10.060.100.475.100` Create budget allocation term — - 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget allocation terms. 2. Click New to create a new allocation term. 3. Enter details and click Save.
- `75.10.060.100.475.200` Update budget allocation term — - 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget allocation terms. 2. Select the allocation term to update. 3. Click Edit, update details, and click Save.
- `75.10.060.100.475.300` Delete budget allocation term — - 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget allocation terms. 2. Select the allocation term to delete. 3. Click Delete and confirm deletion.

#### Configure budget parameters (75.10.060.100.575)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget parameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget parameters.
- 2. Configure budget parameters as needed.
- 3. Click Save.

Test cases:

- `75.10.060.100.575.100` Set budget parameters — - 1. From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget parameters. 2. Set parameters such as default model and transfer options and click Save.

#### Create budget register entries (75.10.060.100.625)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budget-register-entries

- 1. From the main menu, navigate to Budgeting > Budget register entries.
- 2. Add, edit, or delete budget register entries as needed.
- 3. Click Save.

Test cases:

- `75.10.060.100.625.100` Create budget register entry — - 1. From the main menu, navigate to Budgeting > Budget register entries. 2. Click New to create a new budget register entry. 3. Enter details and click Save.
- `75.10.060.100.625.200` Update budget register entry — - 1. From the main menu, navigate to Budgeting > Budget register entries. 2. Select the entry to update. 3. Click Edit, update details, and click Save.
- `75.10.060.100.625.300` Delete budget register entry — - 1. From the main menu, navigate to Budgeting > Budget register entries. 2. Select the entry to delete. 3. Click Delete and confirm deletion.

#### Maintain budgeting parameter set in Dynamics 365 Finance (75.10.060.100.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budgeting parameters
- Menu item: BudgetParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Budgeting parameters form profile to maintain budgeting parameter set in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.060.100.710.100` Update budgeting parameter set — Prerequisite: open the cached Budgeting parameters page and perform one profile-supported objective: Update budgeting parameter set. Do not infer continuation beyond captured controls.
- `75.10.060.100.710.110` Typed Read: Proposed NumberSequencesV2References read — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-number-sequences-budget version: 2.0-grounded-source description: Use when working with the precisely scoped Budgeting number sequences source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55842v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55842v0 ---  # Budgeting number sequences  ## Description  Budget number sequences provide the identifiers used for budget register entries. This setup supports traceable budget documents when approved amounts are entered, transferred, revised, or generated from budget planning. It covers the budget numbering reference rather than the wider budgeting parameters or the financial dimension structure.  Agree the identifier convention and the numbering scope required by the implementation before assigning the sequence. Coordinate the design with the budgeting team and the existing number sequence administration process. Budget models, budget codes, and budgeting dimensions must also be established before budget register entries can be created; numbering does not replace those prerequisites.  Validate with representative budget register entries and confirm that their identifiers follow the assigned sequence without duplicates. Check the reference again when numbering policy or the budget implementation changes, so future documents remain distinguishable from existing budget records.  ## Execution contract  Menu path: `Budgeting > Setup > Basic budgeting > Budgeting parameters > Number sequences` Menu item: `&mi=Display:BudgetParameters`  ### Operation-specific inputs  Resolve the approved environment and company explicitly. Preserve existing execution/publication gates and every operation-specific route or evidence hold. Captured values are examples, not defaults. Omission, false, zero and explicitly permitted null remain distinct. This source review does not authorize execution.  | Retained UI operation | Required inputs | Optional inputs | | --- | --- | --- | | `source:d6689987c55842v0:budget-read` | `@company`, `@referenceLabel`, `@referenceHelp` (strings identifying exactly one existing reference) | `@numberSequenceCode` (string) as expected-value comparison only | | `source:d6689987c55842v0:budget-update` | The same three selectors plus an explicitly approved compatible existing `@numberSequenceCode` (string) | None; do not change other references |  These are assignment inputs, not a new number-sequence definition. Do not require a generic Description or generate a number. The raw reference group is read-only; use only the retained reviewed lookup/application route and verify its parent value. The separately disabled typed-entity proposals retain their own complete `ScopeType`, `ScopeValue`, `DataTypeName` key and `NumberSequenceCode` input. BudgetParameters entity fields do not substitute for that entity's schema; its unresolved public-contract/enum/scope holds remain binding.  Grounding: `docs/kb/d365fo/form-profiles/forms/BudgetParameters.json` (SHA-256 `9416d8add2c68b394970db563a70c4c7b802c442a9aea1729ac69c4670c69224`), corroborated by `docs/kb/d365fo/entities/BudgetParameters.json`. The supporting review ledger retains field-level evidence and unresolved flags; an entity field list is not a write-transport or UI-control contract.  ## Source execution boundaries  These are parameterized future source procedures, not business actions performed during authoring. Require caller-approved environment/company, operation, full identity and explicitly supplied policy/reference values. Captured CCUS, Budg_* codes, blank scopes and All defaults are not approvals. Preserve false/zero/intentional blank versus omission. The accepted Description includes downstream design/review objectives, not permission to generate numbers, test timesheets, post journals or run financial fixtures.  Existing execution gates remain. Inspect actual native authority/editability and fresh row-marking/lookup guidance. A readonly ReferenceGroup is never a raw setter and its child display text cannot bypass it. Selecting/seeing a lookup row does not apply the reference. Never invent OK: use the actual fresh marked-row/first-column submission contract where exposed, then verify the parent value. After a separately approved Save, inspect errors and independently Refresh/reopen the same exact identity; compare requested values and unchanged neighbors. Stop dependent actions on uncertainty without retrying writes.  Typed SOURCE proposals remain disabled pending separate transport/deployment/public inherited contract/permission review and exact-operation approval. A field flag alone does not grant transport acceptance. Every required Long is an independently verified caller reference, not a parsed code, display name, RootTableId or mandatory authoring-time HR query. No ownership, alias, official ID, runtime authority or whole completion is assigned by this source.  ## Explicit inputs  - Explicit legal entity and requested operation Read or Update. - Exact intended Budget reference and its reviewed description; never a row number alone. - For Update, approved existing sequence code plus independently verified reference compatibility and scope. No observed Budg_* value is an approved default. - For the separate disabled entity proposal, independently verified ScopeType, ScopeValue and DataTypeName. UI labels and code prefixes are not DataTypeName or scope resolvers.  ## Budget reference and exact control contract  ```json { "evidence": [ 1, 2, 3, 4, 5, 6, 7, 49, 50 ], "menu": "Display:BudgetParameters", "form": "BudgetParameters", "tab": "NumberSequenceTabPage", "grid": "Grid", "columns": { "referenceLabel": "Reference, read-only", "referenceHelp": "Description, read-only", "NumberSequenceReference_NumberSequenceId": "Number sequence reference group, raw value read-only with HasLookup", "NumberSequenceReference_NumberSequenceId_NumberSequence": "Nested number sequence code input" }, "requiredInputs": [ "Explicit legal entity and requested operation Read or Update.", "Exact intended Budget reference and its reviewed description; never a row number alone.", "For Update, approved existing sequence code plus independently verified reference compatibility and scope. No observed Budg_* value is an approved default.", "For the separate disabled entity proposal, independently verified ScopeType, ScopeValue and DataTypeName. UI labels and code prefixes are not DataTypeName or scope resolvers." ], "lookupObservation": "Main only opened and closed the lookup. It contained codes from multiple modules; presence and prefixes prove neither Budget compatibility nor scope. No row was selected/applied. Returning parent still showed the original code.", "disabledTypedEntityProposal": { "entitySet": "NumberSequencesV2References", "aot": "NumberSequencesReferenceV2Entity", "global": true, "key": [ "ScopeType", "ScopeValue", "DataTypeName" ], "noDataAreaIdKey": true, "scopeType": { "DataArea": 0, "DataAreaFiscalCalender": 1, "LegalEntity": 2, "LegalEntityFiscalCalender": 3, "OperatingUnit": 4, "OperatingUnitType": 5 }, "constraints": { "DataTypeName": "Required String81; API create-only; immutable for an update.", "NumberSequenceCode": "String10; the sole proposed changed field for assignment.", "NumberSequenceScope": "Long, not a company code.", "NumberSequenceDatatype": "Long, not the UI reference label.", "NumberSequenceCodeRecId": "Long, not the number-sequence code string.", "ReuseNumbers": "NoYes No0/Yes1; preserve because reassignment does not authorize changing reuse behavior." }, "read": "After exact metadata, use all three supplied typed key components in a read filter; return code and unchanged identity. A company context is not a substitute for this global entity's scope key.", "update": "Require exactly one matching identity, explicit compatible approved code and reviewed public write contract; propose changing only NumberSequenceCode. Retain all scope/datatype/reference/reuse fields. No Create/Delete or automatic numeric-ID resolution.", "gates": "Proposed transport disabled; public-write/permission review and future business authorization remain. Missing a live business query is not itself an authoring prerequisite. This metadata does not establish a UI-label-to-DataTypeName resolver." } } ```  Canonical shared Read .300 and Update .400 live under existing BudgetParameters109826/75.10.060.100.710. These are shared55799/55842 procedures, not a new owner or duplicate chains. @company/@referenceLabel/@referenceHelp target the same approved reference; @numberSequenceCode is an approved compatible existing code. Number generation/Create/Delete are not part of this source. Broad legacy58010/TMS aliases remain historical, not semantic Budget equivalence.  ### Budget reference read  Operation key: `source:d6689987c55842v0:budget-read`  Expected result: The exact requested company/reference/code is compared; only a separately authorized exact full-reference reopen/readback can establish assignment persistence, without number generation.  - 1. Open BudgetParameters in the requested company, then NumberSequenceTabPage. - 2. Enumerate Grid using fresh pagination state and locate the exact referenceLabel plus referenceHelp. If a target is missing or ambiguous, report that exact selection problem rather than substituting another module reference. - 3. Select the matched current row and read the nested NumberSequenceReference_NumberSequenceId_NumberSequence. Compare the supplied expected code if Read requests a comparison. - 4. Do not modify the parent reference group, reference labels or descriptions. Return reference, description, company, observed code and comparison result without number generation.  ### Budget reference update  Operation key: `source:d6689987c55842v0:budget-update`  Expected result: The exact requested company/reference/code is compared; only a separately authorized exact full-reference reopen/readback can establish assignment persistence, without number generation.  - 1. Read and snapshot the same exact reference, current code and other reference mappings first; require explicit approved replacement and compatibility/scope evidence. - 2. Use the actual parent NumberSequenceReference_NumberSequenceId lookup. The captured lookup is BudgetParameters__NumberSequenceReference_NumberSequenceId_SysTCL with Grid/SysGen_NumberSequence; filter and identify the requested exact code. - 3. Follow the fresh lookup response's selection/application guidance. Opening a lookup or seeing a code is not an applied assignment. Do not write to the read-only raw reference group or a lookup display cell. - 4. Verify the parent nested code now equals the approved code for the same selected reference. Only in a future separately authorized execution, Save, Refresh and reopen the same company/reference to compare the saved code. - 5. Verify other mappings stayed unchanged; report uncertain persistence without retrying number generation or applying a different reference.  ## Exact typed metadata - proposed transport disabled  ```json { "Name": "NumberSequencesV2Reference", "EntityAotName": "NumberSequencesReferenceV2Entity", "RootTableIsGlobal": true, "RootTableId": 24480, "Keys": { "Primary": [ "ScopeType", "ScopeValue", "DataTypeName" ] }, "Fields": { "ScopeType": { "Type": "Enum", "Label": "ScopeType", "EnumType": "NumberSequenceType", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "ScopeValue": { "Type": "String", "Label": "ScopeValue", "MaxLength": 2147483647 }, "DataTypeName": { "Type": "String", "Label": "Element name", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 81 }, "NumberSequenceCode": { "Type": "String", "Label": "Number sequence code", "MaxLength": 10 }, "NumberSequenceScope": { "Type": "Long", "Label": "Number sequence Scope" }, "NumberSequenceDatatype": { "Type": "Long", "Label": "Datatype number sequence properties" }, "NumberSequenceCodeRecId": { "Type": "Long", "Label": "Number sequence code" }, "ReuseNumbers": { "Type": "Enum", "Label": "Reuse numbers", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities" } }, "Relationships": {}, "Enums": { "NumberSequenceType": { "Values": { "DataArea": 0, "DataAreaFiscalCalender": 1, "LegalEntity": 2, "LegalEntityFiscalCalender": 3, "OperatingUnit": 4, "OperatingUnitType": 5 } }, "NoYes": { "Values": { "No": 0, "Yes": 1 } } }, "currentCompany": "CCUS" } ```  ## Narrow proposed typed input/delta contract  ```json { "entitySet": "NumberSequencesV2References", "aot": "NumberSequencesReferenceV2Entity", "global": true, "key": [ "ScopeType", "ScopeValue", "DataTypeName" ], "noDataAreaIdKey": true, "scopeType": { "DataArea": 0, "DataAreaFiscalCalender": 1, "LegalEntity": 2, "LegalEntityFiscalCalender": 3, "OperatingUnit": 4, "OperatingUnitType": 5 }, "constraints": { "DataTypeName": "Required String81; API create-only; immutable for an update.", "NumberSequenceCode": "String10; the sole proposed changed field for assignment.", "NumberSequenceScope": "Long, not a company code.", "NumberSequenceDatatype": "Long, not the UI reference label.", "NumberSequenceCodeRecId": "Long, not the number-sequence code string.", "ReuseNumbers": "NoYes No0/Yes1; preserve because reassignment does not authorize changing reuse behavior." }, "read": "After exact metadata, use all three supplied typed key components in a read filter; return code and unchanged identity. A company context is not a substitute for this global entity's scope key.", "update": "Require exactly one matching identity, explicit compatible approved code and reviewed public write contract; propose changing only NumberSequenceCode. Retain all scope/datatype/reference/reuse fields. No Create/Delete or automatic numeric-ID resolution.", "gates": "Proposed transport disabled; public-write/permission review and future business authorization remain. Missing a live business query is not itself an authoring prerequisite. This metadata does not establish a UI-label-to-DataTypeName resolver." } ```  ### Proposed NumberSequencesV2References read  Operation key: `source:d6689987c55842v0:typed-read`  Expected result: The exact full-key proposed read is source-defined under disabled transport; identity/reference/enum/authority gaps remain explicit and no business persistence is asserted.  - 1. Keep transport disabled. Require the exact complete metadata key, preserving every explicit blank and zero; never broaden a key to the first result. - 2. After exact metadata, use all three supplied typed key components in a read filter; return code and unchanged identity. A company context is not a substitute for this global entity's scope key. - 3. Validate every supplied type/length/enum and independently verified reference. Stop any future dispatch on missing required enum serialization or contradictory public-contract evidence; UI ordinals are not API enum mappings. - 4. After separately approved future dispatch, independently re-read that SAME full key and compare every requested field and untouched before-image. No live query or write was used for this authoring.  ### Proposed NumberSequencesV2References update  Operation key: `source:d6689987c55842v0:typed-update`  Expected result: The exact full-key proposed update is source-defined under disabled transport; identity/reference/enum/authority gaps remain explicit and no business persistence is asserted.  - 1. Keep transport disabled. Require the exact complete metadata key, preserving every explicit blank and zero; never broaden a key to the first result. - 2. Require exactly one matching identity, explicit compatible approved code and reviewed public write contract; propose changing only NumberSequenceCode. Retain all scope/datatype/reference/reuse fields. No Create/Delete or automatic numeric-ID resolution. - 3. Validate every supplied type/length/enum and independently verified reference. Stop any future dispatch on missing required enum serialization or contradictory public-contract evidence; UI ordinals are not API enum mappings. - 4. After separately approved future dispatch, independently re-read that SAME full key and compare every requested field and untouched before-image. No live query or write was used for this authoring.
- `75.10.060.100.710.120` Prepare: Proposed NumberSequencesV2References update — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-number-sequences-budget version: 2.0-grounded-source description: Use when working with the precisely scoped Budgeting number sequences source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55842v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55842v0 ---  # Budgeting number sequences  ## Description  Budget number sequences provide the identifiers used for budget register entries. This setup supports traceable budget documents when approved amounts are entered, transferred, revised, or generated from budget planning. It covers the budget numbering reference rather than the wider budgeting parameters or the financial dimension structure.  Agree the identifier convention and the numbering scope required by the implementation before assigning the sequence. Coordinate the design with the budgeting team and the existing number sequence administration process. Budget models, budget codes, and budgeting dimensions must also be established before budget register entries can be created; numbering does not replace those prerequisites.  Validate with representative budget register entries and confirm that their identifiers follow the assigned sequence without duplicates. Check the reference again when numbering policy or the budget implementation changes, so future documents remain distinguishable from existing budget records.  ## Execution contract  Menu path: `Budgeting > Setup > Basic budgeting > Budgeting parameters > Number sequences` Menu item: `&mi=Display:BudgetParameters`  ### Operation-specific inputs  Resolve the approved environment and company explicitly. Preserve existing execution/publication gates and every operation-specific route or evidence hold. Captured values are examples, not defaults. Omission, false, zero and explicitly permitted null remain distinct. This source review does not authorize execution.  | Retained UI operation | Required inputs | Optional inputs | | --- | --- | --- | | `source:d6689987c55842v0:budget-read` | `@company`, `@referenceLabel`, `@referenceHelp` (strings identifying exactly one existing reference) | `@numberSequenceCode` (string) as expected-value comparison only | | `source:d6689987c55842v0:budget-update` | The same three selectors plus an explicitly approved compatible existing `@numberSequenceCode` (string) | None; do not change other references |  These are assignment inputs, not a new number-sequence definition. Do not require a generic Description or generate a number. The raw reference group is read-only; use only the retained reviewed lookup/application route and verify its parent value. The separately disabled typed-entity proposals retain their own complete `ScopeType`, `ScopeValue`, `DataTypeName` key and `NumberSequenceCode` input. BudgetParameters entity fields do not substitute for that entity's schema; its unresolved public-contract/enum/scope holds remain binding.  Grounding: `docs/kb/d365fo/form-profiles/forms/BudgetParameters.json` (SHA-256 `9416d8add2c68b394970db563a70c4c7b802c442a9aea1729ac69c4670c69224`), corroborated by `docs/kb/d365fo/entities/BudgetParameters.json`. The supporting review ledger retains field-level evidence and unresolved flags; an entity field list is not a write-transport or UI-control contract.  ## Source execution boundaries  These are parameterized future source procedures, not business actions performed during authoring. Require caller-approved environment/company, operation, full identity and explicitly supplied policy/reference values. Captured CCUS, Budg_* codes, blank scopes and All defaults are not approvals. Preserve false/zero/intentional blank versus omission. The accepted Description includes downstream design/review objectives, not permission to generate numbers, test timesheets, post journals or run financial fixtures.  Existing execution gates remain. Inspect actual native authority/editability and fresh row-marking/lookup guidance. A readonly ReferenceGroup is never a raw setter and its child display text cannot bypass it. Selecting/seeing a lookup row does not apply the reference. Never invent OK: use the actual fresh marked-row/first-column submission contract where exposed, then verify the parent value. After a separately approved Save, inspect errors and independently Refresh/reopen the same exact identity; compare requested values and unchanged neighbors. Stop dependent actions on uncertainty without retrying writes.  Typed SOURCE proposals remain disabled pending separate transport/deployment/public inherited contract/permission review and exact-operation approval. A field flag alone does not grant transport acceptance. Every required Long is an independently verified caller reference, not a parsed code, display name, RootTableId or mandatory authoring-time HR query. No ownership, alias, official ID, runtime authority or whole completion is assigned by this source.  ## Explicit inputs  - Explicit legal entity and requested operation Read or Update. - Exact intended Budget reference and its reviewed description; never a row number alone. - For Update, approved existing sequence code plus independently verified reference compatibility and scope. No observed Budg_* value is an approved default. - For the separate disabled entity proposal, independently verified ScopeType, ScopeValue and DataTypeName. UI labels and code prefixes are not DataTypeName or scope resolvers.  ## Budget reference and exact control contract  ```json { "evidence": [ 1, 2, 3, 4, 5, 6, 7, 49, 50 ], "menu": "Display:BudgetParameters", "form": "BudgetParameters", "tab": "NumberSequenceTabPage", "grid": "Grid", "columns": { "referenceLabel": "Reference, read-only", "referenceHelp": "Description, read-only", "NumberSequenceReference_NumberSequenceId": "Number sequence reference group, raw value read-only with HasLookup", "NumberSequenceReference_NumberSequenceId_NumberSequence": "Nested number sequence code input" }, "requiredInputs": [ "Explicit legal entity and requested operation Read or Update.", "Exact intended Budget reference and its reviewed description; never a row number alone.", "For Update, approved existing sequence code plus independently verified reference compatibility and scope. No observed Budg_* value is an approved default.", "For the separate disabled entity proposal, independently verified ScopeType, ScopeValue and DataTypeName. UI labels and code prefixes are not DataTypeName or scope resolvers." ], "lookupObservation": "Main only opened and closed the lookup. It contained codes from multiple modules; presence and prefixes prove neither Budget compatibility nor scope. No row was selected/applied. Returning parent still showed the original code.", "disabledTypedEntityProposal": { "entitySet": "NumberSequencesV2References", "aot": "NumberSequencesReferenceV2Entity", "global": true, "key": [ "ScopeType", "ScopeValue", "DataTypeName" ], "noDataAreaIdKey": true, "scopeType": { "DataArea": 0, "DataAreaFiscalCalender": 1, "LegalEntity": 2, "LegalEntityFiscalCalender": 3, "OperatingUnit": 4, "OperatingUnitType": 5 }, "constraints": { "DataTypeName": "Required String81; API create-only; immutable for an update.", "NumberSequenceCode": "String10; the sole proposed changed field for assignment.", "NumberSequenceScope": "Long, not a company code.", "NumberSequenceDatatype": "Long, not the UI reference label.", "NumberSequenceCodeRecId": "Long, not the number-sequence code string.", "ReuseNumbers": "NoYes No0/Yes1; preserve because reassignment does not authorize changing reuse behavior." }, "read": "After exact metadata, use all three supplied typed key components in a read filter; return code and unchanged identity. A company context is not a substitute for this global entity's scope key.", "update": "Require exactly one matching identity, explicit compatible approved code and reviewed public write contract; propose changing only NumberSequenceCode. Retain all scope/datatype/reference/reuse fields. No Create/Delete or automatic numeric-ID resolution.", "gates": "Proposed transport disabled; public-write/permission review and future business authorization remain. Missing a live business query is not itself an authoring prerequisite. This metadata does not establish a UI-label-to-DataTypeName resolver." } } ```  Canonical shared Read .300 and Update .400 live under existing BudgetParameters109826/75.10.060.100.710. These are shared55799/55842 procedures, not a new owner or duplicate chains. @company/@referenceLabel/@referenceHelp target the same approved reference; @numberSequenceCode is an approved compatible existing code. Number generation/Create/Delete are not part of this source. Broad legacy58010/TMS aliases remain historical, not semantic Budget equivalence.  ### Budget reference read  Operation key: `source:d6689987c55842v0:budget-read`  Expected result: The exact requested company/reference/code is compared; only a separately authorized exact full-reference reopen/readback can establish assignment persistence, without number generation.  - 1. Open BudgetParameters in the requested company, then NumberSequenceTabPage. - 2. Enumerate Grid using fresh pagination state and locate the exact referenceLabel plus referenceHelp. If a target is missing or ambiguous, report that exact selection problem rather than substituting another module reference. - 3. Select the matched current row and read the nested NumberSequenceReference_NumberSequenceId_NumberSequence. Compare the supplied expected code if Read requests a comparison. - 4. Do not modify the parent reference group, reference labels or descriptions. Return reference, description, company, observed code and comparison result without number generation.  ### Budget reference update  Operation key: `source:d6689987c55842v0:budget-update`  Expected result: The exact requested company/reference/code is compared; only a separately authorized exact full-reference reopen/readback can establish assignment persistence, without number generation.  - 1. Read and snapshot the same exact reference, current code and other reference mappings first; require explicit approved replacement and compatibility/scope evidence. - 2. Use the actual parent NumberSequenceReference_NumberSequenceId lookup. The captured lookup is BudgetParameters__NumberSequenceReference_NumberSequenceId_SysTCL with Grid/SysGen_NumberSequence; filter and identify the requested exact code. - 3. Follow the fresh lookup response's selection/application guidance. Opening a lookup or seeing a code is not an applied assignment. Do not write to the read-only raw reference group or a lookup display cell. - 4. Verify the parent nested code now equals the approved code for the same selected reference. Only in a future separately authorized execution, Save, Refresh and reopen the same company/reference to compare the saved code. - 5. Verify other mappings stayed unchanged; report uncertain persistence without retrying number generation or applying a different reference.  ## Exact typed metadata - proposed transport disabled  ```json { "Name": "NumberSequencesV2Reference", "EntityAotName": "NumberSequencesReferenceV2Entity", "RootTableIsGlobal": true, "RootTableId": 24480, "Keys": { "Primary": [ "ScopeType", "ScopeValue", "DataTypeName" ] }, "Fields": { "ScopeType": { "Type": "Enum", "Label": "ScopeType", "EnumType": "NumberSequenceType", "EnumNamespace": "Microsoft.Dynamics.DataEntities" }, "ScopeValue": { "Type": "String", "Label": "ScopeValue", "MaxLength": 2147483647 }, "DataTypeName": { "Type": "String", "Label": "Element name", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 81 }, "NumberSequenceCode": { "Type": "String", "Label": "Number sequence code", "MaxLength": 10 }, "NumberSequenceScope": { "Type": "Long", "Label": "Number sequence Scope" }, "NumberSequenceDatatype": { "Type": "Long", "Label": "Datatype number sequence properties" }, "NumberSequenceCodeRecId": { "Type": "Long", "Label": "Number sequence code" }, "ReuseNumbers": { "Type": "Enum", "Label": "Reuse numbers", "EnumType": "NoYes", "EnumNamespace": "Microsoft.Dynamics.DataEntities" } }, "Relationships": {}, "Enums": { "NumberSequenceType": { "Values": { "DataArea": 0, "DataAreaFiscalCalender": 1, "LegalEntity": 2, "LegalEntityFiscalCalender": 3, "OperatingUnit": 4, "OperatingUnitType": 5 } }, "NoYes": { "Values": { "No": 0, "Yes": 1 } } }, "currentCompany": "CCUS" } ```  ## Narrow proposed typed input/delta contract  ```json { "entitySet": "NumberSequencesV2References", "aot": "NumberSequencesReferenceV2Entity", "global": true, "key": [ "ScopeType", "ScopeValue", "DataTypeName" ], "noDataAreaIdKey": true, "scopeType": { "DataArea": 0, "DataAreaFiscalCalender": 1, "LegalEntity": 2, "LegalEntityFiscalCalender": 3, "OperatingUnit": 4, "OperatingUnitType": 5 }, "constraints": { "DataTypeName": "Required String81; API create-only; immutable for an update.", "NumberSequenceCode": "String10; the sole proposed changed field for assignment.", "NumberSequenceScope": "Long, not a company code.", "NumberSequenceDatatype": "Long, not the UI reference label.", "NumberSequenceCodeRecId": "Long, not the number-sequence code string.", "ReuseNumbers": "NoYes No0/Yes1; preserve because reassignment does not authorize changing reuse behavior." }, "read": "After exact metadata, use all three supplied typed key components in a read filter; return code and unchanged identity. A company context is not a substitute for this global entity's scope key.", "update": "Require exactly one matching identity, explicit compatible approved code and reviewed public write contract; propose changing only NumberSequenceCode. Retain all scope/datatype/reference/reuse fields. No Create/Delete or automatic numeric-ID resolution.", "gates": "Proposed transport disabled; public-write/permission review and future business authorization remain. Missing a live business query is not itself an authoring prerequisite. This metadata does not establish a UI-label-to-DataTypeName resolver." } ```  ### Proposed NumberSequencesV2References read  Operation key: `source:d6689987c55842v0:typed-read`  Expected result: The exact full-key proposed read is source-defined under disabled transport; identity/reference/enum/authority gaps remain explicit and no business persistence is asserted.  - 1. Keep transport disabled. Require the exact complete metadata key, preserving every explicit blank and zero; never broaden a key to the first result. - 2. After exact metadata, use all three supplied typed key components in a read filter; return code and unchanged identity. A company context is not a substitute for this global entity's scope key. - 3. Validate every supplied type/length/enum and independently verified reference. Stop any future dispatch on missing required enum serialization or contradictory public-contract evidence; UI ordinals are not API enum mappings. - 4. After separately approved future dispatch, independently re-read that SAME full key and compare every requested field and untouched before-image. No live query or write was used for this authoring.  ### Proposed NumberSequencesV2References update  Operation key: `source:d6689987c55842v0:typed-update`  Expected result: The exact full-key proposed update is source-defined under disabled transport; identity/reference/enum/authority gaps remain explicit and no business persistence is asserted.  - 1. Keep transport disabled. Require the exact complete metadata key, preserving every explicit blank and zero; never broaden a key to the first result. - 2. Require exactly one matching identity, explicit compatible approved code and reviewed public write contract; propose changing only NumberSequenceCode. Retain all scope/datatype/reference/reuse fields. No Create/Delete or automatic numeric-ID resolution. - 3. Validate every supplied type/length/enum and independently verified reference. Stop any future dispatch on missing required enum serialization or contradictory public-contract evidence; UI ordinals are not API enum mappings. - 4. After separately approved future dispatch, independently re-read that SAME full key and compare every requested field and untouched before-image. No live query or write was used for this authoring.
- `75.10.060.100.710.200` View budgeting parameter set — Review the requested company's existing Budgeting parameters, comparing the captured allocation key, conditionally applicable budget journal and requested transfer/analysis/account-structure settings. Preserve all parameters; numbering is reviewed in the separate exact-reference test case.
- `75.10.060.100.710.300` View Budget number sequence references — Review the exact existing Budget reference and description, its nested sequence code and company context. System references are read-only identities; this case does not create a sequence or assign a code.
- `75.10.060.100.710.400` Update a Budget number sequence assignment — Assign only an explicitly approved compatible existing sequence to one exact Budget reference through the captured lookup. Preserve system reference identity and other mappings; independently reopen to compare the requested assignment.

#### Optional: configure budget planning (75.10.060.100.725)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budget-planning-overview-configuration

- 1. From the main menu, navigate to Budgeting > Setup > Budget planning.
- 2. Configure planning structures, scenarios, stages, and workflows as needed.
- 3. Click Save.

### Create procurement budgets with Dynamics 365 Business Central (75.10.060.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Create procurement budgets with Dynamics 365 Business Central. This scenario describes how to create procurement budgets with Dynamics 365 Business Central using Business Central.

### Define signing limits with Dynamics 365 Finance (75.10.060.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries; Budgeting > Setup > Basic budgeting > Budget parameters; Budgeting > Setup > Basic budgeting > Budget transfer rules; Procurement and sourcing > Setup > Policies > Signing limit parameters; Procurement and sourcing > Setup > Policies > Signing limit policy; Procurement and sourcing > Workflows or Purchase requisitions or Purchase orders
- Menu item: $mi=BudgetAllowTransferRule; $mi=BudgetTransactions
- Functional area: Functional areas > Operations > Procurement > Procurement

The "Define signing limits" scenario in Dynamics 365 Finance allows organizations to establish approval hierarchies and monetary thresholds for procurement transactions. Signing limits are configured based on roles, departments, or individual users, ensuring that purchase requisitions, purchase orders, and budget transfers are routed to the appropriate approvers according to company policy. The system enforces these limits automatically, preventing unauthorized commitments and supporting audit requirements. Approval workflows can be tailored to reflect complex organizational structures, with escalation paths for exceptions and comprehensive logging of approval actions for compliance and reporting.

#### Configure signing limit parameters (75.10.060.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Policies > Signing limit parameters
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit parameters.
- 2. Configure signing limit parameters as needed.
- 3. Click Save.

Test cases:

- `75.10.060.200.100.100` Set signing limit basis — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit parameters. 2. Select the basis for signing limits (job or compensation grade). 3. Click Save.
- `75.10.060.200.100.200` Change signing limit basis — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit parameters. 2. Change the basis for signing limits as needed and click Save.

#### Define signing limit policy (75.10.060.200.175)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Policies > Signing limit policy
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

- 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policy.
- 2. Add, edit, or delete signing limit policies as needed.
- 3. Click Save.

Test cases:

- `75.10.060.200.175.100` Create signing limit policy — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policy. 2. Click New to create a new signing limit policy. 3. Enter details and click Save.
- `75.10.060.200.175.200` Update signing limit policy — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policy. 2. Select the policy to update. 3. Click Edit, update details, and click Save.
- `75.10.060.200.175.300` Delete signing limit policy — - 1. From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policy. 2. Select the policy to delete. 3. Click Delete and confirm deletion.

#### Update signing limit parameters in Dynamics 365 Finance (75.10.060.200.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Signing limits > Signing limit parameters
- Menu item: &mi=Display:HRPLimitPolicyControls
- Functional area: Functional areas > Operations > Procurement > Procurement

Maintain approved signing-limit parameters and the module's existing Request number reference assignment. General limit basis, employee/request policy and numbering are distinct parameter operations on Signing limit parameters. Use the approved existing compatible sequence for requested numbering changes without creating or approving signing-limit requests, resetting numbers or altering unrelated General policy.

Test cases:

- `75.10.060.200.200.100` Update signing limit parameters — Enter only supplied General parameter values, invoke Save once, then independently close, reopen and read back all three General settings in the same company; stop before any downstream operation.  Obtain explicit @company and only requested @signingLimitsForEmployeesOnly, @requireExplicitSigningLimitRequest and @limitBasis. The two checkbox inputs are booleans; Limit basis accepts only explicitly chosen Job (0) or Compensation level (1). Preserve false and zero; omitted inputs are not assignments. In HRPLimitPolicyControls/GeneralTab read all three named controls before any separately authorized update. Record the existing requested and nonrequested values and require the exact reviewed input slice and native authority. Only during separately authorized execution, after confirming current control editability, assign requested values to LimitSetup_IsEmployeeOnlyGetSigningLimits, LimitSetup_IsRequestRequiredToGetDefaultLimit and LimitSetup_SigningLimitBasedOn. Do not change revocation reasons, agreements or NumberSeq. Use actual SystemDefinedSaveButton once; surface validation or uncertain effects without replay. Close/reopen the same HRPLimitPolicyControls menu and company, reread the same three General controls, compare every requested input and confirm omitted settings remain at their captured before-image.
- `75.10.060.200.200.200` View signing-limit request numbering — Read the existing Request number reference and nested sequence code on HRPLimitPolicyControls/NumberSeq. Compare the approved expected mapping without Save, requests, resets or General changes.
- `75.10.060.200.200.300` Update signing-limit request numbering — With approval for the intended underlying setup scope, update only the existing Request number reference using its actual code lookup, compare the returned mapping, Save once and independently reopen NumberSeq. Preserve General settings; no signing-limit request, generation or reset is performed.

#### Publish signing limits (75.10.060.200.275)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Policies > Signing limit policy; Procurement and sourcing > Workflows or Purchase requisitions or Purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/budgeting/budgeting-overview

From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policy; Select the signing limit policy to publish; Click Publish to apply the policy.

Test cases:

- `75.10.060.200.275.100` Assign policy to additional nodes — From the main menu, navigate to Procurement and sourcing > Setup > Policies > Signing limit policy; Select the policy; Click Assign and select additional organization nodes; Click Save.
- `75.10.060.200.275.200` Validate limit enforcement — From the main menu, navigate to Procurement and sourcing > Workflows or Purchase requisitions or Purchase orders; Submit a transaction that triggers signing limit enforcement; Validate that the workflow routes for approval as expected.

#### Maintain budget transfer rules (75.10.060.200.350)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget transfer rules
- Menu item: $mi=BudgetAllowTransferRule
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget transfer rules; Add, edit, or delete budget transfer rules as needed; Click Save.

Test cases:

- `75.10.060.200.350.100` Create budget transfer rule — From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget transfer rules; Click New to create a new transfer rule; Enter details and click Save.
- `75.10.060.200.350.200` Update budget transfer rule — From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget transfer rules; Select the rule to update; Click Edit, update details, and click Save.
- `75.10.060.200.350.300` Delete budget transfer rule — From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget transfer rules; Select the rule to delete; Click Delete and confirm deletion.

#### Configure budget parameters for transfers (75.10.060.200.450)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Budget parameters
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget parameters; Configure parameters for budget transfers as needed; Click Save.

Test cases:

- `75.10.060.200.450.100` Enable use of rules for transfers — From the main menu, navigate to Budgeting > Setup > Basic budgeting > Budget parameters; Enable Use rules for budget transfers as required; Click Save.

#### Create budget transfer entry (75.10.060.200.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Budget register entries; Click New to create a new transfer entry; Enter details and select Transfer as the entry type; Click Save.

Test cases:

- `75.10.060.200.500.100` Create budget transfer entry — From the main menu, navigate to Budgeting > Budget register entries; Click New to create a new transfer entry; Enter details and select Transfer as the entry type; Click Save.
- `75.10.060.200.500.200` Update budget transfer entry — From the main menu, navigate to Budgeting > Budget register entries; Select the transfer entry to update; Click Edit, update details, and click Save.
- `75.10.060.200.500.300` Delete budget transfer entry — From the main menu, navigate to Budgeting > Budget register entries; Select the transfer entry to delete; Click Delete and confirm deletion.

#### Route budget transfer for approval (75.10.060.200.600)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Budget register entries
- Menu item: $mi=BudgetTransactions
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Budget register entries; Select the transfer entry; Click Submit to workflow for approval routing.

Test cases:

- `75.10.060.200.600.100` Submit transfer to workflow — From the main menu, navigate to Budgeting > Budget register entries; Select the transfer entry; Click Submit to workflow to start the approval process.
- `75.10.060.200.600.200` Approve transfer — From the main menu, navigate to Budgeting > Budget register entries; Select the transfer entry in workflow; Click Approve.
- `75.10.060.200.600.300` Reject transfer — From the main menu, navigate to Budgeting > Budget register entries; Select the transfer entry in workflow; Click Reject and enter a reason if required.

#### Create and configure signing limit policy in Dynamics 365 Finance (75.10.060.200.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Signing limits > Signing limit policies
- Menu item: HRPLimitPolicyListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the captured Signing limit policies surface to create and configure signing limit policy in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.060.200.810.100` Create signing limit policy — Prerequisite: open the cached Signing limit policies page and perform one profile-supported objective: Create signing limit policy. Do not infer continuation beyond captured controls.
- `75.10.060.200.810.200` View signing limit policy — Prerequisite: open the cached Signing limit policies page and perform one profile-supported objective: View signing limit policy. Do not infer continuation beyond captured controls.
- `75.10.060.200.810.300` Edit — Prerequisite: open the cached Signing limit policies page and perform one profile-supported objective: Edit. Do not infer continuation beyond captured controls.
- `75.10.060.200.810.400` Retire policy — Prerequisite: open the cached Signing limit policies page and perform one profile-supported objective: Retire policy. Do not infer continuation beyond captured controls.
- `75.10.060.200.810.500` Parameters — Prerequisite: open the cached Signing limit policies page and perform one profile-supported objective: Parameters. Do not infer continuation beyond captured controls.

### Define signing limits with Dynamics 365 Business Central (75.10.060.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Define signing limits with Dynamics 365 Business Central. This scenario describes how to define signing limits with Dynamics 365 Business Central using Business Central.

### Request budget transfers with Dynamics 365 Finance (75.10.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget control > Budget control configuration
- Menu item: $mi=BudgetControlConfiguration
- Functional area: Functional areas > Operations > Procurement > Procurement

In Dynamics 365 Finance, the "Request budget transfers" scenario enables users to initiate and process transfers of budget amounts between accounts, departments, or projects. The system supports configurable workflows for transfer requests, including multi-level approvals and validation against budget control rules. Budget transfers can be tracked in real time, with full audit trails and integration with financial reporting. This functionality ensures that organizations can adapt to changing business needs, reallocate funds efficiently, and maintain compliance with internal and external financial policies.

#### Create and configure budgeting dimension in Dynamics 365 Finance (75.10.060.300.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Basic budgeting > Dimensions for budgeting
- Menu item: BudgetPrimaryLedgerDimensionAttribute
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the captured Budgeting dimensions surface to create and configure budgeting dimension in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.10.060.300.610.100` View budgeting dimension — Prerequisite: open the cached Budgeting dimensions page and perform one profile-supported objective: View budgeting dimension. Do not infer continuation beyond captured controls.
- `75.10.060.300.610.200` Add — Prerequisite: open the cached Budgeting dimensions page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `75.10.060.300.610.300` Remove — Prerequisite: open the cached Budgeting dimensions page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `75.10.060.300.610.400` OK — Prerequisite: open the cached Budgeting dimensions page and perform one profile-supported objective: OK. Do not infer continuation beyond captured controls.
- `75.10.060.300.610.500` Cancel — Prerequisite: open the cached Budgeting dimensions page and perform one profile-supported objective: Cancel. Do not infer continuation beyond captured controls.

### Configure budget control for procurement in Dynamics 365 Finance (75.10.060.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget control > Budget control configuration; General ledger > Ledger setup > General ledger parameters; Procurement and sourcing > Purchase requisitions or Purchase orders or General budget reservations
- Menu item: $mi=BudgetControlConfiguration; $mi=LedgerParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

The "Configure budget control for procurement" scenario in Dynamics 365 Finance provides organizations with tools to enforce budgetary discipline throughout the procurement lifecycle. Budget control parameters can be set at various levels—company, department, project, or cost center—and integrated with purchase requisitions, purchase orders, and invoices. The system automatically checks available budgets before allowing commitments, issues warnings or blocks transactions that exceed limits, and supports flexible rules for exceptions. Real-time reporting and dashboards enable finance and procurement teams to monitor compliance, identify trends, and take corrective action as needed.

#### Define budget control rules and groups (75.10.060.400.010)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Define budget control rules and groups as needed; Click Save.

Test cases:

- `75.10.060.400.010.100` Create budget control rule — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Click New to create a new budget control rule; Enter details and click Save.
- `75.10.060.400.010.200` Update budget control rule — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Select the rule to update; Click Edit, update details, and click Save.
- `75.10.060.400.010.300` Delete budget control rule — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Select the rule to delete; Click Delete and confirm deletion.
- `75.10.060.400.010.400` Create budget control rule (public sector) — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Click New to create a new budget control rule for public sector; Enter details and click Save.

#### Configure budget control parameters (75.10.060.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget control > Budget control configuration
- Menu item: $mi=BudgetControlConfiguration
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Configure budget control parameters as needed; Click Save.

Test cases:

- `75.10.060.400.100.010` Create draft budget control config — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Click New to create a draft configuration; Enter details and click Save.
- `75.10.060.400.100.020` Set funds available formula — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Set the funds available formula as needed and click Save.
- `75.10.060.400.100.030` Set funds available formula (public sector) — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Set the funds available formula for public sector as needed and click Save.

#### Select source documents and journals (75.10.060.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget control > Budget control configuration
- Menu item: $mi=BudgetControlConfiguration
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Select the source documents and journals for budget control; Click Save.

Test cases:

- `75.10.060.400.200.010` Enable budget checking for PR/PO/AP — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Enable budget checking for purchase requisitions, purchase orders, and vendor invoices; Click Save.
- `75.10.060.400.200.020` Apply document filtering — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Apply document filtering as needed for budget control; Click Save.
- `75.10.060.400.200.030` Include general budget reservations (public sector) — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Include general budget reservations for public sector as needed; Click Save.

#### Configure thresholds, permissions, and managers (75.10.060.400.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget control > Budget control configuration
- Menu item: $mi=BudgetControlConfiguration
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Configure thresholds, permissions, and assign budget managers as needed; Click Save.

Test cases:

- `75.10.060.400.400.100` Set thresholds and permissions — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Set thresholds and permissions as needed and click Save.
- `75.10.060.400.400.200` Set thresholds and permissions (public sector) — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Set thresholds and permissions for public sector as needed and click Save.

#### Enable commitment accounting (75.10.060.400.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > General ledger parameters
- Menu item: $mi=LedgerParameters
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to General ledger > Ledger setup > General ledger parameters; Enable commitment accounting as required; Click Save.

Test cases:

- `75.10.060.400.500.010` Enable commitment accounting — From the main menu, navigate to General ledger > Ledger setup > General ledger parameters; Enable commitment accounting as required; Click Save.
- `75.10.060.400.500.020` Enable commitment accounting (public sector) — From the main menu, navigate to General ledger > Ledger setup > General ledger parameters; Enable commitment accounting and reservation postings for public sector as required; Click Save.

#### Activate budget control (75.10.060.400.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Budgeting
- Products: Finance
- Menu path: Budgeting > Setup > Budget control > Budget control configuration; Procurement and sourcing > Purchase requisitions or Purchase orders or General budget reservations
- Menu item: $mi=BudgetControlConfiguration
- Functional area: Functional areas > Operations > Procurement > Procurement

From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Activate the configuration and validate procurement budget checks; Click Save.

Test cases:

- `75.10.060.400.600.100` Activate budget control — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Activate the configuration for enforcement; Click Save.
- `75.10.060.400.600.200` Deactivate budget control — From the main menu, navigate to Budgeting > Setup > Budget control > Budget control configuration; Revert to Draft to make changes; Click Save.
- `75.10.060.400.600.300` Validate procurement checks (public sector) — From the main menu, navigate to Procurement and sourcing > Purchase requisitions or Purchase orders or General budget reservations; Validate PR/PO/GBR checks with preâ€‘encumbrance and encumbrance.

## Analyze sourcing market (75.10.070.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- APQC: 4.2.1 Provide sourcing governance and perform category management
- Functional area: Business process catalog > Source to pay

Analyze sourcing market builds a repeatable market‑intelligence cadence to understand category dynamics, supplier landscape, and cost/risk drivers so you can choose the right sourcing strategy, timing, and partners. It connects internal demand and spend signals with external market data to inform RFx approach, negotiation levers, contract terms, and risk posture.

Scope and objectives Establish a disciplined view of the external market for each category, quantify price/capacity trends and competitive intensity, identify qualified and diverse suppliers, and translate insights into sourcing waves, award strategies, and guardrails for negotiations. Outcomes include better timing to market, improved price/term performance, risk‑adjusted supplier portfolios, and increased award share to diverse and sustainable suppliers.

What to analyze

- Market structure and capacity: supplier count/size, regional footprint, utilization, consolidation/M&A, entry barriers, alternate materials or make‑vs‑buy options.
- Cost drivers and indices: commodities, labor, energy, logistics, FX, tariffs/duties; build should‑cost and index‑linked pricing constructs.
- Competitive benchmarks: price corridors, service SLAs, lead times, warranty/after‑sales norms, rebate practices.
- Risk signals: financial health, concentration, geo‑political exposure, ESG and regulatory compliance, cyber posture, supply chain resilience.
- Diversity and sustainability: certified diverse suppliers, local/regional options, emissions and packaging standards, ethical sourcing.
- Internal demand/spend: specification rationalization, aggregation opportunities, incumbent performance, quality/NCR history, total cost‑to‑serve.

High‑level process

- 1. Baseline demand and spend: consolidate 12–24 months of demand forecasts, specs, and contract expirations; segment by category, region, and criticality.
- 2. Map supplier landscape: identify incumbents, challengers, and new entrants; capture diversity and sustainability credentials; assess capacity and geographic coverage.
- 3. Quantify cost drivers: align categories to external indices and FX; produce should‑cost models with scenario bands (base/optimistic/pessimistic).
- 4. Assess risk and compliance: screen sanctions/SSPA/privacy, financial health, ESG attestations; rate suppliers and regions; define red‑flag thresholds.
- 5. Build the sourcing thesis: decide RFx vs. direct award, single vs. multi‑source, global vs. regional splits; set wave plan and award heuristics (price/quality/risk/ESG weights).
- 6. Define negotiation levers: index‑linked clauses, volume tiers, service credits, rebates, VMI/consignment, lead‑time commitments, dual‑sourcing safeguards.
- 7. Prepare the market: supplier briefings and data rooms via the collaboration portal; finalize RFx questionnaires and scoring; publish calendar and rules.
- 8. Execute RFx and analyze: run sealed bids/rounds; normalize price and non‑price terms against should‑cost; run sensitivity and multi‑objective scoring; produce award recommendation.
- 9. Close loop and monitor: codify index/FX adjustment rules, service KPIs, and business‑event alerts in contracts; schedule quarterly market refresh and supplier QBRs.

Roles and responsibilities

- Category Manager: owns thesis, wave plan, RFx content, and award recommendations.
- Sourcing Analyst: builds spend cuts, market models, should‑costs, and KPI dashboards.
- Risk/Compliance: runs sanctions/SSPA/privacy/ESG checks; approves exceptions.
- Finance/FP&A: validates index/FX mechanics and TCO; aligns to budgets and cash targets.
- Sustainability & Diversity: curates certified suppliers and tracks award/spend attainment.
- Legal/Contracts: authors indexation, SLA, and risk‑transfer clauses; ensures auditability.

Dynamics 365 and Microsoft support

- Dynamics 365 Supply Chain Management: procurement categories, RFQ management, trade agreements, vendor performance, rebate management, vendor consigned inventory, change management and approvals.
- Supplier collaboration portal: supplier onboarding, profile updates, certifications, document exchange, bid responses.
- Finance: AP terms alignment (cash discounts, payment methods), positive pay, centralized payments, rebate settlement.
- Microsoft Fabric/Power BI: category spend cubes, price/index trackers, supplier scorecards, QBR packs, and variance bridges.
- Copilot/Agents: narrative market summaries, anomaly detection on bid responses, next‑best negotiation levers, auto‑drafted RFx/Q&A and award memos.

Operational controls

- Policy alignment: competitive bidding thresholds, AVL enforcement, RFx fairness rules, confidentiality, and SoD (RFx author vs. approver vs. awarder).
- Data governance: versioned RFx, sealed bids, audit trails, index sources and update cadence, evidence for diversity certifications.
- Risk gates: mandatory checks for sanctions/ESG/privacy; escalation paths for high‑risk awards; dual‑sourcing for critical items.
- Contractization: index‑linked pricing clauses, service credits, exit/transition terms, step‑in rights, and business‑event alerts (late ASN, OTIF breaches).

KPIs and signals to track

- Savings vs. should‑cost and vs. prior period; index‑adjusted price variance.
- Award share to diverse and sustainable suppliers; number of certified diverse suppliers invited/responding/awarded.
- Supplier risk score trend; dual‑source coverage for critical SKUs; regional exposure.
- RFx cycle time; supplier participation and compliance rates; bid normalization deltas.
- Contract leakage: off‑contract spend, price/term deviations, change‑order incidence.
- Service KPIs: OTIF, lead‑time adherence, quality/NCR rate, corrective action closure.

Deliverables

- Category market brief and should‑cost workbook with index mapping and scenarios.
- Wave plan and negotiation playbook per category.
- RFx package (questionnaire, scoring model, data room contents).
- Award recommendation, TCO analysis, and risk register with mitigations.
- Contract clause library for indexation, SLAs, rebates, and sustainability.
- Quarterly market update pack and supplier QBR deck.

Implementation tips Start with top 5 spend categories and near‑term expirations. Normalize specs to expand competition. Tie payment terms and early‑pay discounts to treasury targets. Use index bands rather than fixed prices for volatile inputs. Blend global and regional awards to hedge geopolitics and logistics. Bake supplier‑led innovation and sustainability metrics into SLAs—and pay for performance.

### Evaluate suppliers with Dynamics 365 Finance (75.10.070.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Inquiries > Spend analysis; Procurement and sourcing > Inquiries > Vendor performance; Procurement and sourcing > Procurement categories; Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups; Procurement and sourcing > Vendors > All vendors
- Menu item: &mi=Display:ProcCategoryHierarchyManagement; &mi=Display:VendReviewCriterion; &mi=Display:VendReviewCriterionGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-item-sales-tax-groups-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

#### Maintain vendor evaluation criteria (75.10.070.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria
- Menu item: &mi=Display:VendReviewCriterion
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Add, edit, or delete evaluation criteria as needed; Click Save.

Test cases:

- `75.10.070.100.100.100` Create vendor evaluation criterion — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Click New to create a new criterion; Enter details and click Save.
- `75.10.070.100.100.200` Update vendor evaluation criterion — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Select the criterion to update; Click Edit, update details, and click Save.
- `75.10.070.100.100.300` Delete vendor evaluation criterion — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criteria; Select the criterion to delete; Click Delete and confirm deletion.

#### Maintain vendor evaluation criterion groups (75.10.070.100.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups
- Menu item: &mi=Display:VendReviewCriterionGroup
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups; Add, edit, or delete criterion groups as needed; Click Save.

Test cases:

- `75.10.070.100.200.100` Create vendor evaluation criterion group — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups; Click New to create a new group; Enter details and click Save.
- `75.10.070.100.200.200` Update vendor evaluation criterion group — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups; Select the group to update; Click Edit, update details, and click Save.
- `75.10.070.100.200.300` Delete vendor evaluation criterion group — From the main menu, navigate to Procurement and sourcing > Setup > Vendors > Vendor evaluation criterion groups; Select the group to delete; Click Delete and confirm deletion.

#### Evaluate vendor by procurement category (75.10.070.100.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Procurement categories
- Menu item: &mi=Display:ProcCategoryHierarchyManagement
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00002-item-sales-tax-groups-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/approve-vendors-specific-procurement-categories; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

From the main menu, navigate to Procurement and sourcing > Procurement categories; Select the category; Click Vendors tab and evaluate vendors by criteria.

Test cases:

- `75.10.070.100.300.100` Rate vendor on evaluation criteria — From the main menu, navigate to Procurement and sourcing > Procurement categories; Select the category; Click Vendors tab; Rate the vendor on evaluation criteria and click Save.
- `75.10.070.100.300.200` Update vendor evaluation ratings — From the main menu, navigate to Procurement and sourcing > Procurement categories; Select the category; Click Vendors tab; Update the vendor evaluation ratings and click Save.
- `75.10.070.100.300.300` Clear vendor evaluation ratings — From the main menu, navigate to Procurement and sourcing > Procurement categories; Select the category; Click Vendors tab; Clear the vendor evaluation ratings as needed and click Save.

#### Manage vendor holds (75.10.070.100.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Vendors > All vendors
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold to manage holds as needed; Click Save.

Test cases:

- `75.10.070.100.400.200` Release vendor hold — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold; Release the hold and click Save.
- `75.10.070.100.400.400` Put vendor on hold — From the main menu, navigate to Procurement and sourcing > Vendors > All vendors; Select the vendor; Click Vendor hold; Set the hold type and click Save.

#### Review vendor performance reports (75.10.070.100.475)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Inquiries > Spend analysis; Procurement and sourcing > Inquiries > Vendor performance
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

From the main menu, navigate to Procurement and sourcing > Inquiries > Vendor performance; Review vendor performance reports as needed.

Test cases:

- `75.10.070.100.475.100` Run vendor performance analysis — From the main menu, navigate to Procurement and sourcing > Inquiries > Vendor performance; Select the vendor and time period; Click Run report to generate the performance analysis.
- `75.10.070.100.475.200` Run spend analysis by vendor — From the main menu, navigate to Procurement and sourcing > Inquiries > Spend analysis; Select the vendor and time period; Click Run report to generate the spend analysis.

### Analyze supplier performance in the Supply risk assessment with Dynamics 365 Supply Chain Management (75.10.070.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Inquiries > Supply risk assessment; Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

The "Analyze supplier performance in the Supply risk assessment" scenario within Dynamics 365 Supply Chain Management empowers organizations to proactively monitor and assess supplier reliability, delivery performance, and risk exposure. The scenario utilizes real-time supply chain data, including delivery timelines, quality metrics, and incident reports, to generate comprehensive risk profiles for each supplier. Advanced analytics and dashboards provide visibility into potential supply disruptions, compliance issues, and strategic vulnerabilities. The system supports automated alerts for high-risk suppliers, facilitates collaborative risk mitigation planning, and enables procurement teams to adjust sourcing strategies based on dynamic risk assessments. This scenario is designed to enhance supply chain resilience and ensure continuity of operations through data-driven supplier management.

#### Access supply risk assessment workspace (75.10.070.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Access the workspace to analyze supplier risk.

Test cases:

- `75.10.070.200.100.100` Open supply risk assessment workspace — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the workspace and confirm tiles/KPIs load.

#### Create and configure supply risk assessment parameter in Dynamics 365 Supply Chain Management (75.10.070.200.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Supply risk assessment parameters
- Menu item: VendSupplyRiskParameters
- Functional area: Functional areas > Finance > Accounts payable > Supplier management

Use the cached Supply risk assessment parameters setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.10.070.200.110.100` View supply risk assessment parameter — Perform the profile-supported operation "View supply risk assessment parameter" for Supply risk assessment parameters from the cached VendSupplyRiskParameters surface; do not infer continuation beyond captured controls.
- `75.10.070.200.110.200` Update supply risk assessment parameters — Update only the explicitly authorized delivery-rate parameter slice in the current company. Retain before-images, preserve omitted values and decimal zero, Save once, and independently reopen to verify supplied and unchanged values. No risk job is executed.

#### Analyze embedded supplier performance report (75.10.070.200.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the performance report to review OTIF and related KPIs.

Test cases:

- `75.10.070.200.200.100` Analyze OTIF KPIs — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review on-time, in-full, and OTIF KPIs; Slice by vendor, product, or region as needed.

#### Analyze embedded risk assessment report (75.10.070.200.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the risk assessment report to review planned purchase risk breakdown.

Test cases:

- `75.10.070.200.300.100` Select master plan filter — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Select the master plan filter to scope planned orders and recalculate visuals.
- `75.10.070.200.300.200` Identify top high risk products — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Use the risk overview to find the top-10 high-risk products by quantity or amount.
- `75.10.070.200.300.300` Analyze detailed planned purchase risk breakdown — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Drill into item groups to view detailed planned purchase risk breakdown.

#### View integrated risk and performance report (75.10.070.200.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Inquiries > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Inquiries > Supply risk assessment; Open the integrated risk and performance report as needed.

Test cases:

- `75.10.070.200.400.100` Open integrated risk/performance report — From the main menu, navigate to Procurement and sourcing > Inquiries > Supply risk assessment; Launch the integrated report and confirm slicers load.

#### Compare vendor locations and supply flow (75.10.070.200.500)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Use maps and flow views to compare past vs planned supply origins and routes.

Test cases:

- `75.10.070.200.500.100` Compare vendor locations on maps — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; View side-by-side geographic heat maps to compare past vs planned supply.
- `75.10.070.200.500.200` Compare supply flow routes — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Review source-to-delivery flow and filter by delivery methods for at-risk items.

#### Share and export insights (75.10.070.200.600)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Workspaces > Supply risk assessment
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Export visuals/data for stakeholder review or mitigation planning.

Test cases:

- `75.10.070.200.600.100` Export report view — From the main menu, navigate to Procurement and sourcing > Workspaces > Supply risk assessment; Open the desired report; Click Export to export the report view to Excel or PDF.
