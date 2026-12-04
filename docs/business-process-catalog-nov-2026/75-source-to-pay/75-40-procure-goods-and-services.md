# Procure goods and services (75.40.000.000)

End-to-end process: **Source to pay** (75.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2 Procure materials and services
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-procure-materials-services-overview

This process governs the operational execution of purchasing goods and services, including creation and management of purchase requisitions, purchase orders, blanket orders, planned purchases, and returns. It ensures that procurement activities align with approved budgets, sourcing strategies, and supplier contracts. The process supports consolidation of requisitions, automated PO generation, and integration with financial and inventory systems.

Scope & Outcomes

- Initiates procurement through requisitions and planned purchases
- Converts approved requisitions into purchase orders or blanket orders
- Manages vendor-specific pricing, delivery terms, and order confirmations
- Supports returns and adjustments for non-conforming goods
- Consolidates requisitions across departments or cost centers
- Ensures compliance with budget limits and approval workflows
- Outcomes include accurate PO records, timely deliveries, validated returns, and optimized procurement cycles

Key Components

- Purchase Requisitions: Internal requests for goods/services, routed through approval workflows. Can be consolidated across business units or cost centers.
- Purchase Orders (POs): Formal orders issued to suppliers, generated manually or automatically from approved requisitions or planned purchases.
- Blanket Orders: Long-term agreements with suppliers for recurring purchases, supporting release schedules and quantity tracking.
- Planned Purchases: Forecast-driven procurement based on demand planning, linked to production or project schedules.
- Returns: Managed through return orders or credit memos for defective, excess, or incorrect goods.
- Requisition Consolidation: Combines multiple requests into a single PO to optimize supplier engagement and reduce administrative overhead.

Technology Support

- Dynamics 365 SCM

- Purchase requisition and PO workflows
- Blanket order management
- Planned purchase integration with MRP and demand forecasting
- Return order processing and inventory adjustments
- Budget control and approval routing
- Dynamics 365 Business Central

- Simplified PO creation and vendor management
- Purchase invoice matching and payment processing
- Return handling and credit memo generation
- Integration with financial dimensions and cost centers

Roles & Responsibilities

- Requesters: Initiate requisitions, provide specifications, confirm receipt
- Procurement Managers: Review requisitions, issue POs, manage supplier communication
- Finance/AP: Validate budget availability, process payments, manage returns
- Warehouse/Receiving: Confirm delivery, inspect goods, initiate returns
- Category Managers: Oversee blanket orders, planned purchases, and supplier performance

Deliverables

- Approved purchase requisitions
- Issued purchase orders and blanket agreements
- Consolidated requisition reports
- Return order documentation
- Spend and delivery performance dashboards


## Raise purchase requisitions (75.40.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-raise-purchase-requisitions-overview

Initiates the procurement cycle by capturing internal demand for goods or services. Purchase requisitions (PRs) can be created manually, through punch-out catalogs, or integrated from external systems. Supports both item-based and category-based requisition lines, enabling flexible sourcing aligned with business needs.

Scope & Outcomes Covers creation, submission, and approval of purchase requisitions. Supports manual entry, catalog-based selection, and automated integrations. Outcomes include approved requisitions ready for conversion to purchase orders, visibility into demand, and alignment with budget and sourcing policies.

Requisition Types

- Item-based lines: Specific SKUs or inventory items with quantity, unit price, and delivery details.
- Category-based lines: Non-catalog goods or services grouped by procurement category, often used for indirect spend.
- Punch-out requisitions: Real-time integration with supplier catalogs for dynamic item selection and pricing.
- Integrated requisitions: Automatically generated from external systems (e.g., project management, maintenance, or planning tools).

Entry Methods

- Manual creation via procurement workspace or employee self-service.
- Punch-out catalog selection with automatic line population.
- Import from external systems using APIs or batch uploads.

Key Attributes Captured

- Requester details, cost center, business unit
- Item/category, quantity, unit price, delivery date
- Supplier (optional), justification, attachments
- Budget check, approval routing, policy flags

Operating Model

- Portal-driven requisition entry for employees and procurement teams
- Workflow automation for approvals based on thresholds, roles, and policies
- Integration with budget control and financial dimensions
- Requisition consolidation for bulk purchasing or blanket orders

Technology Support

- Dynamics 365 Supply Chain Management: Requisition creation, approval workflows, budget validation, and PO conversion
- Dynamics 365 Business Central: Simplified requisition entry, approval routing, and vendor linkage
- Punch-out integration: Connects to supplier-hosted catalogs for real-time item selection
- Workflow automation: Routes requisitions for approval based on spend limits and category rules

Roles & Responsibilities

- Requesters: Initiate requisitions, provide specifications, confirm receipt
- Procurement Managers: Review requisitions, validate sourcing strategy, approve or redirect
- Finance/AP: Validate budget availability, ensure auditability
- Category Managers: Oversee category-based requisitions, enforce preferred supplier usage

Deliverables

- Approved purchase requisitions
- Consolidated requisition reports
- Budget compliance logs
- Requisition-to-PO conversion records

### Manage purchase requisition in Dynamics 365 Supply Chain Management (75.40.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Data management workspace; Procurement and sourcing > Purchase requisitions > All purchase requisitions
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Create purchase requisition (75.40.010.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Create a new purchase requisition header and define defaults; Click Save.

Test cases:

- `75.40.010.100.100.100` Create purchase requisition header — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Enter requisition name, purpose, and requester details; Click Save.

#### Create and configure purchase requisition expenditure reviewer in Dynamics 365 Supply Chain Management (75.40.010.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Purchase requisition expenditure reviewers
- Menu item: PurchReqWorkflowParticipantExpenToken
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the cached Purchase requisition expenditure reviewers setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.40.010.100.110.100` Create purchase requisition expenditure reviewer — Perform the profile-supported operation "Create purchase requisition expenditure reviewer" for Purchase requisition expenditure reviewers from the cached PurchReqWorkflowParticipantExpenToken surface; do not infer continuation beyond captured controls.
- `75.40.010.100.110.200` View purchase requisition expenditure reviewer — Perform the profile-supported operation "View purchase requisition expenditure reviewer" for Purchase requisition expenditure reviewers from the cached PurchReqWorkflowParticipantExpenToken surface; do not infer continuation beyond captured controls.
- `75.40.010.100.110.300` Delete purchase requisition expenditure reviewer — Perform the profile-supported operation "Delete purchase requisition expenditure reviewer" for Purchase requisition expenditure reviewers from the cached PurchReqWorkflowParticipantExpenToken surface; do not infer continuation beyond captured controls.

#### Add lines to requisition (75.40.010.100.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Add a category-based line for non-catalog items; Click Save.

Test cases:

- `75.40.010.100.150.100` Add category line — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Select procurement category, enter description, quantity, and price; Click Save.
- `75.40.010.100.150.200` Add item line — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Select item number, quantity, and delivery details; Click Save.
- `75.40.010.100.150.300` Launch punchout session — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Open vendor punchout site and select products; Click Save.
- `75.40.010.100.150.400` Return punchout items to requisition — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Validate items return to requisition with correct pricing; Click Save.

#### Import purchase requisition from external system (75.40.010.100.275)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Data management workspace; Procurement and sourcing > Purchase requisitions > All purchase requisitions
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/data-import-export-job

From the main menu, navigate to Data management workspace; Import PR data via Data Management or integration; Click Save.

Test cases:

- `75.40.010.100.275.100` Import PR using data entity — From the main menu, navigate to Data management workspace; Use Purchase requisition header/line entities to import; Click Save.
- `75.40.010.100.275.200` Validate imported requisition — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Confirm imported PR appears in All purchase requisitions.

#### Submit requisition for approval (75.40.010.100.350)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase requisitions > All purchase requisitions
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Send requisition to workflow for approval; Click Save.

Test cases:

- `75.40.010.100.350.100` Submit PR to workflow — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Submit requisition and verify workflow status changes to In review.
- `75.40.010.100.350.200` Approve requisition — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Approve PR in workflow and confirm status updates to Approved.
- `75.40.010.100.350.300` Reject requisition — From the main menu, navigate to Procurement and sourcing > Purchase requisitions > All purchase requisitions; Reject PR and confirm status updates to Rejected.

#### Create and configure purchase requisition permission in Dynamics 365 Supply Chain Management (75.40.010.100.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Policies > Purchase requisition permissions
- Menu item: PurchReqAuthorization
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the captured Purchase requisition permissions surface to create and configure purchase requisition permission in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `75.40.010.100.710.100` Update purchase requisition permission — Prerequisite: open the cached Purchase requisition permissions page and perform one profile-supported objective: Update purchase requisition permission. Do not infer continuation beyond captured controls.
- `75.40.010.100.710.200` Add — Prerequisite: open the cached Purchase requisition permissions page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.

### Add an item to purchase requisition in Dynamics 365 Supply Chain Management (75.40.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.010.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Add an item to purchase requisition

Add a category line to a purchase requisition

You can create a purchase requisition on the My purchase requisitions page, and select the items and services that you require. You can select items from a procurement catalog that your organization has created, or you can request items that aren't found in a catalog by selecting a procurement category and entering the product details.

Requisition purposes make the process of fulfilling requisition demand more flexible. When you create a requisition, you can assign one of two purposes to it: consumption or replenishment. Depending on the requisition purpose and the setup of your organization, requisition demand can be fulfilled by a purchase order, transfer order, production order, or kanban.

### Add an item to purchase requisition in Dynamics 365 Business Central (75.40.010.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Add items directly on requisition worksheet

### Add products using punchout e-procurement in Dynamics 365 Supply Chain Management (75.40.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.010.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Add products using punchout e-procurement

Add a category line to a purchase requisition

You can create a purchase requisition on the My purchase requisitions page, and select the items and services that you require. You can select items from a procurement catalog that your organization has created, or you can request items that aren't found in a catalog by selecting a procurement category and entering the product details.

Requisition purposes make the process of fulfilling requisition demand more flexible. When you create a requisition, you can assign one of two purposes to it: consumption or replenishment. Depending on the requisition purpose and the setup of your organization, requisition demand can be fulfilled by a purchase order, transfer order, production order, or kanban.

### Import purchase requisitions from a third-party system in Dynamics 365 Supply Chain Management (75.40.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.010.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Import purchase requisitions from a third-party system

In Dynamics 365 Supply Chain Management, "import purchase requisitions" means to electronically transfer a batch of purchase requisition documents from an external source (like a spreadsheet or another system) directly into the Dynamics 365 system, allowing you to create multiple purchase requisitions at once without manually entering each detail individually

## Issue purchase orders (75.40.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Source to pay

Formalizes procurement commitments by issuing purchase orders (POs) to suppliers. POs are generated from approved purchase requisitions, purchase agreements, RFQs, or directly for project-based, intercompany, or drop shipment scenarios. Supports integration with external systems such as Field Service or Asset Management for spare parts and service-linked purchases.

Scope & Outcomes Covers creation, validation, and transmission of POs across various procurement scenarios. Outcomes include:

- Accurate PO records linked to sourcing documents
- Supplier commitment to pricing, delivery, and terms
- Visibility into procurement obligations across business units and systems
- Support for direct delivery, intercompany trade, and service-linked purchases

PO Creation Scenarios

- From Purchase Requisition: Converts approved requisitions into POs with validated budget and sourcing details
- From Purchase Agreement: Uses pre-negotiated pricing and terms for recurring purchases
- From RFQ: Selects winning bid and generates PO with agreed terms
- Project-Based Purchases: Links PO to project ID, task, or milestone for cost tracking
- Intercompany Trade: Issues PO to internal legal entity with mirrored sales order
- Drop Shipment / Direct Delivery: PO sent to supplier for delivery directly to customer or field location
- Spare Parts / Maintenance: POs triggered by Field Service or Asset Management systems for parts replenishment or service execution

Key Attributes Captured

- Supplier ID, legal entity, delivery address
- Item or category, quantity, unit price, currency
- Delivery date, payment terms, tax group
- Project ID, cost center, business unit
- PO type (standard, blanket, intercompany, drop ship)
- Linked documents (requisition, agreement, RFQ)

Operating Model

- Portal-driven: Procurement teams or requesters initiate PO creation via workspace
- Automated: System-generated POs from requisitions, agreements, or external triggers
- Integrated: APIs and connectors link PO creation to Field Service, Asset Management, or external planning systems
- Workflow-enabled: Approval routing based on spend thresholds, category, or business unit

Technology Support

- Dynamics 365 Supply Chain Management: PO creation, approval workflows, intercompany trade, drop shipment, and project linkage
- Dynamics 365 Business Central: Simplified PO issuance, invoice matching, and vendor management
- Field Service / Asset Management: Triggers PO creation for parts and services
- Workflow Automation: Approval routing, notifications, and audit trails
- Power BI: PO analytics, spend tracking, supplier performance

Roles & Responsibilities

- Requesters: Confirm PO details, receive goods/services
- Procurement Managers: Create, review, and approve POs
- Finance / AP: Validate pricing, match invoices, ensure auditability
- Category Managers: Oversee PO compliance with sourcing strategy
- Project Managers / Field Technicians: Initiate service-linked POs, confirm delivery

Deliverables

- Issued purchase orders with linked sourcing documents
- PO status dashboards (open, confirmed, received, invoiced)
- Audit logs of approvals and changes
- Spend reports by category, supplier, and project

### Add or remove stocked items to a purchase order in Dynamics 365 Business Central (75.40.030.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

### Create purchase order in Dynamics 365 Business Central (75.40.030.350)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Create purchase order in Dynamics 365 Business Central. This scenario describes how to create purchase order in Dynamics 365 Business Central using Business Central.

### Use the buyers push to create transfer orders from purchases in Dynamics 365 Supply Chain Management (75.40.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Periodic tasks > Buyers push
- Functional area: Functional areas > Operations > Procurement > Procurement

Use the buyers push to create transfer orders from purchases Buyer's push process is used to distribute products from one location to one or many stores in Microsoft Dynamics 365 Commerce. The user can define multiple configurations and have the system suggest how to distribute the products, or manually enter where the products are distributed to and how much gets distributed to each store. This procedure doesn't include setup of data that can be used in the Buyer´s push, such as replenishment rules, organizational hierarchies, and store weights

#### Use buyers push to create transfer orders (75.40.030.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Periodic tasks > Buyers push
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Periodic tasks > Buyers push; Convert purchase order demand into transfer orders using buyers push; Click Save.

Test cases:

- `75.40.030.400.100.100` Open buyers push form — From the main menu, navigate to Procurement and sourcing > Periodic tasks > Buyers push; Navigate to Buyers push and review pending demand.
- `75.40.030.400.100.200` Select purchase order demand — From the main menu, navigate to Procurement and sourcing > Periodic tasks > Buyers push; Select lines to convert into transfer orders.
- `75.40.030.400.100.300` Generate transfer orders — From the main menu, navigate to Procurement and sourcing > Periodic tasks > Buyers push; Run the process and validate transfer orders are created.

### Create intercompany purchases in Dynamics 365 Supply Chain Management (75.40.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders; Sales and marketing > Sales orders
- Functional area: Functional areas > Operations > Procurement > Procurement

Create purchase order from Intercompany trade  You can create an intercompany purchase order for an intercompany vendor. This automatically creates an intercompany sales order at the intercompany vendor. When you create an intercompany sales order, Microsoft Dynamics 365 Supply Chain Management creates a corresponding purchase order automatically. Similarly, creating an intercompany purchase order prompts the automatic creation of a corresponding intercompany sales order. This is true for two-legged orders (transactions between two related companies) and for most three-legged companies (when an intercompany transaction originates with a sales order for an external customer).

#### Create intercompany purchase order (75.40.030.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders; Sales and marketing > Sales orders
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-trade-set-up

From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Create a PO in the buying company and link to intercompany SO in the selling company.

Test cases:

- `75.40.030.500.100.100` Create intercompany PO header — From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Enter vendor linked to intercompany customer and set defaults; Click Save.
- `75.40.030.500.100.200` Add intercompany PO lines — From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Add items and confirm automatic SO creation in the other company; Click Save.
- `75.40.030.500.100.300` Validate linked SO — From the main menu, navigate to Sales and marketing > Sales orders; Switch to selling company and confirm SO details.

### Create intercompany direct delivery purchase orders in Dynamics 365 Supply Chain Management (75.40.030.550)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.030.500
- Functional area: Functional areas > Operations > Procurement > Procurement

Create intercompany direct delivery purchase orders in Dynamics 365 Supply Chain Management.

You can create an intercompany purchase order for an intercompany vendor. This automatically creates an intercompany sales order at the intercompany vendor. Creading an intercompany purchase order prompts the automatic creation of a corresponding intercompany sales order.

When you create an intercompany sales order, Microsoft Dynamics 365 Supply Chain Management creates a corresponding purchase order automatically. The sales order may be a direct delivery type order in which the customers ship to address will flow to the intercompany PO as the ship to address.

### Create purchase orders in Dynamics 365 Supply Chain Management (75.40.030.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Create purchase order from project (Project Management Accounting). Purchase orders may be created directly from within a Project in the PMA module. The purpose of a PO created in this manner is to satisfy an Item Requirement in the work breakdown structure of a Project.

#### Create purchase orders (75.40.030.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to create purchase orders as part of the Create purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.030.600.100.100` Manually create a purchase order header — Perform the action described by the test case and confirm the result. This test validates the 'Manually create a purchase order header' operation in the Create purchase orders scenario.
- `75.40.030.600.100.200` Convert a purchase requsition to a purchase order manually — Perform the action described by the test case and confirm the result. This test validates the 'Convert a purchase requsition to a purchase order manually' operation in the Create purchase orders scenario.
- `75.40.030.600.100.300` Convert a purchase requisition to a purchase order automatically with workflow — Perform the action described by the test case and confirm the result. This test validates the 'Convert a purchase requisition to a purchase order automatically with workflow' operation in the Create purchase orders scenario.
- `75.40.030.600.100.400` Accept an RFQ and convert into a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Accept an RFQ and convert into a purchase order' operation in the Create purchase orders scenario.
- `75.40.030.600.100.500` Create a purchase order from a purchase agreement — Select New, enter the required details, and select Save. This test validates the 'Create a purchase order from a purchase agreement' operation in the Create purchase orders scenario.
- `75.40.030.600.100.600` Firm a planned purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Firm a planned purchase order' operation in the Create purchase orders scenario.
- `75.40.030.600.100.700` Create a purchase manually from a sales order — Select New, enter the required details, and select Save. This test validates the 'Create a purchase manually from a sales order' operation in the Create purchase orders scenario.
- `75.40.030.600.100.750` Create a drop ship PO automatically from a sales order — Select New, enter the required details, and select Save. This test validates the 'Create a drop ship PO automatically from a sales order' operation in the Create purchase orders scenario.
- `75.40.030.600.100.800` Release a sales order drop shipment from the Direct delivery workbench to create a PO — Perform the action described by the test case and confirm the result. This test validates the 'Release a sales order drop shipment from the Direct delivery workbench to create a PO' operation in the Create purchase orders scenario.
- `75.40.030.600.100.850` Copy a purchase order from all — Perform the action described by the test case and confirm the result. This test validates the 'Copy a purchase order from all' operation in the Create purchase orders scenario.
- `75.40.030.600.100.900` Copy a purchase order from a journal — Perform the action described by the test case and confirm the result. This test validates the 'Copy a purchase order from a journal' operation in the Create purchase orders scenario.

#### Add lines to a purchase order (75.40.030.600.400)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to add lines to a purchase order as part of the Create purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.030.600.400.100` Manually add items to a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Manually add items to a purchase order' operation in the Add lines to a purchase order scenario.
- `75.40.030.600.400.200` Manually add categories to a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Manually add categories to a purchase order' operation in the Add lines to a purchase order scenario.
- `75.40.030.600.400.300` Add multiple lines to a purchase order using Add lines button — Select the parent record, select Add, enter the details, and select Save. This test validates the 'Add multiple lines to a purchase order using Add lines button' operation in the Add lines to a purchase order scenario.
- `75.40.030.600.400.400` Add multiple products or categories to a purchase order using Add products button — Select the parent record, select Add, enter the details, and select Save. This test validates the 'Add multiple products or categories to a purchase order using Add products button' operation in the Add lines to a purchase order scenario.
- `75.40.030.600.400.500` Copy purchase order lines from all — Perform the action described by the test case and confirm the result. This test validates the 'Copy purchase order lines from all' operation in the Add lines to a purchase order scenario.
- `75.40.030.600.400.600` Copy purchase order lines from journal — Perform the action described by the test case and confirm the result. This test validates the 'Copy purchase order lines from journal' operation in the Add lines to a purchase order scenario.
- `75.40.030.600.400.700` Copy purchase order lines from lines — Perform the action described by the test case and confirm the result. This test validates the 'Copy purchase order lines from lines' operation in the Add lines to a purchase order scenario.

#### Confirm purchase order (75.40.030.600.625)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to confirm purchase order as part of the Create purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.030.600.625.100` Confirm a purchase order using one click confirm — Perform the action described by the test case and confirm the result. This test validates the 'Confirm a purchase order using one click confirm' operation in the Confirm purchase order scenario.
- `75.40.030.600.625.200` Confirm a purchase order using advanced confirm screen — Perform the action described by the test case and confirm the result. This test validates the 'Confirm a purchase order using advanced confirm screen' operation in the Confirm purchase order scenario.
- `75.40.030.600.625.300` Confirm purchase orders in a batch job — Perform the action described by the test case and confirm the result. This test validates the 'Confirm purchase orders in a batch job' operation in the Confirm purchase order scenario.

### Create purchase order from project in Dynamics 365 Business Central (75.40.030.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Can be created directly from the project job planning line adter the requirements are updated.

### Create purchase order from purchase agreement in Dynamics 365 Supply Chain Management (75.40.030.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.030.600
- Functional area: Functional areas > Operations > Procurement > Procurement

Create purchase order from purchase agreement

A "purchase order from a purchase agreement" refers to creating a specific purchase order that automatically pulls details like pricing, terms, and item information from a pre-established "purchase agreement" (also called a blanket order) with a vendor. It serves as an individual order based on the broader contract outlined in the agreement.

### Purchase fleet equipment and attachments in Dynamics 365 Supply Chain Management (75.40.030.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Create fleet purchase orders using configuration templates (75.40.030.701.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

#### Transmit fleet purchase orders to suppliers (75.40.030.701.110)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

#### Create purchase orders for trade-in equipment (75.40.030.701.120)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Purchase consigned fleet equipment for resale in Dynamics 365 Supply Chain Management (75.40.030.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

### Issue purchase orders in Dynamics 365 Supply Chain Management (75.40.030.703)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Operations > Procurement > Procurement

### Create purchase order from requisition in Dynamics 365 Supply Chain Management (75.40.030.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.030.600
- Functional area: Functional areas > Operations > Procurement > Procurement

Create purchase order from requisition

In Dynamics 365 Supply Chain Management, "creating a purchase order from a requisition" means taking information from an internal document called a "purchase requisition" (which details the items needed by a department) and using that data to generate a formal "purchase order" that is sent to a vendor to buy those items. The requisition acts as the initial internal request that is then transformed into a binding purchase order with a supplier.

### Create purchase order from requisition in Dynamics 365 Business Central (75.40.030.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Can be created directly from the requisition worksheet

### Create purchase order from request for quotations in Dynamics 365 Supply Chain Management (75.40.030.850)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.030.600
- Functional area: Functional areas > Operations > Procurement > Procurement

Create purchase order from request for quotations in Dynamics 365 Supply Chain Management

Organizations issue RFQs when they want to receive competitive offers from several vendors for the items or services that they must purchase.You can create an RFQ case from planned orders, from a purchase requisition, or by manual entry. The RFQ case is the base document that you use to issue an RFQ to each vendor.

In an RFQ, you ask vendors to provide the prices and delivery times for the item quantities that you specify. You can also ask vendors to specify whether there are any incidental charges, such as shipping costs, or any discounts for large orders or early payment of the vendor invoice.

The RFQ process consists of the following tasks:

- Create and send an RFQ to one or more vendors.
- Receive and register bids (RFQ replies).
- Transfer bids that you accept to a purchase order, purchase agreement, or purchase requisition.

### Create purchase order manually in Dynamics 365 Supply Chain Management (75.40.030.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.030.600
- Functional area: Functional areas > Operations > Procurement > Procurement

Create purchase order manually

This scenario describes the process and options when you manually create a purchase order.

When you create a purchase order (PO), general information about the whole order is specified in the PO header, and you then add one or more PO lines. PO processing then occurs based on the processes and procedures of the company.

### Create purchase order manually in Dynamics 365 Business Central (75.40.030.901)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Create new purchase order and fill out line information manually

### Create direct delivery purchase orders from sales orders in Dynamics 365 Supply Chain Management (75.40.030.950)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management; Field Service
- Menu path: Field Service > Purchase order lines; Field Service > Purchase orders
- Alt. sequence: 75.40.030.925
- Functional area: Functional areas > Operations > Procurement > Procurement

Procure spare parts In Dynamics 365 Field Service, a purchase order (PO) is created to add inventory to a warehouse, or to purchase products to sell to a customer in a work order.

#### Create PO in Field Service (75.40.030.950.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Purchasing
- Products: Supply Chain Management
- Menu path: Field Service > Purchase order lines; Field Service > Purchase orders
- Alt. sequence: 75.40.010.100
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/field-service/create-purchase-order

From the main menu, navigate to Field Service > Purchase orders; Create a purchase order in Field Service for work order needs; Click Save.

Test cases:

- `75.40.030.950.100.100` Create PO header in Field Service — From the main menu, navigate to Field Service > Purchase orders; Enter vendor, work order reference, and delivery details; Click Save.
- `75.40.030.950.100.200` Add PO lines in Field Service — From the main menu, navigate to Field Service > Purchase order lines; Add products or services to the PO; Click Save.

### Procure spare parts in Dynamics 365 Business Central (75.40.030.951)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

create a purchase requisition and identify te spare parts needed based on the production needs.

### Create and sync purchases orders from Dynamics 365 Field Service to Dynamics 365 Supply Chain Management (75.40.030.975)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Alt. sequence: 75.40.030.600
- Functional area: Functional areas > Operations > Procurement > Procurement

Create and sync purchases orders from Dynamics 365 Field Service to Dynamics 365 Supply Chain Management

Dynamics 365 Field Service offers similar functionality that supports the purchasing processes that are associated with the service process. The functionality in these two apps is integrated through dual-write, and the resulting cross-functional use cases are enabled through table mappings, solution logic, views, and forms.

This integration supports purchase order creation and, in most cases, updates from both apps. However, Supply Chain Management controls pricing, addresses, and product receipt. Several powerful cross-functional use cases are enabled for organizations that use both Field Service and Supply Chain Management. These use cases enable procurements to be initiated and tracked across both systems.

## Manage open purchases (75.40.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Source to pay

Manages post-issuance lifecycle of purchase orders (POs), including updates, cancellations, delivery adjustments, and follow-ups. Supports change management workflows for quantity, pricing, delivery dates, and cross-docking. Ensures procurement agility, supplier coordination, and compliance with approval policies.

Scope & Outcomes Covers all modifications to open POs across procurement scenarios. Outcomes include:

- Accurate, up-to-date PO records
- Controlled change approvals
- Timely supplier communication
- Visibility into PO status and fulfillment

Change Management Scenarios

- Quantity Adjustments: Increase or decrease ordered quantities based on demand or supplier constraints
- Pricing Updates: Reflect negotiated changes, discounts, or corrections
- Delivery Information: Modify delivery dates, locations, or methods (e.g., cross-docking)
- Partial or Full Cancellation: Cancel entire PO or specific lines due to budget changes, supplier issues, or sourcing shifts
- Follow-ups: Track PO status, confirm delivery, escalate delays

Supported PO Types

- Standard POs
- Intercompany POs
- Drop shipment / direct delivery
- Project-based POs
- Blanket order releases

Operating Model

- Portal-driven: Procurement teams and requesters initiate changes via workspace
- Workflow-enabled: Approval routing for sensitive changes (e.g., pricing, quantity)
- System-integrated: Updates reflected across linked systems (inventory, finance, project management)
- Supplier collaboration: Notifications and confirmations for PO changes

Technology Support

- Dynamics 365 Supply Chain Management

- PO change tracking
- Delivery schedule updates
- Cross-docking configuration
- Workflow approvals
- Dynamics 365 Business Central

- PO editing
- Cancellation handling
- Invoice matching
- Field Service / Asset Management

- PO updates for service-linked parts and maintenance
- Workflow Automation

- Escalation routing, notifications, audit trails

Roles & Responsibilities

- Procurement Managers: Initiate and approve PO changes, coordinate with suppliers
- Requesters: Request updates, confirm delivery
- Finance / AP: Validate pricing changes, ensure auditability
- Warehouse / Receiving: Confirm delivery, initiate returns or adjustments
- Project Managers / Field Technicians: Trigger updates for project or service-linked POs

Deliverables

- Updated PO records with change history
- Cancellation logs and audit trails
- Delivery schedule reports
- Supplier communication records
- PO performance dashboard

### Manage open purchase orders in Dynamics 365 Supply Chain Management (75.40.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Update open purchase orders (75.40.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Manage changes to open POs (delivery, quantity, price); Click Save.

Test cases:

- `75.40.050.100.100.100` Remove an attachment to the lines of a purchase order — Select the record, select Remove, and confirm the removal. This test validates the 'Remove an attachment to the lines of a purchase order' operation in the Update open purchase orders scenario.
- `75.40.050.100.100.200` View attachments on the header of a purchase order — Select the record and review the displayed details. This test validates the 'View attachments on the header of a purchase order' operation in the Update open purchase orders scenario.
- `75.40.050.100.100.300` View attachments on the lines of a purchase order — Select the record and review the displayed details. This test validates the 'View attachments on the lines of a purchase order' operation in the Update open purchase orders scenario.

#### Cancel purchase order or remaining quantity (75.40.050.100.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Cancel entire PO or remaining quantity; Click Save.

Test cases:

- `75.40.050.100.150.100` View tax amounts on the line of a purchase order — Select the record and review the displayed details. This test validates the 'View tax amounts on the line of a purchase order' operation in the Cancel purchase order or remaining quantity scenario.
- `75.40.050.100.150.200` Distribute tax amounts on the line of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Distribute tax amounts on the line of a purchase order' operation in the Cancel purchase order or remaining quantity scenario.

#### Create change order (75.40.050.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Initiate a change order for an open PO; Click Save.

Test cases:

- `75.40.050.100.200.100` Edit the product safety data sheet log for a purchase order line — Select the record, update the required details, and select Save. This test validates the 'Edit the product safety data sheet log for a purchase order line' operation in the Create change order scenario.

#### Change dimension display on purchase order lines (75.40.050.100.400)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to change dimension display on purchase order lines as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.400.100` Add dimensions to display on purchase orders — Select the parent record, select Add, enter the details, and select Save. This test validates the 'Add dimensions to display on purchase orders' operation in the Change dimension display on purchase order lines scenario.
- `75.40.050.100.400.200` Remove dimensions to display on purchase orders — Select the record, select Remove, and confirm the removal. This test validates the 'Remove dimensions to display on purchase orders' operation in the Change dimension display on purchase order lines scenario.

#### Maintain charges on a purchase order (75.40.050.100.450)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to maintain charges on a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.450.100` Add charges to the header of a purchase order — Select the parent record, select Add, enter the details, and select Save. This test validates the 'Add charges to the header of a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.150` Add charges to the lines of a purchase order — Select the parent record, select Add, enter the details, and select Save. This test validates the 'Add charges to the lines of a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.200` Allocate charges from the header to the lines of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Allocate charges from the header to the lines of a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.250` Create voyage costs on a purchase order header — Select New, enter the required details, and select Save. This test validates the 'Create voyage costs on a purchase order header' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.300` Calculate tiered charges on a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Calculate tiered charges on a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.350` Update charges on the header of a purchase order — Select the record, update the required details, and select Save. This test validates the 'Update charges on the header of a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.400` Update charges on the lines of a purchase order — Select the record, update the required details, and select Save. This test validates the 'Update charges on the lines of a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.450` Delete charges on the header of a purchase order — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete charges on the header of a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.500` Delete charges on the lines of a purchase order — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete charges on the lines of a purchase order' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.550` Delete voyage costs on the purchase order header — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete voyage costs on the purchase order header' operation in the Maintain charges on a purchase order scenario.
- `75.40.050.100.450.600` Delete voyage costs on the lines of a purchase order — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete voyage costs on the lines of a purchase order' operation in the Maintain charges on a purchase order scenario.

#### Attach documents to a purchase order (75.40.050.100.500)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to attach documents to a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.500.100` Add an attachment to the header of a purchase order — Select the parent record, select Add, enter the details, and select Save. This test validates the 'Add an attachment to the header of a purchase order' operation in the Attach documents to a purchase order scenario.
- `75.40.050.100.500.200` Add an attachment to the lines of a purchase order — Select the parent record, select Add, enter the details, and select Save. This test validates the 'Add an attachment to the lines of a purchase order' operation in the Attach documents to a purchase order scenario.
- `75.40.050.100.500.300` Remove an attachment to the header of a purchase order — Select the record, select Remove, and confirm the removal. This test validates the 'Remove an attachment to the header of a purchase order' operation in the Attach documents to a purchase order scenario.

#### Distribute amounts to financial dimensions on purchase orders (75.40.050.100.550)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to distribute amounts to financial dimensions on purchase orders as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.550.100` Distribute amounts on the header of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Distribute amounts on the header of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.150` Split a distributed amount on the header of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Split a distributed amount on the header of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.200` Delete a distribution on the header of a purchase order — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete a distribution on the header of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.250` Correct a distribution on the header of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Correct a distribution on the header of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.300` Reset distributions on the header of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Reset distributions on the header of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.350` Distribute amounts equally on the header of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Distribute amounts equally on the header of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.400` View distributions on the header of a purchase order — Select the record and review the displayed details. This test validates the 'View distributions on the header of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.450` Distribute amounts on the lines of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Distribute amounts on the lines of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.500` Split a distributed amount on the lines of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Split a distributed amount on the lines of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.550` Delete a distribution on the lines of a purchase order — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete a distribution on the lines of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.600` Correct a distribution on the lines of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Correct a distribution on the lines of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.650` Reset distributions on the lines of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Reset distributions on the lines of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.700` Distribute amounts equally on the lines of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Distribute amounts equally on the lines of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.
- `75.40.050.100.550.750` View distributions on the lines of a purchase order — Select the record and review the displayed details. This test validates the 'View distributions on the lines of a purchase order' operation in the Distribute amounts to financial dimensions on purchase orders scenario.

#### Perform budget checks on a purchase order (75.40.050.100.600)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to perform budget checks on a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.600.100` Perform a budget check on the header of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Perform a budget check on the header of a purchase order' operation in the Perform budget checks on a purchase order scenario.
- `75.40.050.100.600.200` Perform a budget check on the line of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Perform a budget check on the line of a purchase order' operation in the Perform budget checks on a purchase order scenario.
- `75.40.050.100.600.300` View budget check errors or warnings on the header of a purchase order — Select the record and review the displayed details. This test validates the 'View budget check errors or warnings on the header of a purchase order' operation in the Perform budget checks on a purchase order scenario.
- `75.40.050.100.600.400` View budget check errors or warnings on the lines of a purchase order — Select the record and review the displayed details. This test validates the 'View budget check errors or warnings on the lines of a purchase order' operation in the Perform budget checks on a purchase order scenario.
- `75.40.050.100.600.500` Create a budget request from a purchase order header — Select New, enter the required details, and select Save. This test validates the 'Create a budget request from a purchase order header' operation in the Perform budget checks on a purchase order scenario.
- `75.40.050.100.600.600` Create a budget request from a purchase order line — Select New, enter the required details, and select Save. This test validates the 'Create a budget request from a purchase order line' operation in the Perform budget checks on a purchase order scenario.
- `75.40.050.100.600.700` View project budget status on the header of a purchase order — Select the record and review the displayed details. This test validates the 'View project budget status on the header of a purchase order' operation in the Perform budget checks on a purchase order scenario.
- `75.40.050.100.600.800` View project budget status on the lines of a purchase order — Select the record and review the displayed details. This test validates the 'View project budget status on the lines of a purchase order' operation in the Perform budget checks on a purchase order scenario.

#### Manage tax on a purchase order (75.40.050.100.625)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to manage tax on a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.625.100` Update tax information on the header of a purchase order — Select the record, update the required details, and select Save. This test validates the 'Update tax information on the header of a purchase order' operation in the Manage tax on a purchase order scenario.
- `75.40.050.100.625.200` Update tax information on the lines of a purchase order — Select the record, update the required details, and select Save. This test validates the 'Update tax information on the lines of a purchase order' operation in the Manage tax on a purchase order scenario.

#### Manage reservatons on a purchase order (75.40.050.100.650)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to manage reservatons on a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.650.100` View reservations on a purchase order line — Select the record and review the displayed details. This test validates the 'View reservations on a purchase order line' operation in the Manage reservatons on a purchase order scenario.
- `75.40.050.100.650.200` Reserve a lot on a purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Reserve a lot on a purchase order line' operation in the Manage reservatons on a purchase order scenario.
- `75.40.050.100.650.300` Reserve a specific line on a purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Reserve a specific line on a purchase order line' operation in the Manage reservatons on a purchase order scenario.
- `75.40.050.100.650.400` Remove a reservation from a purchase order line — Select the record, select Remove, and confirm the removal. This test validates the 'Remove a reservation from a purchase order line' operation in the Manage reservatons on a purchase order scenario.
- `75.40.050.100.650.500` View intercompany reservations on a purchase order line — Select the record and review the displayed details. This test validates the 'View intercompany reservations on a purchase order line' operation in the Manage reservatons on a purchase order scenario.
- `75.40.050.100.650.600` View inventory marking on a purchase order line — Select the record and review the displayed details. This test validates the 'View inventory marking on a purchase order line' operation in the Manage reservatons on a purchase order scenario.
- `75.40.050.100.650.700` Cancel PO — From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Cancel full PO and confirm status changes; Click Save.
- `75.40.050.100.650.800` Mark a transaction against a purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Mark a transaction against a purchase order line' operation in the Manage reservatons on a purchase order scenario.
- `75.40.050.100.650.900` Remove marking from a purchase order line — Select the record, select Remove, and confirm the removal. This test validates the 'Remove marking from a purchase order line' operation in the Manage reservatons on a purchase order scenario.

#### Reset shelf life dates (75.40.050.100.700)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to reset shelf life dates as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.700.100` Reset shelf life dates on a purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Reset shelf life dates on a purchase order line' operation in the Reset shelf life dates scenario.

#### View on hand inventory for a purchase order (75.40.050.100.725)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to view on hand inventory for a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.725.100` View on hand inventory for a purchase order line — Select the record and review the displayed details. This test validates the 'View on hand inventory for a purchase order line' operation in the View on hand inventory for a purchase order scenario.
- `75.40.050.100.725.200` View intercompany on hand inventory for a purchase order line — Select the record and review the displayed details. This test validates the 'View intercompany on hand inventory for a purchase order line' operation in the View on hand inventory for a purchase order scenario.
- `75.40.050.100.725.300` View consolidated on hand for a purchase order line — Select the record and review the displayed details. This test validates the 'View consolidated on hand for a purchase order line' operation in the View on hand inventory for a purchase order scenario.

#### View inventory transaction details for a purchase order (75.40.050.100.750)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to view inventory transaction details for a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.750.100` View lot for a purchase order line — Select the record and review the displayed details. This test validates the 'View lot for a purchase order line' operation in the View inventory transaction details for a purchase order scenario.
- `75.40.050.100.750.300` View inventory transactions for a purchase order line — Select the record and review the displayed details. This test validates the 'View inventory transactions for a purchase order line' operation in the View inventory transaction details for a purchase order scenario.
- `75.40.050.100.750.400` View events and measurements for a purchase order line — Select the record and review the displayed details. This test validates the 'View events and measurements for a purchase order line' operation in the View inventory transaction details for a purchase order scenario.
- `75.40.050.100.750.500` View intercompany transactions for a purchase order line — Select the record and review the displayed details. This test validates the 'View intercompany transactions for a purchase order line' operation in the View inventory transaction details for a purchase order scenario.
- `75.40.050.100.750.600` View consignment transactions for a purchase order line — Select the record and review the displayed details. This test validates the 'View consignment transactions for a purchase order line' operation in the View inventory transaction details for a purchase order scenario.

#### Manage safety data sheets for a purchase order line (75.40.050.100.775)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to manage safety data sheets for a purchase order line as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.775.100` Create a new safety data sheet for a purchase order line — Select New, enter the required details, and select Save. This test validates the 'Create a new safety data sheet for a purchase order line' operation in the Manage safety data sheets for a purchase order line scenario.
- `75.40.050.100.775.200` Edit a safety data sheet for a purchase order line — Select the record, update the required details, and select Save. This test validates the 'Edit a safety data sheet for a purchase order line' operation in the Manage safety data sheets for a purchase order line scenario.
- `75.40.050.100.775.300` Delete a safety data sheet for a purchase order line — Select the record, select Delete, and confirm the deletion. This test validates the 'Delete a safety data sheet for a purchase order line' operation in the Manage safety data sheets for a purchase order line scenario.
- `75.40.050.100.775.400` View a safety data sheet for a purchase order line — Select the record and review the displayed details. This test validates the 'View a safety data sheet for a purchase order line' operation in the Manage safety data sheets for a purchase order line scenario.
- `75.40.050.100.775.500` View product safety data sheet log for a purchase order line — Select the record and review the displayed details. This test validates the 'View product safety data sheet log for a purchase order line' operation in the Manage safety data sheets for a purchase order line scenario.

#### Configure a line for a purchase order (75.40.050.100.800)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to configure a line for a purchase order as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.800.100` Manually configure a purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Manually configure a purchase order line' operation in the Configure a line for a purchase order scenario.
- `75.40.050.100.800.200` Load a template to configure a purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Load a template to configure a purchase order line' operation in the Configure a line for a purchase order scenario.
- `75.40.050.100.800.300` Calculate prices for a configured purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Calculate prices for a configured purchase order line' operation in the Configure a line for a purchase order scenario.
- `75.40.050.100.800.400` Calculate delivery dates for a configured purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Calculate delivery dates for a configured purchase order line' operation in the Configure a line for a purchase order scenario.
- `75.40.050.100.800.500` Modify the configuration for a configured purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Modify the configuration for a configured purchase order line' operation in the Configure a line for a purchase order scenario.

#### Manage requirements for a purchase order line (75.40.050.100.825)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement

This system process covers how to manage requirements for a purchase order line as part of the Manage open purchase orders in Dynamics 365 Supply Chain Management scenario in Supply Chain Management. It groups the related fields and actions a user completes for this task.

Test cases:

- `75.40.050.100.825.100` View net requirements for a purchase order line — Select the record and review the displayed details. This test validates the 'View net requirements for a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.200` View requirement explosion for a purchase order line — Select the record and review the displayed details. This test validates the 'View requirement explosion for a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.300` Submit change order — From the main menu, navigate to Procurement and sourcing > Purchase orders > All purchase orders; Submit PO changes for approval; Click Save.
- `75.40.050.100.825.400` View upstream multi-level pegging for a purchase order line — Select the record and review the displayed details. This test validates the 'View upstream multi-level pegging for a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.500` View downstream multi-level pegging for a purchase order line — Select the record and review the displayed details. This test validates the 'View downstream multi-level pegging for a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.600` Create a delivery schedule on a purchase order line — Select New, enter the required details, and select Save. This test validates the 'Create a delivery schedule on a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.700` Update a delivery schedule on a purchase order line — Select the record, update the required details, and select Save. This test validates the 'Update a delivery schedule on a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.800` Remove a delivery schedule on a purchase order line — Select the record, select Remove, and confirm the removal. This test validates the 'Remove a delivery schedule on a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.850` Explode BOM lines on a purchase order line — Perform the action described by the test case and confirm the result. This test validates the 'Explode BOM lines on a purchase order line' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.900` Calculate supplementary items on the header of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Calculate supplementary items on the header of a purchase order' operation in the Manage requirements for a purchase order line scenario.
- `75.40.050.100.825.950` Calculate supplementary items on the line of a purchase order — Perform the action described by the test case and confirm the result. This test validates the 'Calculate supplementary items on the line of a purchase order' operation in the Manage requirements for a purchase order line scenario.

### Cancel a purchase order  in Dynamics 365 Business Central (75.40.050.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6808v0

Only open or partially processed orders can be cancelled typically.

### Cancel the remaining quantity on a purchase order in Dynamics 365 Supply Chain Management (75.40.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Cancel the remaining quantity on a purchase order

A PO can be canceled by using the Cancel action on the header. If the quantity has been partially registered, received, or invoiced, you can cancel only the remaining quantity that hasn't been registered, received, or invoiced. The order quantity is then reduced accordingly.

### Cancel the remaining quantity on a purchase order  in Dynamics 365 Business Central (75.40.050.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6811v0

from purchase order, located the line for remaining items, adjust the quantity to zero, update status to canceled if applicable and post the changes.

### Update delivery information on purchase orders in Dynamics 365 Supply Chain Management (75.40.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Update delivery information on purchase orders

To edit the delivery date on a purchase order in Dynamics 365 Supply Chain Management, navigate to the purchase order, open the relevant line item, go to the "Delivery" tab on the Line details FastTab, and then modify the "Requested receipt date" field to change the desired delivery date; you can adjust this date for each individual line item on the purchase order.

Most edits will require the purchase order to be in a "Draft" status to allow changes, and the PO may then need to go through an approval process depending on your system configuration.

### Update delivery information on purchase orders  in Dynamics 365 Business Central (75.40.050.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6814v0

Update directly in a purchase order , such as address and email information

### Update or change cross docking in Dynamics 365 Supply Chain Management (75.40.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Update or change cross docking

Cross-docking is a warehouse process where the inventory quantity that is required for an order is directed straight from receipt or creation to the correct outbound dock or staging area. All remaining inventory from the inbound source is directed to the correct storage location through the regular put-away process.

### Update or change cross docking in Dynamics 365 Business Central (75.40.050.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Update or change cross docking Cross-docking is a warehouse process where the inventory quantity that is required for an order is directed straight from receipt or creation to the correct outbound dock or staging area. All remaining inventory from the inbound source is directed to the correct storage location through the regular put-away process.

### Update quantity or pricing information on purchases in Dynamics 365 Supply Chain Management (75.40.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Update quantity or pricing information

To edit the quantities or pricing on a purchase order in Dynamics 365 Supply Chain Management, navigate to the purchase order, open the relevant line item, and then modify the desired field(s) for each individual line item on the purchase order.

Most edits will require the purchase order to be in a "Draft" status to allow changes, and the PO may then need to go through an approval process depending on your system configuration.

### Update quantity or pricing information on purchases  in Dynamics 365 Business Central (75.40.050.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6819v0

Update directly in a purchase order. Update quantity or pricing information on purchases in Dynamics 365 Business Central. This scenario describes how to update quantity or pricing information on purchases in Dynamics 365 Business Central using Business Central.

### Create change orders for open purchases in Dynamics 365 Supply Chain Management (75.40.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Create change request for open purchases in Dynamics 365 Supply Chain Management

In some situations, you might have to change a PO after it has reached an approval status of Approved or Confirmed. If the PO was created by using a change management process, you can make changes by recalling the order or, if the order has already been approved, by using the Request change action. In this case, the approval status is changed back to Draft, and you can then modify the order. After you've finished making changes, you might have to submit the PO for reapproval. You can configure the types of changes that require reapproval by using a Re-approval rule for purchase orders policy rule on the Purchasing policies page.

### Follow up on open purchases in Dynamics 365 Supply Chain Management (75.40.050.650)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Follow up on open purchases in Dynamics 365 Supply Chain Management. This scenario describes how to follow up on open purchases in Dynamics 365 Supply Chain Management using Supply Chain Management.

### Cancel a confirmed purchase order in Dynamics 365 Supply Chain Management (75.40.050.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement

DUPLICATION #7858 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/7858/]

### Cancel a confirmed purchase order in Dynamics 365 Business Central (75.40.050.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6824v0

DUPLICATION #7858 [https://dev.azure.com/BDODigitalDynamicsDemo/Project%20Template/_work%20items/edit/7858/]

### Follow up on purchase order confirmations and changes using Procurement Agent in Dynamics 365 Supply Chain Management (75.40.050.800)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-supplier-com-follow-up

Buyers use the Procurement Agent in Dynamics 365 Supply Chain Management to find purchase orders that vendors have not confirmed or that are late, and to generate draft follow-up emails to each vendor. The agent also reads vendor replies and suggests quantity, price, date, and cancellation changes for the buyer to review and apply.

### Analyze the impact of supplier order changes using Procurement Agent in Dynamics 365 Supply Chain Management (75.40.050.900)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-impact-analysis-overview

Buyers and planners use the impact analysis capability of the Procurement Agent in Dynamics 365 Supply Chain Management to see how supplier purchase order changes affect inventory levels, production schedules, and customer deliveries. They can also simulate a supplier change before accepting it, so that downstream risks are visible early.

## Issue blanket purchase orders (75.40.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Source to pay

Establishes long-term purchasing arrangements with suppliers for recurring goods or services. Blanket orders define pricing, quantities, and delivery schedules over a specified period, streamlining procurement and reducing administrative overhead. In F&O, these are managed as purchase agreements and can be linked to requisitions, purchase orders, and trade agreements.

Scope & Outcomes Supports strategic sourcing by locking in terms with preferred suppliers. Enables automated PO creation against agreed terms, improves spend forecasting, and enforces compliance with negotiated pricing and delivery conditions. Outcomes include:

- Validated purchase agreements with supplier commitments
- Automated PO generation based on releases
- Spend tracking against agreement thresholds
- Reduced manual entry and improved procurement efficiency

Types of Purchase Agreements

- Value Commitment: Specifies a total monetary value to be purchased over time.
- Quantity Commitment: Defines specific quantities of items to be procured.
- Product Category Commitment: Applies to a category of items rather than specific SKUs.
- Blanket Orders with Release Schedules: Used for recurring deliveries with predefined intervals or triggers.

Operating Model Procurement teams create purchase agreements in F&O, linking them to vendor records and trade agreements. Agreements can be referenced in requisitions and POs, enabling automated enforcement of pricing and terms. Release orders are generated manually or automatically based on demand, forecasts, or consumption.

Technology Support

- Dynamics 365 Finance and Operations: Manages purchase agreements, release orders, and trade agreement enforcement.
- Supplier Collaboration Portal: Enables suppliers to view agreement terms, confirm releases, and submit updates.
- Workflow Automation: Routes agreements for approval, monitors thresholds, and triggers alerts.
- Power BI: Provides dashboards for agreement utilization, supplier performance, and spend tracking.

Roles & Responsibilities

- Procurement Managers: Define agreement terms, negotiate with suppliers, and monitor usage.
- Finance/AP: Validate pricing, ensure auditability, and manage payment terms.
- Category Managers: Oversee category-level agreements and supplier compliance.
- Requesters: Reference agreements in requisitions and confirm deliveries.

Deliverables

- Executed purchase agreements with supplier terms
- Release order records linked to agreements
- Spend utilization reports and compliance dashboards
- Audit logs of agreement changes and approvals

### Create volume or quantity purchase agreements (blanket orders) in Dynamics 365 Supply Chain Management (75.40.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements
- Functional area: Functional areas > Operations > Procurement > Procurement

Establishes long-term purchasing arrangements with suppliers for recurring goods or services. Blanket orders define pricing, quantities, and delivery schedules over a specified period, streamlining procurement and reducing administrative overhead. In finance and operations apps, these are managed as purchase agreements and can be linked to requisitions, purchase orders, and trade agreements. Scope & Outcomes Supports strategic sourcing by locking in terms with preferred suppliers. Enables automated PO creation against agreed terms, improves spend forecasting, and enforces compliance with negotiated pricing and delivery conditions. Outcomes include: * Validated purchase agreements with supplier commitments * Automated PO generation based on releases * Spend tracking against agreement thresholds * Reduced manual entry and improved procurement efficiency Types of Purchase Agreements * Value Commitment: Specifies a total monetary value to be purchased over time. * Quantity Commitment: Defines specific quantities of items to be procured. * Product Category Commitment: Applies to a category of items rather than specific SKUs. * Blanket Orders with Release Schedules: Used for recurring deliveries with predefined intervals or triggers. Operating Model Procurement teams create purchase agreements in finance and operations apps, linking them to vendor records and trade agreements. Agreements can be referenced in requisitions and POs, enabling automated enforcement of pricing and terms. Release orders are generated manually or automatically based on demand, forecasts, or consumption. Technology Support * Dynamics 365 Finance and Operations: Manages purchase agreements, release orders, and trade agreement enforcement. * Supplier Collaboration Portal: Enables suppliers to view agreement terms, confirm releases, and submit updates. * Workflow Automation: Routes agreements for approval, monitors thresholds, and triggers alerts. * Power BI: Provides dashboards for agreement utilization, supplier performance, and spend tracking. Roles & Responsibilities * Procurement Managers: Define agreement terms, negotiate with suppliers, and monitor usage. * Finance/AP: Validate pricing, ensure auditability, and manage payment terms. * Category Managers: Oversee category-level agreements and supplier compliance. * Requesters: Reference agreements in requisitions and confirm deliveries. Deliverables * Executed purchase agreements with supplier terms * Release order records linked to agreements * Spend utilization reports and compliance dashboards * Audit logs of agreement changes and approvals

#### Create blanket purchase agreement (75.40.060.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-agreements

From the main menu, navigate to Procurement and sourcing > Purchase agreements; Create a purchase agreement for volume or quantity commitments; Click Save.

Test cases:

- `75.40.060.100.100.100` Create purchase agreement header — From the main menu, navigate to Procurement and sourcing > Purchase agreements; Enter vendor, agreement type, and validity dates; Click Save.
- `75.40.060.100.100.200` Add agreement lines — From the main menu, navigate to Procurement and sourcing > Purchase agreements; Add items or categories with quantity or value commitments; Click Save.
- `75.40.060.100.100.300` Activate purchase agreement — From the main menu, navigate to Procurement and sourcing > Purchase agreements; Activate agreement for use in POs; Click Save.

### Create volume or quantity purchase agreements (blanket orders) in Dynamics 365 Business Central (75.40.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6837v0

process in BC to create blanket orders to use creating in volume

## Return goods to suppliers (75.40.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Source to pay

Manages the return of goods to suppliers due to quality issues, overages, incorrect deliveries, or other exceptions. Supports full and partial returns using debit/credit notes, negative lines, and purchase return orders. Also accommodates specialized scenarios where the original purchase order is linked to fixed assets, projects, or service operations. Ensures accurate financial reconciliation, inventory adjustments, and supplier coordination.

Scope & Outcomes Covers initiation, approval, and execution of returns across procurement scenarios. Outcomes include:

- Validated return transactions and financial adjustments
- Updated inventory and asset records
- Supplier notifications and credit processing
- Audit trail of return reasons and actions

Return Scenarios

- Standard Returns: Full or partial returns of inventory items due to defects, overages, or incorrect shipments
- Negative PO Lines: Used to reverse quantities or pricing on existing purchase orders
- Debit/Credit Notes: Financial documents issued to reconcile supplier accounts for returned goods
- Purchase Return Orders: Formal return documents linked to original PO for traceability
- Fixed Asset Returns: Items procured as assets returned due to damage or misfit; triggers asset reversal workflows
- Project-Based Returns: Goods linked to project procurement returned due to scope changes or quality issues
- Service-Linked Returns: Spare parts or consumables returned from Field Service or Asset Maintenance modules

Operating Model

- Portal-driven initiation by requesters or receiving teams
- Workflow-enabled approvals based on return reason, value, and supplier policies
- System-integrated updates to inventory, finance, and asset/project modules
- Supplier collaboration for confirmation, credit issuance, and replacement coordination

Technology Support

- Dynamics 365 Supply Chain Management:

- Purchase return order creation
- Inventory adjustments and financial reconciliation
- Integration with fixed asset and project modules
- Dynamics 365 Business Central:

- Credit memo generation
- Vendor account updates
- Return handling for service-linked purchases
- Field Service / Asset Management:

- Triggers for part returns and service-related reversals
- Workflow Automation:

- Approval routing, notifications, audit trails

Roles & Responsibilities

- Requesters / Receiving Teams: Identify return needs, initiate return requests
- Procurement Managers: Approve returns, coordinate with suppliers
- Finance / AP: Issue debit/credit notes, reconcile vendor accounts
- Warehouse / Inventory: Process physical returns, update stock levels
- Asset / Project Managers: Validate returns linked to assets or projects
- Service Technicians: Trigger returns for failed parts or service items

Deliverables

- Approved purchase return orders
- Debit/credit notes and financial adjustments
- Updated inventory and asset records
- Supplier communication logs
- Return reason reports and audit trails

### Manage purchase order returns in Dynamics 365 Supply Chain Management (75.40.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > Returns
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Create purchase order return (75.40.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > Returns
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order

From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Create a return order for purchased goods; Click Save.

Test cases:

- `75.40.070.100.100.100` Create return PO — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Create a PO with negative quantity lines; Click Save.
- `75.40.070.100.100.200` Add return reason code — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Add reason code for return lines; Click Save.
- `75.40.070.100.100.300` Post product receipt for return — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Post receipt to register returned goods; Click Save.

### Return products by creating negative quantity lines on a purchase orders in Dynamics 365 Supply Chain Management (75.40.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.070.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Return products by creating negative quantity lines on a purchase orders.

This scenario involves the creation of a standard purchase order and using a negative quantity for one or more line items in the purchase order.

### Return products by creating negative quantity lines on a purchase orders in Dynamics 365 Business Central (75.40.070.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6851v0

method of return, which allows users to add negative quantities directly to the original purchase order or a new one.

### Create a purchase order return in Dynamics 365 Supply Chain Management (75.40.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.070.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Create a Purchase order return

A purchase return order is created by using the Credit note action to copy lines from a vendor invoice document to a new purchase order ("referenced return"). Alternatively, a Return Purchase Order can also be created manually without references (ties) back to a previous invoice ("non referenced return).

A Return Purchase Order is a unique purchase order "type" and follows a different set of requirements than a standard purchase order. A return purchase order must be confirmed (same as a standard purchase order) before transactions can be performed (such as the shipment of the goods back to the vendor).

### Create a Purchase order return in Dynamics 365 Business Central (75.40.070.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6853v0

Create a return order for good previously received through a purchase order.

### Return a fixed asset purchase in Dynamics 365 Supply Chain Management (75.40.070.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.070.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Return a fixed asset

This process would typically use the "Asset Loan" functionality, where you would navigate to the active asset loans list, select the asset you want to return, and then choose the "Return Asset Loan" option to register its return date and update its status accordingly.

### Return a fixed asset in Dynamics 365 Business Central (75.40.070.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6855v0

Reversing the acquisition or disposal of a fixed asset

### Manage purchase order returns in Dynamics 365 Field Service (75.40.070.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Menu path: Field Service > Purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement

Process return to vendor in Dynamics 365 Field Service A "return purchase order from field service" refers to the process of creating a purchase return order within the system, initiated by a field service technician through a Return Merchandise Authorization (RMA), It is a process to document and process the return of goods to a supplier from a field service operation.  The process typically starts with creating an RMA in Dynamics 365 Field Service. Once the RMA is created in Field Service, the data is often integrated with Supply Chain Management, allowing the user to generate a purchase return order in the procurement module with the necessary details pulled from the RMA.

#### Process return to vendor in Field Service (75.40.070.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Purchasing
- Products: Field Service
- Menu path: Field Service > Purchase orders
- Alt. sequence: 75.40.030.600
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/en-us/dynamics365/field-service/create-purchase-order

From the main menu, navigate to Field Service > Purchase orders; Create and process a return order in Field Service; Click Save.

Test cases:

- `75.40.070.500.100.100` Create return PO in Field Service — From the main menu, navigate to Field Service > Purchase orders; Create a PO with return type for vendor; Click Save.
- `75.40.070.500.100.200` Complete return workflow — From the main menu, navigate to Field Service > Purchase orders; Confirm return and update inventory status; Click Save.

### Process a return to vendor in Dynamics 365 Business Central (75.40.070.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6857v0

Process a return to vendor in Dynamics 365 Business Central. This scenario describes how to process a return to vendor in Dynamics 365 Business Central using Business Central.

### Request outbound delivery for supplier returns in NAXT365 (75.40.070.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

## Consolidate requisitions (75.40.080.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Source to pay

Combines multiple purchase requisitions into a single consolidated requisition or purchase order to streamline procurement, reduce administrative overhead, and optimize supplier engagement. This process is especially useful when multiple departments or cost centers request similar items or services within a close timeframe.

Scope & Outcomes Supports consolidation of requisitions based on item, category, supplier, delivery date, or business unit. Outcomes include:

- Fewer purchase orders issued
- Improved negotiation leverage with suppliers
- Reduced processing time and manual effort
- Better alignment with blanket orders and purchase agreements

Consolidation Scenarios

- Multiple requisitions for the same item from different requesters or departments
- Category-based requisitions for indirect spend (e.g., office supplies, IT equipment)
- Requisitions linked to planned purchases or forecasted demand
- Consolidation across projects or cost centers for shared services or assets

Operating Model Procurement teams use the Demand Consolidation workspace in F&O to identify and merge requisitions based on predefined rules. System suggests consolidation opportunities based on item match, supplier, delivery window, and budget availability. Approved consolidated requisitions are converted into purchase orders or linked to existing purchase agreements.

Technology Support

- Dynamics 365 Finance and Operations

- Demand Consolidation workspace
- Purchase requisition management
- Budget control and approval workflows
- Integration with purchase agreements and trade agreements
- Workflow automation for approvals and notifications
- Power BI dashboards for tracking consolidation efficiency and spend impact

Roles & Responsibilities

- Requesters: Submit requisitions with accurate item/category details
- Procurement Managers: Review consolidation suggestions, approve merged requisitions, issue POs
- Finance/AP: Validate budget availability and audit compliance
- Category Managers: Oversee consolidation rules and supplier alignment

Deliverables

- Consolidated requisition records
- Linked purchase orders
- Spend optimization reports
- Audit logs of consolidation actions and approvals

### Use demand consolidation in Dynamics 365 Supply Chain Management (75.40.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Master planning > Action messages; Master planning > Planned orders; Procurement and sourcing > Periodic tasks > Demand consolidation; Procurement and sourcing > Purchase order follow-up
- Functional area: Functional areas > Operations > Procurement > Procurement

Combines multiple purchase requisitions into a single consolidated requisition or purchase order to streamline procurement, reduce administrative overhead, and optimize supplier engagement. This process is especially useful when multiple departments or cost centers request similar items or services within a close timeframe. Scope & Outcomes Supports consolidation of requisitions based on item, category, supplier, delivery date, or business unit. Outcomes include: * Fewer purchase orders issued * Improved negotiation leverage with suppliers * Reduced processing time and manual effort * Better alignment with blanket orders and purchase agreements Consolidation Scenarios * Multiple requisitions for the same item from different requesters or departments * Category-based requisitions for indirect spend (e.g., office supplies, IT equipment) * Requisitions linked to planned purchases or forecasted demand * Consolidation across projects or cost centers for shared services or assets Operating Model Procurement teams use the Demand Consolidation workspace in finance and operations apps to identify and merge requisitions based on predefined rules. System suggests consolidation opportunities based on item match, supplier, delivery window, and budget availability. Approved consolidated requisitions are converted into purchase orders or linked to existing purchase agreements. Technology Support * Dynamics 365 Finance and Operations * Demand Consolidation workspace * Purchase requisition management * Budget control and approval workflows * Integration with purchase agreements and trade agreements * Workflow automation for approvals and notifications * Power BI dashboards for tracking consolidation efficiency and spend impact Roles & Responsibilities * Requesters: Submit requisitions with accurate item/category details * Procurement Managers: Review consolidation suggestions, approve merged requisitions, issue POs * Finance/AP: Validate budget availability and audit compliance * Category Managers: Oversee consolidation rules and supplier alignment Deliverables * Consolidated requisition records * Linked purchase orders * Spend optimization reports * Audit logs of consolidation actions and approvals

#### Consolidate purchase requisitions (75.40.080.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Periodic tasks > Demand consolidation
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Periodic tasks > Demand consolidation; Combine multiple requisitions into a single PO using demand consolidation; Click Save.

Test cases:

- `75.40.080.100.100.100` Open demand consolidation workspace — From the main menu, navigate to Procurement and sourcing > Periodic tasks > Demand consolidation; Access the demand consolidation page.
- `75.40.080.100.100.200` Select requisition lines for consolidation — From the main menu, navigate to Procurement and sourcing > Periodic tasks > Demand consolidation; Choose lines to consolidate into a PO; Click Save.
- `75.40.080.100.100.300` Generate consolidated PO — From the main menu, navigate to Procurement and sourcing > Periodic tasks > Demand consolidation; Create a PO from selected requisition lines; Click Save.

#### Review planned purchase orders (75.40.080.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders

From the main menu, navigate to Master planning > Planned orders; Review planned POs generated by master planning.

Test cases:

- `75.40.080.100.200.100` Open planned purchase orders — From the main menu, navigate to Master planning > Planned orders; Access planned POs and review details.

#### Confirm planned purchase orders (75.40.080.100.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders

From the main menu, navigate to Master planning > Planned orders; Firm planned POs into actual POs; Click Save.

Test cases:

- `75.40.080.100.250.100` Firm planned PO — From the main menu, navigate to Master planning > Planned orders; Convert planned PO to actual PO; Click Save.

#### Review and react to delayed receipts (75.40.080.100.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase order follow-up
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase order follow-up; Identify delayed receipts and take corrective action.

Test cases:

- `75.40.080.100.300.100` Review delayed receipts — From the main menu, navigate to Procurement and sourcing > Purchase order follow-up; Open delayed receipts report and analyze impact.

#### Review and react to short receipts (75.40.080.100.350)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase order follow-up
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-introduction

From the main menu, navigate to Procurement and sourcing > Purchase order follow-up; Identify short receipts and initiate resolution.

Test cases:

- `75.40.080.100.350.100` Review short receipts — From the main menu, navigate to Procurement and sourcing > Purchase order follow-up; Open short receipts report and analyze impact.

#### Review and react to action messages (75.40.080.100.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Action messages
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/action-messages

From the main menu, navigate to Master planning > Action messages; Respond to action messages from master planning.

Test cases:

- `75.40.080.100.400.100` Review action messages — From the main menu, navigate to Master planning > Action messages; Open action messages and take action (reschedule, cancel, expedite).

## Analyze supply purchase plan (75.40.100.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Supply Chain Management
- APQC: 4.2.3 Order materials and services
- Functional area: Business process catalog > Source to pay

Analyzes supply and purchase plans to ensure timely procurement aligned with demand forecasts, inventory levels, and project needs. This process supports master planning activities by reviewing planned purchase orders, delayed or short receipts, and responding to action messages. It enables proactive decision-making to adjust supply plans, confirm procurement actions, and maintain operational continuity.

Scope & Outcomes Covers review and adjustment of planned purchase orders, confirmation of supply actions, and resolution of supply exceptions. Outcomes include:

- Validated planned purchase orders
- Adjusted supply schedules based on delays or shortages
- Executed action messages (e.g., expedite, postpone, cancel)
- Improved supply chain responsiveness and procurement accuracy

Planning Scenarios

- Planned Purchase Orders: Generated from demand forecasts, MRP, or project schedules; reviewed for confirmation or adjustment.
- Delayed Receipts: Identifies overdue deliveries; triggers follow-up or rescheduling.
- Short Receipts: Flags partial deliveries; initiates corrective actions or supplier communication.
- Action Messages: System-generated recommendations to expedite, delay, cancel, or change orders based on updated planning data.
- Project-Based Supply: Ensures alignment of supply plans with project timelines and resource needs.

Operating Model

- Procurement and planning teams review supply plans in master planning workspace.
- Action messages are processed to adjust procurement actions.
- Planned orders are confirmed or modified based on supply chain constraints and business priorities.
- Integration with inventory, production, and project modules ensures holistic planning.

Technology Support

- Dynamics 365 Supply Chain Management

- Master planning engine for generating planned orders
- Action message processing for supply adjustments
- Integration with inventory, production, and project modules
- Business Central

- Simplified planning and purchase order generation
- Visibility into supply schedules and procurement actions
- Power BI

- Dashboards for supply plan performance, delayed receipts, and action message execution

Roles & Responsibilities

- Procurement Managers: Confirm planned orders, execute action messages, coordinate with suppliers.
- Planners: Analyze supply plans, adjust schedules, validate demand forecasts.
- Warehouse / Receiving: Report short or delayed receipts, support corrective actions.
- Project Managers: Align supply plans with project milestones and resource needs.

Deliverables

- Confirmed planned purchase orders
- Action message execution logs
- Supply plan dashboards (delays, shortages, adjustments)
- Supplier follow-up records and resolution notes

### Analyze and act on supply purchase plan in Dynamics 365 Supply Chain Management (75.40.100.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

### Review and react to short receipts in Dynamics 365 Supply Chain Management (75.40.100.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.080.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Manage short receipts (backorders) in Dynamics 365 Supply Chain Management

"PO backorders" refers to a situation where a Purchase Order (PO) has lines of items that are currently not able to be fulfilled by the vendor due to a lack of inventory, meaning the items are on backorder and will be delivered at a later date once the stock becomes available.

Dynamics 365 provides tools / reports to monitor backorders, prioritize critical items, and potentially adjust the PO quantities based on current inventory levels.

### Manage short receipts (backorders) in Dynamics 365 Business Central (75.40.100.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Manage short receipts (backorders) in Dynamics 365 Supply Chain Management "PO backorders" refers to a situation where a Purchase Order (PO) has lines of items that are currently not able to be fulfilled by the vendor due to a lack of inventory, meaning the items are on backorder and will be delivered at a later date once the stock becomes available.  Dynamics 365 provides tools / reports to monitor backorders, prioritize critical items, and potentially adjust the PO quantities based on current inventory levels.

### Review and confirm planned purchase orders in Dynamics 365 Supply Chain Management (75.40.100.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.080.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Review and confirm planned purchase orders in Dynamics 365 Supply Chain Management

A "planned purchase order" refers to a proposed purchase order generated by the system's master planning process. It indicates the anticipated need for goods from a vendor based on demand forecasts and inventory levels, but it is not yet a confirmed order until it is "firmed" and becomes an actual purchase order. It's a preliminary order suggestion that can be reviewed and adjusted before firming into an actual PO..

### Review and react action messages in Dynamics 365 Supply Chain Management (75.40.100.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.40.080.100
- Functional area: Functional areas > Operations > Procurement > Procurement

Manage action messages in Dynamics 365 Supply Chain Management

Action messages suggest changes that can be made to the existing supply order to help optimize the supply plan. For example, they might recommend that you advance or postpone orders, or that you increase or decrease the order quantities.
