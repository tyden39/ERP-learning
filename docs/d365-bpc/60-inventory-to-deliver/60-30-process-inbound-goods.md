# Process inbound goods (60.30.000.000)

End-to-end process: **Inventory to deliver** (60.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4 Manage logistics and warehousing
- Functional area: Business process catalog > Inventory to deliver

Processing inbound goods in Dynamics 365 finance and operations apps includes purchase order receipt, advanced ship notice (ASN) handling, receiving against packing lists, inspection, quarantine, put-away, and handling discrepancies (short/over/damaged). It supports receiving by PO, transfer order, or direct journal, and can automate workflows for quality checks and vendor scorecarding.


## Receive goods (60.30.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.2.2 Manage inbound material flow
- Functional area: Business process catalog > Inventory to deliver

Receiving goods in Dynamics 365 finance and operations apps involves registering the arrival of products against purchase orders, verifying quantities, and updating inventory records. The process can include inspection, handling discrepancies, and posting product receipts.

### Receive a purchase order in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Procurement > Procurement

In Dynamics 365, "receive a purchase order" refers to the process of acknowledging that the goods or services specified in a purchase order have been physically received at your facility or have been performed, and updating the system to reflect this. This process is crucial for tracking inventory, managing accounts payable, and ensuring accurate financial records.

#### Receive a purchase order in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.100.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Procurement > Procurement

Receive a purchase order in a warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.010.100.010.100` Perform receive a purchase order in a warehouse — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.010.100.010.200` Review receive a purchase order in a warehouse results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Register receipt of a purchase order (60.30.010.100.100)

- Work item type: System process
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Test cases:

- `60.30.010.100.100.100` Register a purchase order from the purchase order form
- `60.30.010.100.100.200` Register a purchase order line from the inventory transations form
- `60.30.010.100.100.300` Register a purchase from the warehouse mobile device — Register the receipt of purchased goods using the Warehouse Management mobile device in Dynamics 365 Supply Chain Management, capturing item, quantity, and location as goods arrive at the dock.
- `60.30.010.100.100.400` Register a purchase order from the arrivals form — Register the arrival of purchased goods from the arrival overview form in Dynamics 365 Supply Chain Management, starting the receiving process for the expected purchase order lines.
- `60.30.010.100.100.500` Post receipts lists in batch — Post receipts lists for multiple purchase orders in a batch in Dynamics 365 Supply Chain Management to record registered receipts efficiently at scale.
- `60.30.010.100.100.600` Generate a proforma receipts list — Generate a proforma receipts list in Dynamics 365 Supply Chain Management to preview receipt quantities and details before the actual receipt is posted.

#### Recevie a purchase order (60.30.010.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Receive a purchase order in Dynamics 365 Supply Chain Management by posting the product receipt, updating on-hand inventory and recording the physical receipt against the purchase order.

Test cases:

- `60.30.010.100.200.100` Post a product receipt from the purchase order form — Post a product receipt directly from the purchase order form in Dynamics 365 Supply Chain Management to record the physical receipt of goods against the order.
- `60.30.010.100.200.110` Add LATAM-specific information to the product receipt packing slip before posting — You can add the information that's required for Latin American countries/regions when you post a packing slip in an extended LATAM section.
- `60.30.010.100.200.200` Post a product receipt from the warehouse mobile device — Post a product receipt using the Warehouse Management mobile device in Dynamics 365 Supply Chain Management as goods are received and put away.
- `60.30.010.100.200.300` Post a packing slip from a load — Post a packing slip from a load in Dynamics 365 Supply Chain Management to confirm receipt of the goods associated with the inbound load.
- `60.30.010.100.200.400` Post product receipts in batch — Post product receipts for multiple purchase orders in a batch in Dynamics 365 Supply Chain Management to record receipts efficiently at scale.
- `60.30.010.100.200.500` Generate a proforma packing slip — Generate a proforma packing slip in Dynamics 365 Supply Chain Management to preview receipt details before the product receipt is posted.
- `60.30.010.100.200.600` [NEG] Over deliver a purchase order line outside the overdelivery tolerance — Verify that Dynamics 365 Supply Chain Management prevents or warns when a purchase order line is over-delivered beyond the configured overdelivery tolerance, confirming the receipt is blocked or flagged as expected.
- `60.30.010.100.200.700` Over deliver a purchase order line within the overdelivery tolerance — Verify that Dynamics 365 Supply Chain Management accepts a receipt when a purchase order line is over-delivered within the configured overdelivery tolerance.
- `60.30.010.100.200.800` Under deliver a purchase order line outside the under delivery tolderance — Verify that Dynamics 365 Supply Chain Management prevents or warns when a purchase order line is under-delivered beyond the configured underdelivery tolerance.
- `60.30.010.100.200.900` Under deliver a purchase order line within the under delivery tolderance — Verify that Dynamics 365 Supply Chain Management accepts a receipt when a purchase order line is under-delivered within the configured underdelivery tolerance.

#### Correct a purchase order receipt (60.30.010.100.300)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Correct or cancel a posted purchase order receipt in Dynamics 365 Supply Chain Management to fix receiving errors and adjust recorded inventory.

Test cases:

- `60.30.010.100.300.100` Cancel a purchase order receipt — Cancel a posted purchase order product receipt in Dynamics 365 Supply Chain Management to reverse an incorrect receipt and restore the order to its pre-receipt state.
- `60.30.010.100.300.200` Correct a purchase order receipt — Correct a posted purchase order product receipt in Dynamics 365 Supply Chain Management to adjust received quantities or details without fully cancelling the receipt.

#### View registration and receipt history (60.30.010.100.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

Review the registration and receipt history for a purchase order in Dynamics 365 Supply Chain Management using receipt list and product receipt journals to audit what was received and when.

Test cases:

- `60.30.010.100.400.100` View receipt list journals for a purchase order — View the receipt list journals for a purchase order in Dynamics 365 Supply Chain Management to review registered receipt quantities.
- `60.30.010.100.400.200` View product receipt jounrals for a purchase order — View the product receipt journals for a purchase order in Dynamics 365 Supply Chain Management to review posted receipt details.
- `60.30.010.100.400.300` View product receipts — View posted product receipts in Dynamics 365 Supply Chain Management to confirm the goods recorded against a purchase order.
- `60.30.010.100.400.400` View receipts lists — View posted receipts lists in Dynamics 365 Supply Chain Management to review registered receipt records for purchase orders.

### Receive a purchase order in a warehouse in Dynamics 365 Business Central (60.30.010.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Accurately account for inter-company transfers, shipments and receipts

### Receive intercompany purchase orders in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Procurement > Procurement

In Microsoft Dynamics 365 Supply Chain Management, receiving an intercompany purchase order involves creating a product receipt for the intercompany sales order. This triggers the transfer of ownership of the goods and posts the financial impact in the relevant companies.

#### Receive intercompany purchase orders in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Procurement > Procurement

Receive intercompany purchase orders in a warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.010.200.100.100` Perform receive intercompany purchase orders in a warehouse — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.010.200.100.200` Review receive intercompany purchase orders in a warehouse results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Receive intercompany purchase orders in a warehouse in Dynamics 365 Business Central (60.30.010.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Accurately account for inter-company transfers, shipments and receipts

### Receive returned goods in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Item management

In Dynamics 365, receiving a return order involves processing a sales return order that was previously created, often based on a sales order or a return material authorization (RMA). This process includes verifying the returned items, recording the receipt in the system, and potentially issuing a credit or refund to the customer.

#### Receive returned goods in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Item management

Receive returned goods in a warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.010.300.100.100` Perform receive returned goods in a warehouse — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.010.300.100.200` Review receive returned goods in a warehouse results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Receive returned goods in a warehouse in Dynamics 365 Business Central (60.30.010.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Record receipts and returned goods into correct locations

### Receive transferred goods in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Item management

In Dynamics 365, receiving a transfer order means acknowledging the shipment of goods from a "from" warehouse to a "to" warehouse, updating inventory levels at both locations. This process involves verifying the received items against the transfer order and potentially generating work for put-away or further inventory management.

#### Receive transferred goods in a warehouse in Dynamics 365 Supply Chain Management (60.30.010.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Item management

Receive transferred goods in a warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.010.400.100.100` Perform receive transferred goods in a warehouse — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.010.400.100.200` Review receive transferred goods in a warehouse results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Receive transferred goods in a warehouse in Dynamics 365 Business Central (60.30.010.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Transfer items between warehouses to accurately record shipments and movements

### Receive goods for a retail store using the back office in Dynamics 365 Commerce (60.30.010.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > Store management

Receive goods for a retail store using the back office in Dynamics 365 Commerce, recording inbound stock against the store's inventory from Store Commerce or Retail headquarters.

### Receive goods for a retail store using the point of sale in Dynamics 365 Commerce (60.30.010.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Receive goods for a retail store directly at the point of sale in Dynamics 365 Commerce, allowing store associates to record inbound inventory at the register.

### Receive goods in a retail store using the warehouse mobile device in Dynamics 365 Supply Chain Management (60.30.010.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Item management > Engineering

Receive goods in a retail store using the Warehouse Management mobile device in Dynamics 365 Supply Chain Management, applying warehouse-enabled receiving to store locations.

#### Configure deferred receiving policies in Dynamics 365 Supply Chain Management (60.30.010.700.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Deferred receiving policies
- Menu item: &mi=Display:WHSDeferredReceivingPolicy
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mixed-license-plate-receiving

Configure and maintain Warehouse management > Setup > Mobile device > Deferred receiving policies for the parent scenario.

Test cases:

- `60.30.010.700.030.010` Create deferred receiving policy — Create deferred receiving policy for Configure deferred receiving policies in Dynamics 365 Supply Chain Management.
- `60.30.010.700.030.020` View deferred receiving policy — View deferred receiving policy for Configure deferred receiving policies in Dynamics 365 Supply Chain Management.
- `60.30.010.700.030.030` Delete deferred receiving policy — Delete deferred receiving policy for Configure deferred receiving policies in Dynamics 365 Supply Chain Management.

#### Configure disposition codes in Dynamics 365 Supply Chain Management (60.30.010.700.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Disposition codes
- Menu item: &mi=Display:WHSDispositionTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/sales-returns-unannounced; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-dispositions-codes

Configure and maintain Warehouse management > Setup > Mobile device > Disposition codes for the parent scenario.

Test cases:

- `60.30.010.700.040.010` Create disposition code — Create disposition code for Configure disposition codes in Dynamics 365 Supply Chain Management.
- `60.30.010.700.040.020` View disposition code — View disposition code for Configure disposition codes in Dynamics 365 Supply Chain Management.
- `60.30.010.700.040.030` Delete disposition code — Delete disposition code for Configure disposition codes in Dynamics 365 Supply Chain Management.

#### Receive goods in a retail store using the warehouse mobile device in Dynamics 365 Supply Chain Management (60.30.010.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Arrival overview
- Menu item: WHSArrivalOverview
- Functional area: Functional areas > Operations > Item management > Engineering

Receive goods in a retail store using the warehouse mobile device in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.010.700.100.100` Perform receive goods in a retail store using the warehouse mobile device — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.010.700.100.200` Review receive goods in a retail store using the warehouse mobile device results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Request inbound delivery of purchased fleet equipment in NAXT365 (60.30.010.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive purchased fleet equipment through inbound movements in NAXT365 (60.30.010.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive purchased fleet equipment using NAXT Equipment Operations Mobile App in NAXT365 (60.30.010.703)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive supplier-dropped fleet equipment in NAXT365 (60.30.010.704)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive supplier-dropped fleet equipment using NAXT Equipment Operations Mobile App in NAXT365 (60.30.010.705)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive returned fleet equipment sales in NAXT365 (60.30.010.706)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive fleet sales returns using NAXT Equipment Operations Mobile App in NAXT365 (60.30.010.707)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive customer-dropped fleet equipment sales returns in NAXT365 (60.30.010.708)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive fleet sales drop-offs using NAXT Equipment Operations Mobile App in NAXT365 (60.30.010.709)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

## Label received goods (60.30.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.2.2 Manage inbound material flow
- Functional area: Business process catalog > Inventory to deliver

Labeling received goods in Dynamics 365 finance and operations apps typically involves printing and applying barcoded labels to items or pallets during or after receipt, supporting warehouse tracking and scanning.

### Print labels for a retail store in Dynamics 365 Supply Chain Management (60.30.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Document routing
- Menu item: WHSDocumentRouting
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-license-plate-labels-using-label-layouts; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Generate and print product or shelf labels for a retail store in Dynamics 365 Supply Chain Management so that received goods are correctly labeled for sale.

#### Print labels for a retail store in Dynamics 365 Supply Chain Management (60.30.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Document routing
- Menu item: WHSDocumentRouting
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-license-plate-labels-using-label-layouts; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Print labels for a retail store in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.020.100.100.100` Create a printing record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.020.100.100.200` Update a printing record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Print labels using the warehouse mobile device in Dynamics 365 Supply Chain Management (60.30.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Document routing
- Menu item: WHSDocumentRouting
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-license-plate-labels-using-label-layouts; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

To print labels using a warehouse mobile device in Dynamics 365, you'll need to configure mobile device menu items that trigger the printing process. This involves setting up menu items that link to specific label layouts and printers, either directly from the mobile app or through an external service.

#### Print labels using the warehouse mobile device in Dynamics 365 Supply Chain Management (60.30.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Document routing
- Menu item: WHSDocumentRouting
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-license-plate-labels-using-label-layouts; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Print labels using the warehouse mobile device in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.020.200.100.100` Create a printing record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.020.200.100.200` Update a printing record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Print labels using the warehouse mobile device in Dynamics 365 Business Central (60.30.020.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use any software/handheld for real-time printing of labels

### Use Bar Tender integration to generate labels in Dynamics 365 Supply Chain Management (60.30.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Document routing
- Menu item: WHSDocumentRouting
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-license-plate-labels-using-label-layouts; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

BarTender integration with Microsoft Dynamics 365 allows users to design, manage, and print labels directly from within Dynamics 365, streamlining the labeling process and eliminating the need for manual data entry or workarounds. It connects Dynamics 365 data with BarTender's labeling software, enabling automated, flexible, and accurate label printing.

#### Use Bar Tender integration to generate labels in Dynamics 365 Supply Chain Management (60.30.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Document routing > Document routing
- Menu item: WHSDocumentRouting
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-license-plate-labels-using-label-layouts; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Use Bar Tender integration to generate labels in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.020.300.100.100` Create a printing record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.020.300.100.200` Update a printing record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use Bar Tender integration to generate labels in Dynamics 365 Business Central (60.30.020.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Print labels using BarTender for immediate, real-time printing and better efficiency

## Put away received goods (60.30.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.2.2 Manage inbound material flow
- Functional area: Business process catalog > Inventory to deliver

Put-away in Dynamics 365 finance and operations apps involves moving received goods from the receiving area to storage locations, often using system-directed logic based on product/location setup, and can include scanning for confirmation.

### Receive stocked products in Dynamics 365 Supply Chain Management (60.30.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Put away work
- Menu item: WHSWorkTablePutaway
- Functional area: Functional areas > Operations > Item management

In Dynamics 365 Supply Chain Management, receiving stocked products typically involves using purchase orders and product receipts. Stocked products are items that are tracked in inventory and can be sold or used in production. The process involves creating a purchase order for the items, receiving the products, and then using a product receipt to officially record the arrival and update inventory records.

#### Receive stocked products in Dynamics 365 Supply Chain Management (60.30.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Put away work
- Menu item: WHSWorkTablePutaway
- Functional area: Functional areas > Operations > Item management

Receive stocked products in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.030.100.100.100` Perform receive stocked products — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.030.100.100.200` Review receive stocked products results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Receive stocked products in Dynamics 365 Business Central (60.30.030.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Receive stocked items for consumption or sale

### Receive subcontracted goods for production in Dynamics 365 Supply Chain Management (60.30.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Put away work
- Menu item: WHSWorkTablePutaway
- Functional area: Functional areas > Operations > Production > Manufacturing quality

In Dynamics 365 Supply Chain Management, "Receive subcontracted goods for production" refers to the process of physically receiving materials or components from a subcontractor into your inventory after they have been manufactured or processed by that subcontractor, as part of your overall production flow. This process typically involves creating a purchase order for the subcontracted item, receiving the goods in a designated location, and then utilizing them as a component in your own production orders.

#### Receive subcontracted goods for production in Dynamics 365 Supply Chain Management (60.30.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inbound > Put away work
- Menu item: WHSWorkTablePutaway
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Receive subcontracted goods for production in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.030.200.100.100` Perform receive subcontracted goods for production — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.030.200.100.200` Review receive subcontracted goods for production results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Receive subcontracted goods for production in Dynamics 365 Business Central (60.30.030.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Receive items from co-manufacturers for sale

## Cross-dock received goods to outbound orders (60.30.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.2.2 Manage inbound material flow
- Functional area: Business process catalog > Inventory to deliver

Cross-docking in Dynamics 365 finance and operations apps allows received goods to be directly allocated to outbound orders, bypassing storage, and is typically system-driven based on order demand.

### Cross dock inbound inventory direct to sales orders in Dynamics 365 Supply Chain Management (60.30.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

In Dynamics 365 Supply Chain Management, cross-docking inbound inventory directly to sales orders involves a process where received goods bypass traditional warehouse storage and are immediately transferred to the outbound dock for fulfillment of sales orders. This streamlines operations by reducing storage time and costs while accelerating order fulfillment.

#### Cross dock inbound inventory direct to sales orders in Dynamics 365 Supply Chain Management (60.30.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Cross dock inbound inventory direct to sales orders in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.040.100.100.100` Perform cross dock inbound inventory direct to sales orders — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.040.100.100.200` Review cross dock inbound inventory direct to sales orders results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Cross dock inbound inventory directly to sales orders in Dynamics 365 Business Central (60.30.040.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Cross docking allows for sales without requiring pick or put away process, while still accounting for inventory in/out.

### Cross dock inventory to retail stores (transfer order to replenish in Dynamics 365 Supply Chain Management (60.30.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Cross-dock received inventory to retail stores in Dynamics 365 Supply Chain Management by using transfer orders to move goods directly to stores for replenishment without intermediate storage.

#### Cross dock inventory to retail stores (transfer order to replenish in Dynamics 365 Supply Chain Management (60.30.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Cross dock inventory to retail stores (transfer order to replenish in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.040.200.100.100` Perform cross dock inventory to retail stores (transfer order to replenish — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.040.200.100.200` Review cross dock inventory to retail stores (transfer order to replenish results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Cross dock inventory to other warehouses in Dynamics 365 Supply Chain Management (60.30.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

In Dynamics 365 Supply Chain Management, cross-docking involves transferring inventory from one warehouse to another with minimal or no storage time, streamlining the supply chain and reducing warehousing costs. To define cross-docking for other warehouses, you'll need to configure planned cross-docking, which involves enabling features, creating cross-docking templates, and setting up work policies.

#### Configure cross docking policy in Dynamics 365 Supply Chain Management (60.30.040.300.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Work > Cross docking policy
- Menu item: &mi=Display:WHSCrossDockOpportunityPolicy
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/cross-docking-opportunities

Configure and maintain Warehouse management > Setup > Work > Cross docking policy for the parent scenario.

Test cases:

- `60.30.040.300.020.010` Create cross docking policy — Create cross docking policy for Configure cross docking policy in Dynamics 365 Supply Chain Management.
- `60.30.040.300.020.020` View cross docking policy — View cross docking policy for Configure cross docking policy in Dynamics 365 Supply Chain Management.
- `60.30.040.300.020.030` Delete cross docking policy — Delete cross docking policy for Configure cross docking policy in Dynamics 365 Supply Chain Management.
- `60.30.040.300.020.040` Add demand source criterion to cross docking policy — Add demand source criterion to cross docking policy for Configure cross docking policy in Dynamics 365 Supply Chain Management.

#### Cross dock inventory to other warehouses in Dynamics 365 Supply Chain Management (60.30.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Cross dock inventory to other warehouses in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.040.300.100.100` Perform cross dock inventory to other warehouses — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.040.300.100.200` Review cross dock inventory to other warehouses results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Cross dock inventory to other warehouses in Dynamics 365 Business Central (60.30.040.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates
- References: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/organization-administration-home-page?context=%2fdynamics365%2fcontext%2ffinance#general-organization-administration

Cross docking allows for transfers from receiving to shipping, without receipt/picking process, while still accounting for inventory in/out.

## Quarantine goods at receipt (60.30.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.2.2 Manage inbound material flow
- Functional area: Business process catalog > Inventory to deliver

Quarantine in Dynamics 365 finance and operations apps involves placing received goods in a quality hold location for inspection or disposition before they are available for use or sale.

### Use an inventory blocking in Dynamics 365 Supply Chain Management to quarantine inventory (60.30.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

You can use inventory blocking to effectively quarantine inventory, preventing it from being used in other processes until it's approved or resolved. This is especially useful during quality checks, where inventory might be held in a quarantine state until it passes inspection.

#### Use an inventory blocking in Dynamics 365 Supply Chain Management to quarantine inventory (60.30.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

Use an inventory blocking in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.060.100.100.100` Perform use an inventory blocking — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.060.100.100.200` Review use an inventory blocking results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure cAPA root cause in Dynamics 365 Supply Chain Management (60.30.060.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA root causes
- Menu item: QMSCAPARootCause
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the cached CAPA root causes setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `60.30.060.100.110.100` View cAPA root cause — Perform the profile-supported operation "View cAPA root cause" for CAPA root causes from the cached QMSCAPARootCause surface; do not infer continuation beyond captured controls.
- `60.30.060.100.110.200` Open in Microsoft Office — Perform the profile-supported operation "Open in Microsoft Office" for CAPA root causes from the cached QMSCAPARootCause surface; do not infer continuation beyond captured controls.

### Use an inventory status in Dynamics 365 Supply Chain Management to quarantine inventory (60.30.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

You can quarantine inventory using inventory statuses by creating a specific inventory status, such as "Quarantine," and then setting it as a blocking status. This status effectively prevents the inventory from being used in sales, production, or other operations while it's being quarantined.

#### Use an inventory status in Dynamics 365 Supply Chain Management to quarantine inventory (60.30.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

Use an inventory status in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.060.200.100.100` Perform use an inventory status — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.060.200.100.200` Review use an inventory status results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Quarantine orders in Dynamics 365 Supply Chain Management to quarantine inventory (60.30.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

In Dynamics 365 Supply Chain Management, "Quarantine orders" are used to physically move inventory to a separate quarantine warehouse to block it from being used or sold until a quality inspection or other process is completed. This is a controlled way of handling items that need to be inspected before they can be released back into general inventory.

#### Use Quarantine orders in Dynamics 365 Supply Chain Management to quarantine inventory (60.30.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

Use Quarantine orders in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.30.060.300.100.100` Perform use quarantine orders — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.30.060.300.100.200` Review use quarantine orders results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
