# Manage active products (40.50.000.000)

End-to-end process: **Design to retire** (40.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft Purview
- APQC: 2.1 Govern and manage product/service development program
- Functional area: Business process catalog > Design to retire
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/design-to-retire-manage-product-lifecycle-overview

Management of the product lifecycle within an organization is of paramount importance for businesses that deal with tangible products, whether they are involved in buying, selling, distributing, or manufacturing. Strategic orchestration of the product lifecycle ensures optimal efficiency, cost-effectiveness, and customer satisfaction.

When organizations use Dynamics 365 to maintain product information, the system plays a pivotal role by seamlessly integrating various products, such as Dynamics 365 Customer Service, Sales, Field Service, Project Operations, and Supply Chain Management. This comprehensive integration provides a unified approach and enables organizations to streamline operations, enhance collaboration, and make informed decisions throughout the entire product lifecycle.

The process of managing a product's lifecycle involves several critical business processes, each of which contributes to the overarching success of the data and downstream process. These business processes include analyzing product margins of products that are sold or produced. Many signals can come from upstream processes in the case-to-resolution process. These processes send signals that inventory should be removed, or that item usage should be restricted in sales, procurement, production, or servicing operations.

For organizations that manufacture products, it's critical to ensure that you:

- Define and document clear engineering policies.
- Maintain accurate product versions and details.
- Process the requested changes with rigor to ensure compliance with established policies and regulations.

Furthermore, the capability to seamlessly request, process, and retire a product underscores the agility and adaptability that Dynamics 365 affords.

Dynamics 365 Supply Chain Management includes robust product information management capabilities that seamlessly integrate with other products in the suite. Therefore, organizations can navigate the complexities of the product lifecycle with precision and ensure sustained success and adaptability in the dynamic business landscape.

The business processes for managing the product lifecycle in a Dynamics 365 implementation should be addressed in the early to mid-design and configuration stages of the project.


## Process change requests (40.50.055.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.1.4.8 Maintain process specification data
- Functional area: Business process catalog > Design to retire

### Create a change request for bill of materials in Dynamics 365 Supply Chain Management (40.50.055.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change requests
- Menu item: EngChgEcmRequestListPage
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-change-management; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

In base Dynamics 365 finance and operations apps, this scenario allows users to formally initiate and track requests to modify the bill of materials (BOM) for a product, including adding, removing, or updating components, with potential workflow and approval steps.

#### Create a change request for a bill of materials (40.50.055.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change requests
- Menu item: EngChgEcmRequestListPage
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-change-management; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

System process for create a change request for a bill of materials, grounded in the EngChgEcmRequestListPage form.

Test cases:

- `40.50.055.100.100.100` Create the change request — Test case: create the change request.
- `40.50.055.100.100.200` Scan dependencies — Test case: scan dependencies.

### Create a change request for a formula in Dynamics 365 Supply Chain Management (40.50.055.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change requests
- Menu item: EngChgEcmRequestListPage
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-change-management; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

In Dynamics 365 finance and operations apps, this scenario would enable users to request changes to product formulas (e.g., recipes or chemical compositions), with tracking and approval capabilities.

#### Create a change request for a formula (40.50.055.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change requests
- Menu item: EngChgEcmRequestListPage
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-change-management; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

System process for create a change request for a formula, grounded in the EngChgEcmRequestListPage form.

Test cases:

- `40.50.055.200.100.100` Create the change request — Test case: create the change request.
- `40.50.055.200.100.200` Scan dependencies — Test case: scan dependencies.

### Create a change request for an item in Dynamics 365 Supply Chain Management (40.50.055.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change requests
- Menu item: EngChgEcmRequestListPage
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-change-management; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

This scenario in Dynamics 365 finance and operations apps allows users to formally request changes to item master data, such as descriptions, attributes, or status, with workflow and approval options.

#### Create a change request for an item (40.50.055.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change requests
- Menu item: EngChgEcmRequestListPage
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-change-management; https://learn.microsoft.com/dynamics365/supply-chain/engineering-change-management/engineering-scenarios

System process for create a change request for an item, grounded in the EngChgEcmRequestListPage form.

Test cases:

- `40.50.055.300.100.100` Create the change request — Test case: create the change request.
- `40.50.055.300.100.200` Link the change request to a change order — Test case: link the change request to a change order.

## Process change orders (40.50.060.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.1.4.8 Maintain process specification data
- Functional area: Business process catalog > Design to retire

This process in Dynamics 365 finance and operations apps supports creating, managing, and approving change orders for products, BOMs, or formulas, with structured workflows, impact analysis, and traceability.

### Activate new product version in Dynamics 365 Supply Chain Management (40.50.060.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In base Dynamics 365 finance and operations apps, this scenario enables users to activate a new version of a product, updating its specifications, BOM, or attributes, and making the new version available for transactions.

#### Activate a new product version through a change order (40.50.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for activate a new product version through a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.100.100.100` Process and complete the change order — Test case: process and complete the change order.

#### Create and configure product version number rule in Dynamics 365 Finance (40.50.060.100.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product version number rule
- Menu item: EngChgProductVersionNumberRule
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Product version number rule surface to create and configure product version number rule in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `40.50.060.100.410.100` Create product version number rule — Prerequisite: open the cached Product version number rule page and perform one profile-supported objective: Create product version number rule. Do not infer continuation beyond captured controls.
- `40.50.060.100.410.200` View product version number rule — Prerequisite: open the cached Product version number rule page and perform one profile-supported objective: View product version number rule. Do not infer continuation beyond captured controls.
- `40.50.060.100.410.300` Delete product version number rule — Prerequisite: open the cached Product version number rule page and perform one profile-supported objective: Delete product version number rule. Do not infer continuation beyond captured controls.

### Add a bill of material version in Dynamics 365 Supply Chain Management (40.50.060.125)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario allows users to create and manage multiple BOM versions for a product, supporting phased changes or alternate assemblies.

#### Add a bill of material version to a change order (40.50.060.125.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for add a bill of material version to a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.125.100.100` Add a BOM version to the change order — Test case: add a bom version to the change order.

### Add engineering change properties in Dynamics 365 Supply Chain Management (40.50.060.150)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365, users can assign engineering change properties (such as change reason, impact, or responsible party) to products or components, supporting traceability and compliance.

#### Add engineering change properties to a change order (40.50.060.150.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for add engineering change properties to a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.150.100.100` Set change order properties — Test case: set change order properties.

#### Create and maintain engineering change categories in Dynamics 365 Supply Chain Management (40.50.060.150.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Engineering change categories
- Menu item: $mi=EngChgEcmCategory
- Functional area: Functional areas > Operations > Item management > Engineering

Maintain the captured category list and its display order for classifying engineering changes. Questions to ask include how teams distinguish recurring change types, which governance decisions depend on category, and what exceptions make a category obsolete or ambiguous. Listening indicators include overlapping labels, local category variants, manual recoding, and ordering that influences user selection. During discovery, ask how Category should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Category, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.150.200.100` Create an engineering change category — Prerequisite: confirm the controlled engineering change category value with its business owner. Create one record using only the captured fields and verify the supplied value remains visible after Save.
- `40.50.060.150.200.200` Update an engineering change category — Prerequisite: an existing engineering change category identified by @category is visible. Change only the captured Category field and verify the saved value is shown in the grid.
- `40.50.060.150.200.300` View engineering change categories — Prerequisite: the page is available to the reviewer. Open the captured grid and confirm each captured column label without changing data.
- `40.50.060.150.200.400` Move an engineering change category up — Prerequisite: at least two engineering change categories are visible and the target is identified by @category. Use the captured Up action and verify the selected row changes position.
- `40.50.060.150.200.500` Move an engineering change category down — Prerequisite: at least two engineering change categories are visible and the target is identified by @category. Use the captured Down action and verify the selected row changes position.

#### Create and maintain engineering change priorities in Dynamics 365 Supply Chain Management (40.50.060.150.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Engineering change priorities
- Menu item: $mi=EngChgEcmPriorityTable
- Functional area: Functional areas > Operations > Item management > Engineering

Maintain the captured priority list and its display order for engineering changes. Questions to ask include which business impacts determine urgency, who can override an assigned priority, and how production or regulatory deadlines affect prioritization. Listening indicators include inconsistent urgency definitions, expedited work outside governance, deadline-driven overrides, and priority order used as an informal escalation rule. During discovery, ask how Priority should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Priority, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.150.300.100` Create an engineering change priority — Prerequisite: confirm the controlled engineering change priority value with its business owner. Create one record using only the captured fields and verify the supplied value remains visible after Save.
- `40.50.060.150.300.200` Update an engineering change priority — Prerequisite: an existing engineering change priority identified by @priority is visible. Change only the captured Priority field and verify the saved value is shown in the grid.
- `40.50.060.150.300.300` View engineering change priorities — Prerequisite: the page is available to the reviewer. Open the captured grid and confirm each captured column label without changing data.
- `40.50.060.150.300.400` Move an engineering change priority up — Prerequisite: at least two engineering change priorities are visible and the target is identified by @priority. Use the captured Up action and verify the selected row changes position.
- `40.50.060.150.300.500` Move an engineering change priority down — Prerequisite: at least two engineering change priorities are visible and the target is identified by @priority. Use the captured Down action and verify the selected row changes position.

#### Create and maintain engineering change reasons in Dynamics 365 Supply Chain Management (40.50.060.150.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Engineering change reasons
- Menu item: $mi=EngChgEcmReason
- Functional area: Functional areas > Operations > Item management > Engineering

Maintain the captured engineering change reason and description values used to explain why a change is initiated. Questions to ask include which business drivers must be distinguished, what evidence is needed for audit or root-cause analysis, and where reason reporting informs investment or quality decisions. Listening indicators include catch-all reasons, inconsistent descriptions, regulatory drivers tracked outside the system, and reasons that cannot support useful analysis. During discovery, ask how Description and Engineering change reasons should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.150.400.100` Create an engineering change reason — Prerequisite: confirm the controlled engineering change reason value with its business owner. Create one record using only the captured fields and verify the supplied value remains visible after Save.
- `40.50.060.150.400.200` Update an engineering change reason — Prerequisite: an existing engineering change reason identified by @engineeringChangeReasons is visible. Change only the captured Description field and verify the saved value is shown in the grid.
- `40.50.060.150.400.300` View engineering change reasons — Prerequisite: the page is available to the reviewer. Open the captured grid and confirm each captured column label without changing data.

#### Create and configure product readiness policies in Dynamics 365 Supply Chain Management (40.50.060.150.410)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Product readiness policies
- Menu item: EngChgProductReadinessPolicy
- Functional area: Functional areas > Operations > Item management > Engineering

Create and maintain product readiness policies in Dynamics 365 Supply Chain Management. Define the policy's product type and active state and its requested system/manual/questionnaire checks. Product type is immutable after saving; assigned policies cannot be deactivated. Check processing and product approval are separate operations.

Test cases:

- `40.50.060.150.410.100` View product readiness policy — Prerequisite: open the cached Product readiness policies page and perform one profile-supported objective: View product readiness policy. Do not infer continuation beyond captured controls.
- `40.50.060.150.410.200` Add check — For each standard system/manual check requested in @checks, select Add check on Readiness control and select the intended available check in the documented Add check dialog. The article does not name its completion button; do not invent an OK/Save control for that dialog. Confirm the selected check row appears before continuing. For each questionnaire checklist, use Add existing questionnaire to add a row, then select the existing Questionnaire. It must support evaluation based on correct answers in the company where the check is performed. On each row set Process area, Apply checks on, Execute in, Owner type, Owner, Automatic approval and Mandatory from that row's explicit inputs. Set Company only for Single company. For a checklist set Name and Description; for system/manual checks retain the automatically supplied Name and Description. Review each row's Type and questionnaire/owner/company context. Do not convert a system check into a fabricated manual check or infer a person from a team name. Finish the page's actual supported persistence interaction without inventing a named commit command that the public policy article does not specify. Independently reopen the policy, compare header, immutable product type, Active and the entire requested check set including owner/company/flags. If a durable state cannot be established, report unverified rather than retry.
- `40.50.060.150.410.300` Copy — ### Copy one readiness-control row  Required inputs: - `@policyName`: exact existing policy. - `@sourceCheckIdentity`: complete existing row identity. - `@checkChanges`: explicit allowed field changes for the new row.  Expected result: The intended copied check row is distinguishable and independently verified; no policy-copy operation or check execution is asserted.  - 1. Open the intended policy in Product readiness policies and enter Edit; identify exactly @sourceCheckIdentity in Readiness control. - 2. Select Copy on the Readiness control toolbar. The official procedure copies the selected row to the grid; it does not establish a policy-copy wizard or a new policy. - 3. Apply only @checkChanges to the copied row using the documented Readiness control field semantics. Retain the automatically supplied Name/Description for system/manual checks and the immutable policy Product type. - 4. Compare the source and copied identities to avoid confusing or duplicating the wrong row. Complete only the actual supported page persistence interaction, then reopen the same policy and compare both the unchanged source row and the requested copied row. - 5. If copying or persistence has an uncertain effect, reconcile the exact source/new row set before any further Copy; do not repeat the action.
- `40.50.060.150.410.400` Open in Microsoft Office — Prerequisite: open the cached Product readiness policies page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Create and maintain engineering change severities in Dynamics 365 Supply Chain Management (40.50.060.150.500)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Engineering change severities
- Menu item: $mi=EngChgEcmSeverityTable
- Functional area: Functional areas > Operations > Item management > Engineering

Maintain the captured severity list and its display order for expressing engineering change impact. Questions to ask include which operational, cost, safety, or delivery consequences determine severity, who reviews borderline classifications, and how severity affects approvals or escalation. Listening indicators include severity confused with urgency, undocumented thresholds, inconsistent regional use, and reordered values that change user interpretation. During discovery, ask how Severity should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Severity, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.150.500.100` Create an engineering change severity — Prerequisite: confirm the controlled engineering change severity value with its business owner. Create one record using only the captured fields and verify the supplied value remains visible after Save.
- `40.50.060.150.500.200` Update an engineering change severity — Prerequisite: an existing engineering change severity identified by @severity is visible. Change only the captured Severity field and verify the saved value is shown in the grid.
- `40.50.060.150.500.300` View engineering change severities — Prerequisite: the page is available to the reviewer. Open the captured grid and confirm each captured column label without changing data.
- `40.50.060.150.500.400` Move an engineering change severity up — Prerequisite: at least two engineering change severities are visible and the target is identified by @severity. Use the captured Up action and verify the selected row changes position.
- `40.50.060.150.500.500` Move an engineering change severity down — Prerequisite: at least two engineering change severities are visible and the target is identified by @severity. Use the captured Down action and verify the selected row changes position.

#### Create and configure engineering change severity rule sets in Dynamics 365 Supply Chain Management (40.50.060.150.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Engineering change severity rule sets
- Menu item: &mi=Display:EngChgEcmSeverityRuleSet
- Functional area: Functional areas > Operations > Item management > Engineering

Create a severity rule set and add one rule using only the captured Name, Rules, Rule, Severity, New, Add, and Save controls. During discovery, ask how Name, Rule, and Severity should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Name, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.150.600.100` Create an engineering change severity rule set with a rule — Use only the captured controls and stop after Save.

### Add a formula version in Dynamics 365 Supply Chain Management (40.50.060.175)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario supports managing multiple versions of product formulas, useful for process manufacturing or recipe changes.

#### Add a formula version to a change order (40.50.060.175.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for add a formula version to a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.175.100.100` Add a formula version to the change order — Test case: add a formula version to the change order.

### Add impacted products to a change order Dynamics 365 Supply Chain Management (40.50.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365, users can link multiple products to a single change order, ensuring coordinated updates and traceability.

#### Add impacted products to a change order (40.50.060.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for add impacted products to a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.200.100.100` Add impacted products — Test case: add impacted products.

### Update product lifecycle states in Dynamics 365 Supply Chain Management (40.50.060.225)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario allows users to update a product’s lifecycle state (e.g., from active to obsolete), controlling availability and visibility.

#### Update product lifecycle states through a change order (40.50.060.225.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for update product lifecycle states through a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.225.100.100` Update lifecycle states via the change order — Test case: update lifecycle states via the change order.

### Approve and process a change order in Dynamics 365 Supply Chain Management (40.50.060.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario involves routing change orders through approval workflows, ensuring proper review and documentation before implementation.

#### Approve and process a change order (40.50.060.250.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for approve and process a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.250.100.100` Open and approve the change order — Test case: open and approve the change order.
- `40.50.060.250.100.200` Process and complete the change order — Test case: process and complete the change order.

### Check product readiness in Dynamics 365 Supply Chain Management (40.50.060.275)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365, this scenario supports verifying that all required data, approvals, and configurations are complete before a product is released or updated.

#### Check product readiness on a change order (40.50.060.275.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for check product readiness on a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.275.100.100` Search where impacted products are used — Test case: search where impacted products are used.
- `40.50.060.275.100.200` Calculate change order severity — Test case: calculate change order severity.

### Create change order from a change request in Dynamics 365 Supply Chain Management (40.50.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario enables users to escalate a change request into a formal change order, linking the two for traceability and workflow management.

#### Create a change order from a change request (40.50.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for create a change order from a change request, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.300.100.100` Create the change order from a request — Test case: create the change order from a request.

### Manage customer approval process for change orders in Dynamics 365 Supply Chain Management (40.50.060.325)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365, this scenario supports routing change orders to customers for review and approval, often required for regulated or customer-specific products.

#### Manage the customer approval process for a change order (40.50.060.325.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for manage the customer approval process for a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.325.100.100` Record customer approval on the change order — Test case: record customer approval on the change order.

#### Create and configure received customer approval values in Dynamics 365 Supply Chain Management (40.50.060.325.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Received customer approval
- Menu item: &mi=Display:EngChgEcmCustApprovalReceived
- Functional area: Functional areas > Operations > Item management > Engineering

Create a received customer approval value using only the captured setup controls. During discovery, ask how Received customer approval should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Received customer approval, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.325.200.100` Create a received customer approval value — Use only the captured controls and stop after Save.

### Manage environmental health and safety on change orders in Dynamics 365 Supply Chain Management (40.50.060.350)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario allows users to track and manage environmental, health, and safety (EHS) considerations related to product changes, supporting compliance and reporting.

#### Manage environmental health and safety on a change order (40.50.060.350.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for manage environmental health and safety on a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.350.100.100` Record EHS details on the change order — Test case: record ehs details on the change order.

#### Create and maintain environmental health and safety values for engineering changes in Dynamics 365 Supply Chain Management (40.50.060.350.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Engineering change - Environmental Health and Safety
- Menu item: $mi=EngChgEcmEHS
- Functional area: Functional areas > Operations > Item management > Engineering

Maintain the captured environmental health and safety name and description values used by engineering change processes. Questions to ask include how teams distinguish health, safety, and environmental impacts, what ownership and review criteria govern the controlled vocabulary, and where regional or regulatory differences affect its use. Listening indicators include free-text alternatives, region-specific terminology, duplicate labels, and unclear stewardship. During discovery, ask how Description and Environmental Health and Safety should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.350.200.100` Create an environmental health and safety value — Prerequisite: confirm the controlled environmental health and safety value value with its business owner. Create one record using only the captured fields and verify the supplied value remains visible after Save.
- `40.50.060.350.200.200` Update an environmental health and safety value — Prerequisite: an existing environmental health and safety value identified by @environmentalHealthAndSafety is visible. Change only the captured Description field and verify the saved value is shown in the grid.
- `40.50.060.350.200.300` View environmental health and safety values — Prerequisite: the page is available to the reviewer. Open the captured grid and confirm each captured column label without changing data.

### Manage engineering changes on change orders in Dynamics 365 Supply Chain Management (40.50.060.375)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365, this scenario supports tracking engineering changes, their impact, and approvals as part of the change order process.

#### Manage engineering changes on a change order (40.50.060.375.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for manage engineering changes on a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.375.100.100` Manage the engineering changes — Test case: manage the engineering changes.

### Manage material disposal codes on change order in Dynamics 365 Supply Chain Management (40.50.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario enables users to assign and track material disposal codes for items affected by change orders, supporting compliance and traceability.

#### Manage material disposition codes on a change order (40.50.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for manage material disposition codes on a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.400.100.100` Set material disposition codes — Test case: set material disposition codes.

#### Create and configure material disposal codes in Dynamics 365 Supply Chain Management (40.50.060.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Setup > Engineering change management > Material disposal codes
- Menu item: &mi=Display:EngChgEcmMaterialDisposition
- Functional area: Functional areas > Operations > Item management > Engineering

Create a material disposal code using only the captured setup controls. During discovery, ask how Description and Material disposal code should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.060.400.200.100` Create a material disposal code — Use only the captured controls and stop after Save.

### Manage checks on a change order in Dynamics 365 Supply Chain Management (40.50.060.425)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365, this scenario supports configuring and enforcing required checks (e.g., compliance, readiness) before a change order is approved or implemented.

#### Manage checks on a change order (40.50.060.425.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for manage checks on a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.425.100.100` Run and review change order checks — Test case: run and review change order checks.

### Manually create a change order in Dynamics 365 Supply Chain Management (40.50.060.450)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

This scenario allows users to initiate a change order directly in Dynamics 365, specifying affected products, changes, and workflow steps.

#### Manually create a change order (40.50.060.450.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for manually create a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.450.100.100` Create the change order manually — Test case: create the change order manually.
- `40.50.060.450.100.200` Add impacted products — Test case: add impacted products.

### Release product structures in Dynamics 365 Supply Chain Management (40.50.060.475)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365, this scenario involves finalizing and releasing product structures (BOMs, formulas, routings) for use in production and transactions.

#### Release product structures from a change order (40.50.060.475.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Engineering change management
- Products: Supply Chain Management
- Menu path: Engineering change management > Engineering change orders
- Menu item: EngChgEcmHeaderDetailsGrid
- Functional area: Functional areas > Operations > Item management > Engineering

System process for release product structures from a change order, grounded in the EngChgEcmHeaderDetailsGrid form.

Test cases:

- `40.50.060.475.100.100` Release product structures — Test case: release product structures.

## Manage bills of materials (40.50.100.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.1.4.2 Manage bills of material
- Functional area: Business process catalog > Design to retire

In Dynamics 365 finance and operations apps, this process involves creating, updating, and maintaining BOMs for products, supporting versioning, approvals, and integration with production and inventory.

### Maintain bill of materials versions in Dynamics 365 Supply Chain Management (40.50.100.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

In base Dynamics 365 finance and operations apps, maintaining bill of materials (BOM) versions allows users to create, update, and track different versions of BOMs for products. This includes managing changes to components, quantities, and structure over time, supporting manufacturing, costing, and compliance needs. Users can activate, retire, or revise BOMs, and link them to specific products or product variants. The system provides workflows for BOM approval, version control, and audit trails, as well as reporting on BOM usage and changes. Integrations may include connections to engineering systems or external product lifecycle management (PLM) tools, while configurations involve setting up BOM versioning rules, approval workflows, and security roles. Migration tasks would focus on importing existing BOM data and version history from legacy systems into Dynamics 365.

#### Approve a bill of materials version (40.50.100.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process derived from the BOMTable form: approve a bill of materials version.

Test cases:

- `40.50.100.100.100.100` Approve the BOM — Test case: approve the bom.

#### Validate a bill of materials version (40.50.100.100.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process derived from the BOMTable form: validate a bill of materials version.

Test cases:

- `40.50.100.100.200.100` Check the BOM version — Test case: check the bom version.

#### Copy a bill of materials version (40.50.100.100.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process derived from the BOMTable form: copy a bill of materials version.

Test cases:

- `40.50.100.100.300.100` Copy a BOM — Test case: copy a bom.

### Maintain product and product master version in Dynamics 365 Supply Chain Management (40.50.100.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product masters
- Menu item: EcoResProductMasterListPage
- Functional area: Functional areas > Operations > Item management > Product information management

In base Dynamics 365 finance and operations apps, maintaining product and product master versions involves managing the lifecycle of products and their master records, including attributes, variants, and version control. This supports tracking changes to product definitions, specifications, and configurations over time. The system allows users to create new product versions, update attributes, and manage product master data, with options for approval workflows, audit trails, and reporting on product changes. Integrations may include connections to external catalog or compliance systems, and configurations involve setting up product versioning, attribute management, and security roles. Migration tasks would focus on importing product master data and version history from legacy systems.

#### Maintain product and product master version (40.50.100.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product masters
- Menu item: EcoResProductMasterListPage
- Functional area: Functional areas > Operations > Item management > Product information management

System process for maintain product and product master version, grounded in the EcoResProductMasterListPage form.

Test cases:

- `40.50.100.200.100.100` Create and configure the record — Test case: create and configure the record.

## Manage formulas (40.50.200.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.1.4.2 Manage bills of material
- Functional area: Business process catalog > Design to retire

### Maintain formula versions in Dynamics 365 Supply Chain Management (40.50.200.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Maintain formula versions (40.50.200.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

System process for maintain formula versions, grounded in the PmfFormulaTable form.

Test cases:

- `40.50.200.100.100.100` Create a formula version — Test case: create a formula version.
- `40.50.200.100.100.200` Approve a formula version — Test case: approve a formula version.
- `40.50.200.100.100.300` Copy a formula version — Test case: copy a formula version.

## Maintain product costs (40.50.300.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.1.4 Manage product and service master data
- Functional area: Business process catalog > Design to retire

This process in Dynamics 365 finance and operations apps covers setting up and updating product cost data, including standard, weighted average, or actual costs, and supporting cost rollups and analysis.

### Define costing behavior for stocked (tangible) products with item model groups in Dynamics 365 Supply Chain Management (40.50.300.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Control costing behavior by configuring item model groups in Dynamics 365 Supply Chain Management

- Define costing behavior for stocked (tangible) products with item model groups in Dynamics 365 SCM
- Define costing behavior for non-stocked (tangible) products with item model groups in Dynamics 365 SCM
- Define costing behavior for non-stocked (service) products with item model groups in Dynamics 365 SCM

#### Define costing behavior for stocked (tangible) products with item model groups (40.50.300.010.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for define costing behavior for stocked (tangible) products with item model groups, grounded in the InventModelGroup form.

Test cases:

- `40.50.300.010.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.010.100.200` Use Related items — Test case: use related items.
- `40.50.300.010.100.300` Delete the record — Test case: delete the record.

### Define costing behavior for non-stocked (tangible) products with item model groups in Dynamics 365 Supply Chain Management (40.50.300.020)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Control costing behavior by configuring item model groups in Dynamics 365 Supply Chain Management * Define costing behavior for stocked (tangible) products with item model groups in Dynamics 365 SCM * Define costing behavior for non-stocked (tangible) products with item model groups in Dynamics 365 SCM * Define costing behavior for non-stocked (service) products with item model groups in Dynamics 365 SCM

#### Define costing behavior for non-stocked (tangible) products with item model groups (40.50.300.020.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for define costing behavior for non-stocked (tangible) products with item model groups, grounded in the InventModelGroup form.

Test cases:

- `40.50.300.020.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.020.100.200` Use Related items — Test case: use related items.
- `40.50.300.020.100.300` Delete the record — Test case: delete the record.

### Define costing behavior for non-stocked (service) products with item model groups in Dynamics 365 Supply Chain Management (40.50.300.030)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

Dynamics 365 finance and operations apps allows item model groups to be set for service items, typically not inventoried, to control cost posting and tracking.

#### Define costing behavior for non-stocked (service) products with item model groups (40.50.300.030.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory > Item model groups
- Menu item: InventModelGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/include-physical-value; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-date-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/lifo-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/moving-average; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-date; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/weighted-average-physical-value-marking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quarantine-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/reserve-inventory-quantities; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/shelf-life; https://learn.microsoft.com/dynamics365/supply-chain/production-control/override-default-reservation-principle; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/reserve-same-batch-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wms-only-mode-exchange-data

System process for define costing behavior for non-stocked (service) products with item model groups, grounded in the InventModelGroup form.

Test cases:

- `40.50.300.030.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.030.100.200` Use Related items — Test case: use related items.
- `40.50.300.030.100.300` Delete the record — Test case: delete the record.

### Use marking to match between receipts and issues in Dynamics 365 Supply Chain Management (40.50.300.040)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Pass actual receipt costs to a drop shipment (direct delivery) sales order in Dynamics 365 SCM Manually select receipts to pass actual costs to a sales order from a purchase or production order in Dynamics 365 SCM (marking)

### Use the costing sheet to define a cost breakdown in Dynamics 365 Supply Chain Management (40.50.300.050)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

Add a flat amount to the cost of purchased or produced items (Rates) in Dynamics 365 SCM Add a percentage to the cost of purchases or produced items (Surcharges) in Dynamics 365 SCM Add a cost per unit based on weight or volume of purchased or produced items (Unit-based costs) in Dynamics 365 SCM

Direct Indirect costs

#### Configure inventory cost groups in Dynamics 365 Supply Chain Management (40.50.300.050.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Inventory accounting policies setup > Cost groups
- Menu item: &mi=Display:BOMCostGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/cost-groups

Configure and maintain Cost management > Inventory accounting policies setup > Cost groups for the parent scenario.

Test cases:

- `40.50.300.050.010.100` View an inventory cost group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Use the costing sheet to define a cost breakdown (40.50.300.050.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

System process for use the costing sheet to define a cost breakdown, grounded in the CostSheetDesigner form.

Test cases:

- `40.50.300.050.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.050.100.200` Use Validate — Test case: use validate.

### Define multiple costs for a product by using the global inventory accounting add-in for Dynamics 365 Supply Chain Management (40.50.300.060)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Add a flat amount to the cost of purchased or produced items (Rates) in Dynamics 365 SCM Add a percentage to the cost of purchases or produced items (Surcharges) in Dynamics 365 SCM Add a cost per unit based on weight or volume of purchased or produced items (Unit-based costs) in Dynamics 365 SCM Direct  Indirect costs

#### Configure global inventory accounting cost element policies (40.50.300.060.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Global inventory accounting > Policies > Cost element policies
- Menu item: &mi=Display:CostConfigurationCostElementDerivationPolicy
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Global inventory accounting > Policies > Cost element policies for the parent scenario.

Test cases:

- `40.50.300.060.050.010` Create cost element policy — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.050.020` View cost element policy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.050.030` Delete cost element policy — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.050.040` Create procurement cost element derivation rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

#### Configure global inventory accounting conventions in Dynamics 365 Supply Chain Management (40.50.300.060.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Supply Chain Management
- Menu path: Global inventory accounting > Setup > Conventions
- Menu item: &mi=Display:CostConfigurationConvention
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/global-inventory-accounting/conventions

Configure and maintain Global inventory accounting > Setup > Conventions for the parent scenario.

Test cases:

- `40.50.300.060.060.100` View a global inventory accounting convention — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure global inventory accounting cost element lists (40.50.300.060.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Global inventory accounting > Setup > Cost element lists
- Menu item: &mi=Display:CostConfigurationCostElementList
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Global inventory accounting > Setup > Cost element lists for the parent scenario.

Test cases:

- `40.50.300.060.070.010` Create cost element list — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.070.020` View cost element list — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.070.030` Delete cost element list — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.070.040` Create cost element in cost element list — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

#### Configure global inventory accounting price lists (40.50.300.060.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Global inventory accounting > Setup > Price lists
- Menu item: &mi=Display:CostConfigurationPriceList
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Global inventory accounting > Setup > Price lists for the parent scenario.

Test cases:

- `40.50.300.060.080.010` Create global inventory accounting price list — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.080.020` View global inventory accounting price list — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.080.030` Delete global inventory accounting price list — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.080.040` Create costing version for global inventory accounting price list — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `40.50.300.060.080.050` Delete costing version from global inventory accounting price list — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure input measurement basis policies in Dynamics 365 Supply Chain Management (40.50.300.060.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Global inventory accounting > Policies > Input measurement basis policies
- Menu item: &mi=Display:CostConfigurationInputMeasurementBasis
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure the captured input measurement basis policy and its Rules values for Global inventory accounting. During discovery, ask how the organization chooses measurement bases and valuation inputs for each accounting policy, who owns changes to price lists and exchange-rate practices, and where a separate policy is needed. Listen for competing valuation methods, duplicate policies across module paths, unclear policy ownership, and period-specific price or exchange-rate controls. During discovery, ask how Input measurement basis policy, Exchange rate, and Input measurement basis should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Input measurement basis policy, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `40.50.300.060.100.100` Enter an input measurement basis policy — Prerequisite: the accounting design owner has supplied the policy and rule values. Select the captured New action and enter only the captured policy and Rules fields; stop without inferring Save or persistence.

### Configure cost accounting ledger integration in Dynamics 365 Supply Chain Management (40.50.300.070)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure how cost accounting integrates operational cost data with the ledger in Dynamics 365 Supply Chain Management. This scenario combines resource and production group integration, financial dimension links, ledger parameters, posting rules, and transaction combinations into one coherent accounting integration policy.

#### Configure resource-group ledger integration for cost accounting in Dynamics 365 Supply Chain Management (40.50.300.070.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Resource groups
- Menu item: &mi=Display:LedgerWrkCtrResourceGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Ledger integration policies setup > Resource groups for the parent scenario.

Test cases:

- `40.50.300.070.010.100` View resource-group ledger integration — Validate the read action for view resource-group ledger integration.

#### Configure production-group ledger integration for cost accounting in Dynamics 365 Supply Chain Management (40.50.300.070.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Production groups
- Menu item: &mi=Display:ProdGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/pstg-prfles-ovrvw; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles

Configure and maintain Cost management > Ledger integration policies setup > Production groups for the parent scenario.

Test cases:

- `40.50.300.070.020.100` Create production-group ledger integration — Validate the create action for create production-group ledger integration.
- `40.50.300.070.020.200` View production-group ledger integration — Validate the read action for view production-group ledger integration.
- `40.50.300.070.020.300` Update production-group ledger integration — Validate the update action for update production-group ledger integration.
- `40.50.300.070.020.400` Delete production-group ledger integration — Validate the delete action for delete production-group ledger integration.

#### Configure resource ledger integration for cost accounting in Dynamics 365 Supply Chain Management (40.50.300.070.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Resources
- Menu item: &mi=Display:LedgerWrkCtrTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Ledger integration policies setup > Resources for the parent scenario.

Test cases:

- `40.50.300.070.030.100` View resource ledger integration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure financial dimension links for cost accounting in Dynamics 365 Supply Chain Management (40.50.300.070.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Dimension link
- Menu item: &mi=Display:InventSiteDimensionLink
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/financial-dimension-links

Configure and maintain Cost management > Ledger integration policies setup > Dimension link for the parent scenario.

Test cases:

- `40.50.300.070.040.100` View financial dimension link — Validate the read action for view financial dimension link.
- `40.50.300.070.040.200` Update financial dimension link — Validate the update action for update financial dimension link.

#### Configure cost accounting ledger integration parameters in Dynamics 365 Supply Chain Management (40.50.300.070.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Parameters
- Menu item: &mi=Display:CostReconciliationParameters
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Ledger integration policies setup > Parameters for the parent scenario.

Test cases:

- `40.50.300.070.050.100` View cost accounting ledger integration parameters — Validate the read action for view cost accounting ledger integration parameters.
- `40.50.300.070.050.200` Update cost accounting ledger integration parameters — Validate the update action for update cost accounting ledger integration parameters.

#### Configure cost accounting posting rules in Dynamics 365 Supply Chain Management (40.50.300.070.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Posting
- Menu item: &mi=Display:InventPosting
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/inventory-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/inventory-posting-profiles; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/pstg-prfles-ovrvw; https://learn.microsoft.com/dynamics365/finance/general-ledger/purchase-order-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/finance/general-ledger/sales-order-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/standard-cost-variance-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/fixed-receipt-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/post-to-charge-account-accounting-principle; https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/set-up-sales-commission-rules

Configure and maintain Cost management > Ledger integration policies setup > Posting for the parent scenario.

Test cases:

- `40.50.300.070.060.100` Create cost accounting posting rule — Validate the create action for create cost accounting posting rule.
- `40.50.300.070.060.200` View cost accounting posting rule — Validate the read action for view cost accounting posting rule.
- `40.50.300.070.060.300` Update cost accounting posting rule — Validate the update action for update cost accounting posting rule.
- `40.50.300.070.060.400` Delete cost accounting posting rule — Validate the delete action for delete cost accounting posting rule.
- `40.50.300.070.060.500` Attempt to create cost accounting posting rule without main account — Validate the negative action for attempt to create cost accounting posting rule without main account.
- `40.50.300.070.060.600` Create a bounded cost accounting posting rule — Execute only the exact captured field, tab, and command interactions and stop after invoking Save without asserting persistence or business outcome.

#### Configure cost accounting transaction combinations in Dynamics 365 Supply Chain Management (40.50.300.070.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Transaction combinations
- Menu item: &mi=Display:InventPostingParameters
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-post-inventory-main-accounts-by-site

Configure and maintain Cost management > Ledger integration policies setup > Transaction combinations for the parent scenario.

Test cases:

- `40.50.300.070.070.100` View cost accounting transaction combinations — Validate the read action for view cost accounting transaction combinations.
- `40.50.300.070.070.200` Update cost accounting transaction combinations — Validate the update action for update cost accounting transaction combinations.

### Define default inventory costs in Dynamics 365 Supply Chain Management (40.50.300.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Dynamics 365 finance and operations apps allows setting default inventory costs for products, used in transactions and cost calculations.

#### Configure inventory accounting parameters in Dynamics 365 Supply Chain Management (40.50.300.100.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Inventory accounting policies setup > Parameters
- Menu item: &mi=Display:CostInventParameters
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Inventory accounting policies setup > Parameters for the parent scenario.

Test cases:

- `40.50.300.100.040.100` View inventory accounting parameters — Validate the read action for view inventory accounting parameters.
- `40.50.300.100.040.200` Update inventory accounting parameters — Validate the update action for update inventory accounting parameters.

#### Define default inventory costs (40.50.300.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

System process for define default inventory costs, grounded in the CostingVersion form.

Test cases:

- `40.50.300.100.100.100` Create and configure the record — Test case: create and configure the record.

### Define default purchase costs in Dynamics 365 Supply Chain Management (40.50.300.110)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Default purchase costs can be set for products to streamline purchasing and cost calculations.

#### Define default purchase costs (40.50.300.110.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

System process for define default purchase costs, grounded in the CostingVersion form.

Test cases:

- `40.50.300.110.100.100` Create and configure the record — Test case: create and configure the record.

### Define flat rates for indirect costs in Dynamics 365 Supply Chain Management (40.50.300.120)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

Flat rates for indirect costs (e.g., overhead) can be configured in Dynamics 365 finance and operations apps to apply consistent surcharges to product costs.

#### Define flat rates for indirect costs (40.50.300.120.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

System process for define flat rates for indirect costs, grounded in the CostSheetDesigner form.

Test cases:

- `40.50.300.120.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.120.100.200` Use Validate — Test case: use validate.

### Define input unit based indirect costs in Dynamics 365 Supply Chain Management (40.50.300.130)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

Input unit based indirect costs allocate overhead based on input quantities.

#### Define input unit based indirect costs (40.50.300.130.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

System process for define input unit based indirect costs, grounded in the CostSheetDesigner form.

Test cases:

- `40.50.300.130.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.130.100.200` Use Validate — Test case: use validate.

### Define output unit based indirect costs in Dynamics 365 Supply Chain Management (40.50.300.140)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

Output unit based indirect costs allocate overhead based on output quantities.

#### Define output unit based indirect costs (40.50.300.140.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

System process for define output unit based indirect costs, grounded in the CostSheetDesigner form.

Test cases:

- `40.50.300.140.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.140.100.200` Use Validate — Test case: use validate.

### Define standard costs in Dynamics 365 Supply Chain Management (40.50.300.150)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Standard costs can be set for products in Dynamics 365 finance and operations apps, supporting variance analysis and cost control.

#### Configure manufacturing accounting parameters in Dynamics 365 Supply Chain Management (40.50.300.150.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Manufacturing policies setup > Parameters
- Menu item: &mi=Display:CostProdParameters
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Manufacturing accounting policies setup > Parameters for the parent scenario.

Test cases:

- `40.50.300.150.080.100` View manufacturing accounting parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure manufacturing accounting parameters by site in Dynamics 365 Supply Chain Management (40.50.300.150.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Manufacturing policies setup > Parameters by site
- Menu item: &mi=Display:CostProdParametersSite
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Manufacturing accounting policies setup > Parameters by site for the parent scenario.

Test cases:

- `40.50.300.150.090.100` View manufacturing accounting parameters by site — - Read access to Parameters by site in the requested legal entity. - Explicit site and enough caller-supplied context to distinguish a unique parameter row; Site alone is not a full unique key. - Optional expected posting and scrap values must be supplied explicitly, never taken from an empty form. - Begin at the Dynamics 365 home page; no writes or Save.

#### Define standard costs (40.50.300.150.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

System process for define standard costs, grounded in the CostingVersion form.

Test cases:

- `40.50.300.150.100.100` Create and configure the record — Test case: create and configure the record.

#### Configure manufacturing accounting for resource groups in Dynamics 365 Supply Chain Management (40.50.300.150.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Manufacturing accounting policies setup > Resource groups
- Menu item: &mi=Display:WrkCtrResourceGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/pstg-prfles-ovrvw; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/production-control/manage-subcontract-work-production; https://learn.microsoft.com/dynamics365/supply-chain/production-control/operations-resources; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/define-discrete-manufacturing-resource-group; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/define-lean-manufacturing-work-cells; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11

Configure and maintain Cost management > Manufacturing accounting policies setup > Resource groups for the parent scenario.

Test cases:

- `40.50.300.150.110.100` Create manufacturing accounting resource group — Validate the create action for create manufacturing accounting resource group.
- `40.50.300.150.110.200` View manufacturing accounting resource group — Validate the read action for view manufacturing accounting resource group.
- `40.50.300.150.110.300` Update manufacturing accounting resource group — Validate the update action for update manufacturing accounting resource group.
- `40.50.300.150.110.400` Delete manufacturing accounting resource group — Validate the delete action for delete manufacturing accounting resource group.
- `40.50.300.150.110.500` Attempt to create manufacturing accounting resource group without site — Validate the negative action for attempt to create manufacturing accounting resource group without site.
- `40.50.300.150.110.600` Validate and conditionally assign an existing resource group's production unit — For each approved existing @resourceGroup in explicit @company, read its production unit and warehouse/site context. Change only Production unit when @assignIfDifferent is explicitly true and the current value differs from approved existing @productionUnit. Otherwise do not Save. Never invoke the broad Update, rename the group or change Site/locations/calendars/resources. Capture header before-images, Save at most once for a requested difference, independently reopen and compare exact group/unit and unchanged other header fields. Mismatch or uncertain commit is reported without replay or rollback.

#### Configure manufacturing cost categories in Dynamics 365 Supply Chain Management (40.50.300.150.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Manufacturing accounting policies setup > Cost categories
- Menu item: &mi=Display:RouteCostCategory
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Manufacturing accounting policies setup > Cost categories for the parent scenario.

Test cases:

- `40.50.300.150.120.100` Create manufacturing cost category — Create the approved manufacturing route-cost category through actual RouteCostCategory, which opens ProjCategory in its Production context. Resolve the required shared-category reference, enter the supplied name and requested Usage/Production/posting settings, then Save/reopen for comparison. Optional Use in Project does not change this manufacturing owner; cost price is a readonly output and the Price action is separate.
- `40.50.300.150.120.200` View manufacturing cost category — Validate the read action for view manufacturing cost category.
- `40.50.300.150.120.300` Update manufacturing cost category — Validate the update action for update manufacturing cost category.
- `40.50.300.150.120.400` Delete manufacturing cost category — Validate the delete action for delete manufacturing cost category.
- `40.50.300.150.120.500` Price manufacturing cost category — Validate the update action for price manufacturing cost category.

#### Configure manufacturing accounting for route groups in Dynamics 365 Supply Chain Management (40.50.300.150.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Manufacturing accounting policies setup > Route groups
- Menu item: &mi=Display:RouteGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/routes-operations

Configure and maintain Cost management > Manufacturing accounting policies setup > Route groups for the parent scenario.

Test cases:

- `40.50.300.150.130.100` Create manufacturing accounting route group — Validate the create action for create manufacturing accounting route group.
- `40.50.300.150.130.200` View manufacturing accounting route group — Validate the read action for view manufacturing accounting route group.
- `40.50.300.150.130.300` Update manufacturing accounting route group — Validate the update action for update manufacturing accounting route group.
- `40.50.300.150.130.400` Delete manufacturing accounting route group — Validate the delete action for delete manufacturing accounting route group.

#### Configure shared categories for manufacturing accounting in Dynamics 365 Supply Chain Management (40.50.300.150.140)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Manufacturing accounting policies setup > Shared categories
- Menu item: &mi=Display:TrvSharedCategory
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Cost management > Manufacturing accounting policies setup > Shared categories for the parent scenario.

Test cases:

- `40.50.300.150.140.010` Create shared category — Verify the Create action for shared category on Cost management > Manufacturing accounting policies setup > Shared categories.
- `40.50.300.150.140.020` View shared category — Verify the View action for shared category on Cost management > Manufacturing accounting policies setup > Shared categories.
- `40.50.300.150.140.030` Update shared category — Verify the Update action for shared category on Cost management > Manufacturing accounting policies setup > Shared categories.
- `40.50.300.150.140.040` Delete shared category — Verify the Delete action for shared category on Cost management > Manufacturing accounting policies setup > Shared categories.

#### Create and configure a standard cost conversion in Dynamics 365 Supply Chain Management (40.50.300.150.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Inventory accounting policies setup > Standard cost conversions
- Menu item: InventStdCostConv
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Create and review a standard cost conversion definition on InventStdCostConv in the approved company under Define standard costs (40.50.300.150). The existing Add definition case .100 supplies the user-defined costing version identifier, approved existing default model group and explicit transition/conversion dates; its Save generates the dedicated costing version documented by Microsoft. Reuse an existing exact matching definition rather than recreate it. Independently read the saved definition and generated version. This Setup scope does not add/convert items, advance status, activate costs, close inventory, revalue or post.

Test cases:

- `40.50.300.150.210.100` Add standard cost conversion — Create the approved conversion definition only, not the inventory conversion. Before Add, require the caller's company, supplied new @version, approved existing standard-cost @defaultmodelgroup, @transitiondate and @conversiondate, with optional @description. Confirm the conversion-program preconditions, including completed existing conversion records and an inventory close one day before the transition start; accept retained accounting-owner evidence without executing those procedures here. Dates define the approved transition period, which may be one day. Inspect existing definitions by Version and both dates; reuse an exact existing match or stop on collision/ambiguity/uncertain prior Save rather than create twice. Enter only the approved definition fields and read initial Status, never assign an unevidenced enum/default or use Update status/Ready. Save once; Microsoft documents generation of its costing version on that Save. Independently reopen and compare the exact six header values, then read the generated version using known CostingVersion navigation. The bounded result is a saved definition and observed generated-version identity/Overview, not item readiness, completed conversion, activated costs or ledger impact.
- `40.50.300.150.210.200` View standard cost conversion — Starting from the Standard cost conversions page, perform the profile-supported operation: View standard cost conversion.
- `40.50.300.150.210.300` Update standard cost conversion status — Starting from the Standard cost conversions page, perform the profile-supported operation: Update standard cost conversion status.
- `40.50.300.150.210.400` Open costing versions — Starting from the Standard cost conversions page, perform the profile-supported operation: Open costing versions.
- `40.50.300.150.210.500` Remove standard cost conversion — Starting from the Standard cost conversions page, perform the profile-supported operation: Remove standard cost conversion.

#### Add items to a standard cost conversion in Dynamics 365 Supply Chain Management (40.50.300.150.220)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Inventory accounting policies setup > Standard cost conversions
- Menu item: InventStdCostConv
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the cached Standard cost conversions surface to add items to a standard cost conversion in Dynamics 365 Supply Chain Management. Follow captured controls only.

Test cases:

- `40.50.300.150.220.100` Add item to standard cost conversion — Starting from the Standard cost conversions page, perform the profile-supported operation: Add item to standard cost conversion.
- `40.50.300.150.220.200` Check converted items — Starting from the Standard cost conversions page, perform the profile-supported operation: Check converted items.
- `40.50.300.150.220.300` Set converted items ready — Starting from the Standard cost conversions page, perform the profile-supported operation: Set converted items ready.

### Define surcharges (percentages) for indirect costs in Dynamics 365 Supply Chain Management (40.50.300.160)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

Surcharges can be configured to add percentage-based indirect costs to product costs.

#### Define surcharges (percentages) for indirect costs (40.50.300.160.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Costing sheet setup
- Menu item: CostSheetDesigner
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-sheets

System process for define surcharges (percentages) for indirect costs, grounded in the CostSheetDesigner form.

Test cases:

- `40.50.300.160.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.160.100.200` Use Validate — Test case: use validate.

### Define costing versions in Dynamics 365 Supply Chain Management (40.50.300.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Costing versions in Dynamics 365 finance and operations apps allow tracking of historical and planned costs for products.

#### Configure predetermined cost calculation groups in Dynamics 365 Supply Chain Management (40.50.300.200.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Calculation groups
- Menu item: &mi=Display:BOMCalcGroup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculation-groups; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/information-used-bom-calculations-standard-costs

Configure and maintain Cost management > Predetermined cost policies setup > Calculation groups for the parent scenario.

Test cases:

- `40.50.300.200.020.010` Create calculation group — Verify the Create action for calculation group on Cost management > Predetermined cost policies setup > Calculation groups.
- `40.50.300.200.020.020` View calculation group — Verify the View action for calculation group on Cost management > Predetermined cost policies setup > Calculation groups.
- `40.50.300.200.020.030` Update calculation group — Verify the Update action for calculation group on Cost management > Predetermined cost policies setup > Calculation groups.
- `40.50.300.200.020.040` Delete calculation group — Verify the Delete action for calculation group on Cost management > Predetermined cost policies setup > Calculation groups.

#### Define costing versions (40.50.300.200.100)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Define a costing version for the approved planned, standard or conversion cost policy. Maintain its identifier, costing type, change/activation blocks and requested Recording and Calculation configuration separately from creating item costs, calculating a rollup or activating prices.

Test cases:

- `40.50.300.200.100.100` Create and configure a costing version — Create the approved new costing version from Cost management > Predetermined cost policies setup. Supply its required Version and intended Name/type/block policy, requested Recording and Calculation controls, and conditional site/fallback references. Save once and independently reopen the same version for comparison; no cost calculation, rollup or activation is performed.

### Perform cost rollup calculations for bills of materials in Dynamics 365 Supply Chain Management (40.50.300.210)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

Dynamics 365 finance and operations apps can calculate total BOM costs by rolling up component and labor costs.

#### Perform cost rollup calculations for bills of materials (40.50.300.210.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials and formulas > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

System process for perform cost rollup calculations for bills of materials, grounded in the BOMTable form.

Test cases:

- `40.50.300.210.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.300.210.100.200` Use Designer — Test case: use designer.
- `40.50.300.210.100.300` Use Copy — Test case: use copy.
- `40.50.300.210.100.400` Delete the record — Test case: delete the record.

### Perform cost rollup calculations for formulas in Dynamics 365 Supply Chain Management (40.50.300.220)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Formulas are used for process manufacturing to calculate costs for recipes or blends.

#### Perform cost rollup calculations for formulas (40.50.300.220.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

System process for perform cost rollup calculations for formulas, grounded in the CostingVersion form.

Test cases:

- `40.50.300.220.100.100` Run the formula cost calculation — Test case: run the formula cost calculation.

### Perform cost rollup calculations  for kitting bundles in Dynamics 365 Supply Chain Management (40.50.300.230)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Dynamics 365 finance and operations apps can calculate landed costs for purchased items, including freight and duties.

#### Perform cost rollup calculations  for kitting bundles (40.50.300.230.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

System process for perform cost rollup calculations  for kitting bundles, grounded in the CostingVersion form.

Test cases:

- `40.50.300.230.100.100` Create and configure the record — Test case: create and configure the record.

### Perform cost rollup calculations for purchased items in Dynamics 365 Supply Chain Management (40.50.300.240)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Dynamics 365 finance and operations apps can calculate landed costs for purchased items, including freight and duties.

#### Perform cost rollup calculations for purchased items (40.50.300.240.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

System process for perform cost rollup calculations for purchased items, grounded in the CostingVersion form.

Test cases:

- `40.50.300.240.100.100` Create and configure the record — Test case: create and configure the record.

### Update costs periodically in Dynamics 365 Supply Chain Management (40.50.300.250)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

Dynamics 365 finance and operations apps supports periodic cost updates, including recalculation of inventory and BOM costs.

#### Update costs periodically (40.50.300.250.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Predetermined cost policies setup > Costing versions
- Menu item: CostingVersion
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/indirect-cost-posting; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-monthly-average-cost-model; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/bom-calculations; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/charges-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/costing-versions; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/manage-standard-cost-updates; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/prerequisites-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/restrictions-costing-versions-standard-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/simulate-cost-changes-costing-version-planned-costs; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/standard-cost-conversion-overview; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-manufacturing-environment; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-new-manufactured-item; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/update-standard-costs-non-manufacturing-environment

System process for update costs periodically, grounded in the CostingVersion form.

Test cases:

- `40.50.300.250.100.100` Create and configure the record — Test case: create and configure the record.

## Manage product pricing (40.50.400.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- APQC: 2.1.4 Manage product and service master data
- Functional area: Business process catalog > Design to retire

In Dynamics 365 finance and operations apps, this process involves setting up and maintaining sales prices, price lists, customer-specific pricing, and discount structures, with reporting and analysis.

### Copy and revise pricing from previous trade agreement in Dynamics 365 Supply Chain Management (40.50.400.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Alt. sequence: 40.20.050.730
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Dynamics 365 finance and operations apps allows users to copy pricing from previous trade agreements and revise them for new periods or terms, streamlining annual price updates.

#### Copy from an existing trade agreement journal (40.50.400.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process derived from the PriceDiscAdmTable_Sales form: copy from an existing trade agreement journal.

Test cases:

- `40.50.400.100.100.100` Create a journal and copy posted lines — Test case: create a journal and copy posted lines.

#### Revise and repost prices (40.50.400.100.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process derived from the PriceDiscAdmTable_Sales form: revise and repost prices.

Test cases:

- `40.50.400.100.200.100` Update price lines and post — Test case: update price lines and post.

### Copy discounts from existing discounts in Dynamics 365 Supply Chain Management (40.50.400.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Alt. sequence: 40.20.050.740
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

This scenario enables users to copy discount structures from existing agreements to new ones, ensuring consistency and saving time.

#### Copy discounts from existing discounts (40.50.400.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for copy discounts from existing discounts, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.50.400.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.400.200.100.200` Use Lines — Test case: use lines.
- `40.50.400.200.100.300` Use Post — Test case: use post.
- `40.50.400.200.100.400` Delete the record — Test case: delete the record.

### Manage a confirmed purchase agreement in Dynamics 365 Supply Chain Management (40.50.400.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Purchase agreements
- Menu item: PurchAgreementListPage
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/control-access-purchase-agreements-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-agreement

This scenario involves creating and managing purchase agreements with vendors, setting agreed prices and terms for products over a period. In Dynamics 365 finance and operations apps, these agreements automate pricing and purchasing processes.

#### Manage a confirmed purchase agreement (40.50.400.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Purchase agreements
- Menu item: PurchAgreementListPage
- Functional area: Functional areas > Operations > Procurement > Purchase pricing and rebates
- References: https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/control-access-purchase-agreements-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-agreement

System process for manage a confirmed purchase agreement, grounded in the PurchAgreementListPage form.

Test cases:

- `40.50.400.300.100.100` Create and configure the record — Test case: create and configure the record.

### Manage a confirmed sales agreement in Dynamics 365 Supply Chain Management (40.50.400.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales agreements > Sales agreements
- Menu item: SalesAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/enter-sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/fulfill-sales-agreements

Sales agreements in Dynamics 365 finance and operations apps set terms and prices for customers over a period, automating sales order pricing.

#### Manage a confirmed sales agreement (40.50.400.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales agreements > Sales agreements
- Menu item: SalesAgreementListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/enter-sales-agreements; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/fulfill-sales-agreements

System process for manage a confirmed sales agreement, grounded in the SalesAgreementListPage form.

Test cases:

- `40.50.400.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.400.400.100.200` Use Confirmation — Test case: use confirmation.
- `40.50.400.400.100.300` Use Pro forma — Test case: use pro forma.

### Perform a price match for a product in the point of sale (POS) in Dynamics 365 Commerce (40.50.400.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

This scenario allows matching competitor prices at the POS, typically used in retail environments.

### Perform a price match for a product in the call center in Dynamics 365 Commerce (40.50.400.550)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Similar to POS price matching, this allows call center agents to match competitor prices.

### Manage approved rebates in Dynamics 365 Supply Chain Management (40.50.400.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Rebate management > Rebate management deals
- Menu item: TAMRebateDealListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Dynamics 365 finance and operations apps supports managing rebates, which are post-sale incentives or credits for customers or vendors.

#### Manage approved rebate deals (40.50.400.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Rebate management > Rebate management deals
- Menu item: TAMRebateDealListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for manage approved rebate deals, grounded in the TAMRebateDealListPage form.

Test cases:

- `40.50.400.600.100.100` Change the status of an approved rebate deal — Test case: change the status of an approved rebate deal.
- `40.50.400.600.100.200` Review rebate transactions — Test case: review rebate transactions.

### Manage active trade allowances in Dynamics 365 Supply Chain Management (40.50.400.650)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Trade allowance agreements
- Menu item: TAMListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-allowance

Trade allowances are promotional incentives or discounts managed in Dynamics 365 finance and operations apps.

#### Manage active trade allowances (40.50.400.650.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Trade allowance agreements
- Menu item: TAMListPage
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-allowance

System process for manage active trade allowances, grounded in the TAMListPage form.

Test cases:

- `40.50.400.650.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.400.650.100.200` Use Internal approved — Test case: use internal approved.
- `40.50.400.650.100.300` Use Confirmed — Test case: use confirmed.
- `40.50.400.650.100.400` Delete the record — Test case: delete the record.

### Maintain default prices on the product in Dynamics 365 Supply Chain Management (40.50.400.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Default prices are set for products to automate pricing on purchase and sales orders.

#### Maintain default prices on the product (40.50.400.700.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for maintain default prices on the product, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.50.400.700.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.400.700.100.200` Use Lines — Test case: use lines.
- `40.50.400.700.100.300` Use Post — Test case: use post.
- `40.50.400.700.100.400` Delete the record — Test case: delete the record.

## Manage product compliance (40.50.500.000)

- Work item type: Process
- Type: Governance
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft Purview
- APQC: 2.3.1.12 Conduct in-house product/service testing and evaluate feasibility
- Functional area: Business process catalog > Design to retire

This process in Dynamics 365 finance and operations apps supports tracking and managing compliance documentation, certifications, and regulatory requirements for products, with attachments and reporting.

### Manage Material Safety Data Sheets (MSDS) in Dynamics 365 Supply Chain Management (40.50.500.050)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product safety data sheet validity
- Menu item: PdsMRCValidityIntervalByCountry
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information

This scenario involves attaching and managing MSDS documents for products, ensuring safety and regulatory compliance for hazardous materials. Dynamics 365 finance and operations apps allows MSDS documents to be linked to product records and made available to users.

#### Manage Material Safety Data Sheets (MSDS) (40.50.500.050.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product safety data sheet validity
- Menu item: PdsMRCValidityIntervalByCountry
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/pim/product-information

System process for manage material safety data sheets (msds), grounded in the PdsMRCValidityIntervalByCountry form.

Test cases:

- `40.50.500.050.100.100` Set up product safety data sheet validity — Test case: set up product safety data sheet validity.
- `40.50.500.050.100.200` Attach and manage safety data sheet documents — Test case: attach and manage safety data sheet documents.

### Use environmental and safety compliance features in Dynamics 365 Supply Chain Management (40.50.500.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

Dynamics 365 finance and operations apps provides features to track environmental and safety compliance, such as hazardous material flags, regulatory codes, and compliance reporting.

### Use electronic reporting layouts to manage product compliance in Dynamics 365 Supply Chain Management (40.50.500.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

Electronic reporting layouts in Dynamics 365 finance and operations apps allow for the creation and management of compliance-related reports and documents, supporting regulatory requirements.

### Utilize master manufacturing record to manage compliance in Dynamics 365 Supply Chain Management (40.50.500.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

### Use Microsoft Purview Compliance Management to manage compliance for cloud based digital products (40.50.500.500)

- Work item type: Scenario
- Type: Governance
- Status: 30 - Updated
- Products: Other; Microsoft Purview
- Functional area: Functional areas > Operations > Item management

Microsoft Purview provides compliance management for cloud-based digital products, focusing on data governance and regulatory mandates.

### Use Azure Policy to manage compliance for digital based products (40.50.500.550)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

Azure Policy enforces compliance for digital products and cloud resources, ensuring adherence to organizational standards.

## Update product assortments (40.50.600.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- APQC: 2.1.4.8 Maintain process specification data
- Functional area: Business process catalog > Design to retire

In Dynamics 365 finance and operations apps, this process allows users to manage which products are available in specific assortments, catalogs, or channels, supporting segmentation and targeted offerings.

### Maintain assortments in Dynamics 365 Commerce (40.50.600.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > Assortments
- Menu item: RetailAssortmentGridView
- Functional area: Functional areas > Operations > Procurement > Procurement

This scenario involves grouping products into assortments for retail channels, enabling targeted product offerings and promotions in Dynamics 365 Commerce.

#### Maintain an assortment (40.50.600.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > Assortments
- Menu item: RetailAssortmentGridView
- Functional area: Functional areas > Operations > Procurement > Procurement

System process for maintain an assortment, grounded in the RetailAssortmentGridView form.

Test cases:

- `40.50.600.100.100.100` Edit assortment products and dates — Test case: edit assortment products and dates.
- `40.50.600.100.100.200` Republish the assortment — Test case: republish the assortment.
- `40.50.600.100.100.300` Copy an assortment — Test case: copy an assortment.

### Maintain catalog product categories in Dynamics 365 Supply Chain Management (40.50.600.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

This scenario allows users to organize products into categories for easier management, reporting, and process automation in Dynamics 365 finance and operations apps.

#### Maintain catalog product categories (40.50.600.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for maintain catalog product categories, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.50.600.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.600.200.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.50.600.200.100.300` Use Translations — Test case: use translations.
- `40.50.600.200.100.400` Delete the record — Test case: delete the record.

### Maintain catalogs in Dynamics 365 Supply Chain Management (40.50.600.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs
- Menu item: CatProcureCatalogListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

Catalogs in Dynamics 365 finance and operations apps are collections of products for internal or external use, supporting product selection and ordering.

#### Maintain a procurement catalog (40.50.600.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Catalogs > Procurement catalogs
- Menu item: CatProcureCatalogListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-catalogs; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-procurement-catalog

System process for maintain a procurement catalog, grounded in the CatProcureCatalogListPage form.

Test cases:

- `40.50.600.300.100.100` Edit the procurement catalog — Test case: edit the procurement catalog.
- `40.50.600.300.100.200` Republish or inactivate the catalog — Test case: republish or inactivate the catalog.
- `40.50.600.300.100.300` Copy a procurement catalog — Test case: copy a procurement catalog.

### Maintain retail product categories in Dynamics 365 Commerce (40.50.600.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

Retail product categories are used to organize products for retail channels in Dynamics 365 Commerce.

#### Maintain retail product categories (40.50.600.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Product information management
- Products: Commerce
- Menu path: Product information management > Setup > Categories and attributes > Category hierarchies
- Menu item: EcoResCategoryHierarchyListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/europe/transfer-transactions-intrastat; https://learn.microsoft.com/dynamics365/finance/public-sector/derived-financial-hierarchies-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/tasks/set-up-derived-financial-hierarchy-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/classify-product-category-hierarchies; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-hierarchy-product-classification

System process for maintain retail product categories, grounded in the EcoResCategoryHierarchyListPage form.

Test cases:

- `40.50.600.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.50.600.400.100.200` Use Associate hierarchy type — Test case: use associate hierarchy type.
- `40.50.600.400.100.300` Use Translations — Test case: use translations.
- `40.50.600.400.100.400` Delete the record — Test case: delete the record.

### Maintain catalogs to channels or customers in Dynamics 365 Commerce (40.50.600.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Operations > Procurement > Procurement

This scenario supports assigning catalogs to specific retail channels or customer groups in Dynamics 365 Commerce.

#### Maintain catalog-to-channel assignments (40.50.600.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Operations > Procurement > Procurement

System process for maintain catalog-to-channel assignments, grounded in the RetailCatalogs form.

Test cases:

- `40.50.600.500.100.100` Update catalog channel and customer assignments — Test case: update catalog channel and customer assignments.

### Maintain products hierarchies in Dynamics 365 Commerce (40.50.600.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Channel navigation categories
- Menu item: RetailNavigationHierarchyManagement
- Functional area: Functional areas > Operations > Procurement > Procurement

Product hierarchies in Dynamics 365 Commerce organize products for retail operations, supporting navigation and reporting.

#### Maintain product navigation hierarchies (40.50.600.600.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Channel navigation categories
- Menu item: RetailNavigationHierarchyManagement
- Functional area: Functional areas > Operations > Procurement > Procurement

System process for maintain product navigation hierarchies, grounded in the RetailNavigationHierarchyManagement form.

Test cases:

- `40.50.600.600.100.100` Update category nodes and product assignments — Test case: update category nodes and product assignments.
