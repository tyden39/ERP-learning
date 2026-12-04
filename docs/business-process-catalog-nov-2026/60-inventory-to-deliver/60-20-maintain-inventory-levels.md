# Maintain inventory levels (60.20.000.000)

End-to-end process: **Inventory to deliver** (60.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4 Manage logistics and warehousing
- Functional area: Business process catalog > Inventory to deliver
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/inventory-to-deliver-maintain-inventory-levels-overview

Maintaining inventory levels in Dynamics 365 finance and operations apps covers tracking on-hand quantities, setting up min/max thresholds, automatic replenishment, inventory journals for adjustments, and supporting cycle and physical counts. It enables real-time visibility and control over stock, supports ABC classification, and provides tools for inventory valuation and reconciliation.


## Track supplier-owned and consigned inventory (60.20.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.3.1 Manage and track inventory deployment
- Functional area: Business process catalog > Inventory to deliver

Dynamics 365 finance and operations apps supports supplier managed and consignment inventory by allowing organizations to track inventory owned by suppliers but stored at their own locations. The system enables visibility of consigned stock, triggers ownership transfer upon consumption, and supports supplier reconciliation and reporting.

### Convert ownership of supplier consigned inventory in Dynamics 365 Supply Chain Management (60.20.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

This scenario involves transferring ownership of consigned inventory from the supplier to the company when the inventory is consumed or sold. Dynamics 365 finance and operations apps automates this process, updating inventory records and triggering financial postings.

#### Convert ownership of supplier consigned inventory in Dynamics 365 Supply Chain Management (60.20.010.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Convert ownership of supplier consigned inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.010.100.100.100` Create a tracking record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.010.100.100.200` Update a tracking record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Define supplier consignment policies in Dynamics 365 Supply Chain Management (60.20.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Dynamics 365 allows configuration of supplier consignment policies, such as terms for ownership transfer, replenishment, and consumption rules.

#### Define supplier consignment policies in Dynamics 365 Supply Chain Management (60.20.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Define supplier consignment policies in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.010.200.100.100` Create a tracking record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.010.200.100.200` Update a tracking record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Establish supplier consignment relationship in Dynamics 365 Supply Chain Management (60.20.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Dynamics 365 supports establishing formal consignment relationships with suppliers, including agreements and system setup for consigned inventory.

#### Establish supplier consignment relationship in Dynamics 365 Supply Chain Management (60.20.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Establish supplier consignment relationship in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.010.300.100.100` Create a tracking record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.010.300.100.200` Update a tracking record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Consume supplier consigned inventory in Dynamics 365 Supply Chain Management (60.20.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Dynamics 365 tracks consumption of supplier consigned inventory, updating ownership and triggering financial postings.

#### Consume supplier consigned inventory in Dynamics 365 Supply Chain Management (60.20.010.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Consume supplier consigned inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.010.400.100.100` Create a tracking record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.010.400.100.200` Update a tracking record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Consume supplier managed inventory in Dynamics 365 Supply Chain Management (60.20.010.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Dynamics 365 can track consumption of supplier managed inventory, updating balances and triggering replenishment.

#### Consume supplier managed inventory in Dynamics 365 Supply Chain Management (60.20.010.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Consume supplier managed inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.010.500.100.100` Create a tracking record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.010.500.100.200` Update a tracking record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Receive supplier managed inventory in Dynamics 365 Supply Chain Management (60.20.010.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Dynamics 365 can record receipt of supplier managed inventory, updating balances and triggering supplier notifications.

#### Receive supplier managed inventory in Dynamics 365 Supply Chain Management (60.20.010.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Receive supplier managed inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.010.600.100.100` Create a tracking record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.010.600.100.200` Update a tracking record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Track supplier consigned inventory in Dynamics 365 Supply Chain Management (60.20.010.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Dynamics 365 tracks supplier consigned inventory, providing visibility, reporting, and reconciliation.

#### Track supplier consigned inventory in Dynamics 365 Supply Chain Management (60.20.010.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: EcoResProductPerCompany
- Functional area: Functional areas > Operations > Item management > Product information management

Track supplier consigned inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.010.700.100.100` Create a tracking record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.010.700.100.200` Update a tracking record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Register supplier-owned consigned fleet equipment in Dynamics 365 Supply Chain Management (60.20.010.701)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory

## Track customer-owned and consigned inventory (60.20.015.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3.6 Track third-party logistics storage and shipping performance
- Functional area: Business process catalog > Inventory to deliver

Dynamics 365 finance and operations apps allows tracking of customer managed and consigned inventory, where inventory is owned by the customer but stored at the organization's location. The system supports visibility, usage tracking, and reconciliation for customer-owned stock.

### Track inventory being consigned out to customers in Dynamics 365 Supply Chain Management (60.20.015.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario involves tracking inventory that is physically sent to customers but remains the company's property until consumed or sold. Dynamics 365 finance and operations apps supports this by designating inventory as consigned, maintaining visibility, and managing ownership transfer upon consumption or sale.

#### Track inventory being consigned out to customers in Dynamics 365 Supply Chain Management (60.20.015.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Track inventory being consigned out to customers in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.100.100.100` Perform track inventory being consigned out to customers — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.100.100.200` Review track inventory being consigned out to customers results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Track inventory being consigned out to customers in Dynamics 365 Business Central (60.20.015.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Track inventory that is consigned out to customers in Dynamics 365 Business Central so that goods physically held by the customer remain owned and valued by your organization until they are sold or consumed.

### Track inventory being consigned out to employees in Dynamics 365 Supply Chain Management (60.20.015.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Human resources > Human resources

This scenario covers tracking inventory issued to employees (e.g., tools, equipment) but not yet expensed or transferred in ownership. Dynamics 365 can manage this by assigning inventory to employee-specific locations or accounts, maintaining visibility until final disposition.

#### Track inventory being consigned out to employees in Dynamics 365 Supply Chain Management (60.20.015.150.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Human resources > Human resources

Track inventory being consigned out to employees in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.150.100.100` Perform track inventory being consigned out to employees — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.150.100.200` Review track inventory being consigned out to employees results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Track inventory being consigned out to vendors in Dynamics 365 Supply Chain Management (60.20.015.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario involves tracking inventory sent to vendors for subcontracting, repair, or processing, while retaining ownership. Dynamics 365 supports this by designating vendor locations and managing inventory status.

#### Track inventory being consigned out to vendors in Dynamics 365 Supply Chain Management (60.20.015.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Track inventory being consigned out to vendors in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.200.100.100` Perform track inventory being consigned out to vendors — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.200.100.200` Review track inventory being consigned out to vendors results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Track inventory being consigned out to vendors in Dynamics 365 Business Central (60.20.015.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Track inventory that is consigned out to vendors in Dynamics 365 Business Central so that stock placed with a vendor remains owned and valued by your organization until it is consumed or returned.

### Disposition consigned inventory via return in Dynamics 365 Supply Chain Management (60.20.015.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario covers returning consigned inventory to the original owner (e.g., supplier or company) when not consumed. Dynamics 365 manages this through return orders and updates inventory and financial records accordingly.

#### Disposition consigned inventory via return in Dynamics 365 Supply Chain Management (60.20.015.250.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Disposition consigned inventory via return in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.250.100.100` Perform disposition consigned inventory via return — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.250.100.200` Review disposition consigned inventory via return results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Disposition consigned inventory via return in Dynamics 365 Business Central (60.20.015.251)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Disposition consigned inventory in Dynamics 365 Business Central by returning it, so that goods held on consignment are sent back and inventory ownership and valuation are updated accordingly.

### Disposition consigned inventory via sale in Dynamics 365 Supply Chain Management (60.20.015.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario involves selling consigned inventory, triggering ownership transfer and financial postings in Dynamics 365.

#### Disposition consigned inventory via sale in Dynamics 365 Supply Chain Management (60.20.015.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Disposition consigned inventory via sale in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.300.100.100` Perform disposition consigned inventory via sale — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.300.100.200` Review disposition consigned inventory via sale results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Disposition consigned inventory via sale in Dynamics 365 Business Central (60.20.015.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Disposition consigned inventory in Dynamics 365 Business Central by selling it, converting consigned stock into a customer sale and recognizing the related revenue and inventory reduction.

### Disposition consigned inventory via movement journal in Dynamics 365 Supply Chain Management (60.20.015.350)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Dynamics 365 allows disposition of consigned inventory through movement journals, adjusting inventory balances and locations.

#### Disposition consigned inventory via movement journal in Dynamics 365 Supply Chain Management (60.20.015.350.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Disposition consigned inventory via movement journal in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.350.100.100` Perform disposition consigned inventory via movement journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.350.100.200` Review disposition consigned inventory via movement journal results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Disposition consigned inventory via movement journal in Dynamics 365 Business Central (60.20.015.351)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Disposition consigned inventory in Dynamics 365 Business Central using a movement journal to reclassify or relocate the consigned stock and update its inventory status.

### Disposition inventory via another consignment order in Dynamics 365 Supply Chain Management (60.20.015.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

This scenario covers transferring consigned inventory to another consignment arrangement, such as from one customer or location to another, managed through consignment orders in Dynamics 365.

#### Disposition inventory via another consignment order in Dynamics 365 Supply Chain Management (60.20.015.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Disposition inventory via another consignment order in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.400.100.100` Perform disposition inventory via another consignment order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.400.100.200` Review disposition inventory via another consignment order results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Disposition consigned inventory via another consignment order in Dynamics 365 Business Central (60.20.015.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Disposition consigned inventory in Dynamics 365 Business Central by transferring it to another consignment order, reassigning the goods to a different consignment arrangement.

### Disposition consigned inventory by converting to a fixed asset in Dynamics 365 Supply Chain Management (60.20.015.450)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Finance > Accounting > Asset financials

Dynamics 365 supports converting consigned inventory to fixed assets, updating inventory and asset registers and triggering financial postings.

#### Disposition consigned inventory by converting to a fixed asset in Dynamics 365 Supply Chain Management (60.20.015.450.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Finance > Accounting > Asset financials

Disposition consigned inventory by converting to a fixed asset in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.450.100.100` Perform disposition consigned inventory by converting to a fixed asset — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.450.100.200` Review disposition consigned inventory by converting to a fixed asset results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Disposition consigned inventory by converting to a fixed asset in Dynamics 365 Business Central (60.20.015.451)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Asset financials

Disposition consigned inventory in Dynamics 365 Business Central by converting it into a fixed asset when the goods are retained for internal use rather than sold.

### Disposition consigned inventory by consuming on a production order in Dynamics 365 Supply Chain Management (60.20.015.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Production > Manufacturing

This scenario involves consuming consigned inventory in production, with Dynamics 365 updating inventory and financial records upon consumption.

#### Disposition consigned inventory by consuming on a production order in Dynamics 365 Supply Chain Management (60.20.015.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Production > Manufacturing

Disposition consigned inventory by consuming on a production order in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.500.100.100` Perform disposition consigned inventory by consuming on a production order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.500.100.200` Review disposition consigned inventory by consuming on a production order results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Disposition consigned inventory by consuming on a production order in Dynamics 365 Business Central (60.20.015.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Disposition consigned inventory in Dynamics 365 Business Central by consuming it on a production order, issuing the consigned material to manufacturing and updating inventory and cost.

### Reconcile customer consigned inventory in Dynamics 365 Supply Chain Management (60.20.015.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Dynamics 365 provides tools to reconcile consigned inventory balances with customers, ensuring records match and discrepancies are addressed.

#### Reconcile customer consigned inventory in Dynamics 365 Supply Chain Management (60.20.015.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Consignment > Consignment inventory
- Menu item: InventConsignment
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Reconcile customer consigned inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.015.600.100.100` Perform reconcile customer consigned inventory — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.015.600.100.200` Review reconcile customer consigned inventory results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Process inventory movements (60.20.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3.8 Manage warehouse transfers
- Functional area: Business process catalog > Inventory to deliver

Dynamics 365 finance and operations apps supports inventory movements such as transfers between locations, warehouses, or legal entities. Movements can be tracked via transfer orders, journals, or automated workflows, ensuring accurate inventory records and financial postings.

### Use movement journal to process inventory movements in Dynamics 365 Supply Chain Management (60.20.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Movement journals in Dynamics 365 finance and operations apps are used to record inventory movements that do not involve a financial transaction, such as relocating items within a warehouse or correcting inventory counts. They allow users to adjust inventory quantities and locations, supporting operational accuracy and audit trails.

#### Use movement journal to process inventory movements in Dynamics 365 Supply Chain Management (60.20.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use movement journal to process inventory movements in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.020.100.100.100` Create a movement journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.100.100.200` Add lines to the movement journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.100.100.300` Validate the movement journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.100.100.400` Post the movement journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use movement journal to process inventory movements in Dynamics 365 Business Central (60.20.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use to move items from one internal location (warehouse) to another.

### Replenish warehouse locations in Dynamics 365 Supply Chain Management (60.20.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

In Dynamics 365, replenishing warehouse locations involves setting up various configurations to determine how and when inventory is moved between locations. Key aspects include defining replenishment templates, location directives, and potentially using waves or kanbans.

#### Replenish warehouse locations in Dynamics 365 Supply Chain Management (60.20.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Replenish warehouse locations in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.020.200.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.200.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.200.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.200.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Replenish warehouse locations in Dynamics 365 Business Central (60.20.020.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Identify when inventory for shipping or storage needs to be restocked

### Transfer inventory between sites in Dynamics 365 Supply Chain Management (60.20.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

To transfer inventory between sites in Dynamics 365, you can use either a transfer order or an item transfer journal. Transfer orders are used for more complex scenarios involving shipping and receiving, while item transfer journals are for simpler, direct transfers.

#### Transfer inventory between sites in Dynamics 365 Supply Chain Management (60.20.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Transfer inventory between sites in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.020.300.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.300.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.300.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.300.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Transfer inventory between sites in Dynamics 365 Business Central (60.20.020.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Move inventory between internal locations, useful for dedicated put away or picking areas

### Use transfer journals to move inventory in Dynamics 365 Supply Chain Management (60.20.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Transfer journals in Dynamics 365 finance and operations apps are used for simple inventory movements between locations within the same site, without generating a transfer order. They are suitable for internal relocations and quick adjustments.

#### Use transfer journals to move inventory in Dynamics 365 Supply Chain Management (60.20.020.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use transfer journals to move inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.020.400.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.400.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.400.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.020.400.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use transfer journals to move inventory in Dynamics 365 Business Central (60.20.020.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use to move inventory or adjust stock levels when there is no sale or purchase, or add costs to existing items.

### Transfer rental items between locations in Dynamics 365 Supply Chain Management (60.20.020.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory

### Dispatch internal fleet equipment movements in NAXT365 (60.20.020.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Dispatch internal fleet transfers using NAXT Equipment Operations Mobile App in NAXT365 (60.20.020.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive internal fleet equipment transfers in NAXT365 (60.20.020.703)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Receive internal fleet transfers using NAXT Equipment Operations Mobile App in NAXT365 (60.20.020.704)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Reverse rental item transfers between locations in Dynamics 365 Supply Chain Management (60.20.020.705)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory

## Stage inventory (60.20.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3.3 Track product availability
- Functional area: Business process catalog > Inventory to deliver

Staging inventory in Dynamics 365 finance and operations apps involves temporarily holding inventory in a designated area before final put-away, picking, or shipment. Staging supports efficient warehouse operations and can be tracked by location and status.

### Stage outbound goods in a warehouse in Dynamics 365 Supply Chain Management (60.20.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

In Dynamics 365 Supply Chain Management, defining the "stage" for outbound goods refers to setting up how goods are moved and managed before being shipped, including picking, packing, and sorting. This process involves various steps, including releasing documents, creating work, and utilizing mobile device menus for tasks like picking and loading.

#### Stage outbound goods in a warehouse in Dynamics 365 Supply Chain Management (60.20.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Stage outbound goods in a warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.030.100.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.030.100.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.030.100.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Stage outbound goods in a warehouse in Dynamics 365 Business Central (60.20.030.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Staging functionality allows for easier visual tracking in warehouse shipping area, reducing risk of shipping wrong items

### Stage received goods in a warehouse in Dynamics 365 Supply Chain Management (60.20.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

In Dynamics 365 Supply Chain Management, defining the "stage" for inbound goods refers to setting up how goods are moved and managed before being inspected and put-away to warehouse locations. This process involves various steps, including releasing documents, creating work, and utilizing mobile device menus for tasks like picking and put-away.

#### Stage received goods in a warehouse in Dynamics 365 Supply Chain Management (60.20.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Stage received goods in a warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.030.200.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.030.200.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.030.200.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Stage received goods in a warehouse in Dynamics 365 Business Central (60.20.030.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Staging functionality allows for easier visual tracking in warehouse receipts area, reducing risk of incorrect cutaways.

## Count inventory (60.20.040.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3.3 Track product availability
- Functional area: Business process catalog > Inventory to deliver

Dynamics 365 finance and operations apps supports inventory counting through physical inventory counts and cycle counts. The system enables count scheduling, variance reporting, and adjustment posting, supporting compliance and inventory accuracy.

### Use ABC classification systems to determine what to count in Dynamics 365 Supply Chain Management (60.20.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Item management

ABC classification in Dynamics 365 finance and operations apps allows inventory items to be categorized by value or movement frequency (A = high, B = medium, C = low), helping prioritize which items to count more frequently and optimize cycle counting plans.

#### Use ABC classification systems to determine what to count in Dynamics 365 Supply Chain Management (60.20.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Item management

Use ABC classification systems to determine what to count in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.040.100.100.100` Create a planning record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.100.100.200` Update a planning record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use ABC classification systems to determine what to count in Dynamics 365 Business Central (60.20.040.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use categories for cycle counting (high, moderate and low value items) to determine priority of inventory accuracy.

### Use cycle count plans to plan when to count in Dynamics 365 Supply Chain Management (60.20.040.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Item management > Engineering

Cycle count plans in Dynamics 365 finance and operations apps automate scheduling of inventory counts based on ABC classification, item groups, or other criteria, ensuring regular and systematic counting throughout the year.

#### Use cycle count plans to plan when to count in Dynamics 365 Supply Chain Management (60.20.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Item management > Engineering

Use cycle count plans to plan when to count in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.040.200.100.100` Create a planning record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.200.100.200` Update a planning record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure cycle count plans in Dynamics 365 Supply Chain Management (60.20.040.200.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cycle counting > Cycle count plans
- Menu item: $mi=Display:WHSCycleCountPlan
- Functional area: Functional areas > Operations > Item management > Engineering

A warehouse manager configures cycle count plans when planning recurring inventory audits and balancing count frequency against available warehouse capacity. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Cycle counting > Cycle count plans. This is the Warehouse management counting solution, not the separate Inventory management counting solution; the items and warehouse must use warehouse management processes, and the relevant location profiles must allow cycle counting. Review the Cycle counting plan ID and Description together with Work pool ID, Maximum number of cycle counts and Days between cycle counting. Plans support creation of counting work immediately or periodically through a batch job; the setup decisions define the intended work-generation scope rather than recording a physical count. For example, a warehouse can review the maximum count workload alongside the interval before locations become eligible to be counted again. For ordinary cycle counting, selection queries identify locations for work and do not mean that only the queried products will be counted: work covers the whole location, with partial-location counting a separate process. Creating counting work does not itself block the location's on-hand inventory from reservation or outbound processing. Coordinate the plan with the people who will process counting work and review differences; configuring the plan does not perform those later tasks. Questions to ask include how counting capacity is balanced with other warehouse work and how teams distinguish location selection from the scope of items actually counted. Listen for indicators such as a product filter being treated as an item-only counting instruction or expected count intervals that ignore recently completed work. Define cycle count plans, work pools, count frequency, empty-location handling, count limits, and work templates. Ask how locations and products are selected, how often counts should recur, and whether empty locations need counting; listen for operational capacity limits and exception policies.

Test cases:

- `60.20.040.200.200.100` Create a cycle count plan — Create a cycle count plan using the captured plan fields.
- `60.20.040.200.200.200` Delete a cycle count plan — Invoke Delete for the selected cycle count plan.
- `60.20.040.200.200.300` Process a cycle counting plan — Invoke the exact Process cycle counting plan action for the selected plan.
- `60.20.040.200.200.400` Select locations for a cycle count plan — Invoke the exact Select locations action for the selected plan.
- `60.20.040.200.200.500` View a cycle count plan definition — Review an exact existing plan's header, limits, empty-location policy and current references without processing the plan, generating work or selecting products.

### Use cycle count plans to plan when to count in Dynamics 365 Business Central (60.20.040.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Define counting frequency in the Physical inventory journal

### Use cycle counting groups to plan what to count in Dynamics 365 Supply Chain Management (60.20.040.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Item management

Cycle counting groups in Dynamics 365 finance and operations apps allow grouping of items for counting based on criteria such as location, product type, or ABC class, streamlining the planning and execution of cycle counts.

#### Use cycle counting groups to plan what to count in Dynamics 365 Supply Chain Management (60.20.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Item management

Use cycle counting groups to plan what to count in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.040.300.100.100` Create a planning record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.300.100.200` Update a planning record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use cycle counting groups to plan what to count in Dynamics 365 Business Central (60.20.040.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Define items, item types and components for cycle counting in the Physical Inventory journal

### Use cycle counting journals to count inventory in Dynamics 365 Supply Chain Management (60.20.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Item counting > Counting
- Menu item: InventJournalTableCount
- Functional area: Functional areas > Operations > Item management

Cycle counting journals in Dynamics 365 finance and operations apps record the results of cycle counts, allowing users to enter counted quantities, reconcile differences, and update inventory records.

#### Use cycle counting journals to count inventory in Dynamics 365 Supply Chain Management (60.20.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Item counting > Counting
- Menu item: InventJournalTableCount
- Functional area: Functional areas > Operations > Item management

Use cycle counting journals to count inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.040.400.100.100` Create a counting journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.400.100.200` Add lines to the counting journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.400.100.300` Validate the counting journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.400.100.400` Post the counting journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use cycle counting journals to count inventory in Dynamics 365 Business Central (60.20.040.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Physical Inventory journal page for cycle counting - usually used when there is no direct pick or cutaways

### Use tag counting to perform a full auditable inventory count in Dynamics 365 Supply Chain Management (60.20.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

In Dynamics 365, tag counting refers to a process used during physical inventory counts where each inventory item is assigned a numbered tag. This tag is then used to record the item number and counted quantity in a tag counting journal. After posting the journal, the data is transferred to a counting journal, which is then used to reconcile with the system's on-hand inventory.

#### Use tag counting to perform a full auditable inventory count in Dynamics 365 Supply Chain Management (60.20.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use tag counting to perform a full auditable inventory count in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.040.500.100.100` Create a planning record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.500.100.200` Update a planning record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use tag counting to perform a full auditable inventory count in Dynamics 365 Business Central (60.20.040.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Assign unique tag to each item to make it easier to count and record quantities during physical inventories.

### Use the warehouse mobile device to count inventory in Dynamics 365 Supply Chain Management (60.20.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Service operations > Service delivery

In Dynamics 365, a warehouse application on a mobile device will be used to count inventory in a specific location.  The application can prompt end users for specific serials, batch, and license plate counting within a specified location, and ask the user to count multiple time if a user count does not comply with the system recorded quantity.

#### Use the warehouse mobile device to count inventory in Dynamics 365 Supply Chain Management (60.20.040.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Cycle counting > Cycle count plans
- Menu item: WHSCycleCountPlanConfiguration
- Functional area: Functional areas > Operations > Service operations > Service delivery

Use the warehouse mobile device to count inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.040.600.100.100` Create a planning record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.040.600.100.200` Update a planning record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use the warehouse mobile device to count inventory in Dynamics 365 Business Central (60.20.040.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Scanners can be used during inventory counts to verify lot/LP amounts

### Count fleet equipment inventory in NAXT365 (60.20.040.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Count fleet equipment using barcode scanning in NAXT Equipment Operations Mobile App in NAXT365 (60.20.040.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

## Replenish warehouse locations (60.20.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Inventory to deliver

Replenish warehouse locations is part of the Inventory to deliver business process (added per the 2026-07-10 L1-L3 structure review, A3).

### Replenish locations using replenishment work templates in Dynamics 365 Supply Chain Management (60.20.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Replenishment > Replenishment templates
- Menu item: WHSReplenishmentTemplates
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment-over-location-capacity; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-step-codes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Replenish locations using replenishment work templates.

#### Replenish locations using replenishment work templates in Dynamics 365 Supply Chain Management (60.20.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Replenishment > Replenishment templates
- Menu item: WHSReplenishmentTemplates
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment-over-location-capacity; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-step-codes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

On the Replenishment templates page, set up templates that move inventory from bulk to pick locations, including the directive code, work template, and replenishment strategy on each line. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.20.050.100.100.100` Create a replenishment template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.050.100.100.200` Add template lines and strategy — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.050.100.100.300` Select products for the template — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Replenish locations on demand during wave processing in Dynamics 365 Supply Chain Management (60.20.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Replenishment > Replenishment templates
- Menu item: WHSReplenishmentTemplates
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment-over-location-capacity; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-step-codes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Replenish locations on demand during wave processing.

#### Replenish locations on demand during wave processing in Dynamics 365 Supply Chain Management (60.20.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Replenishment > Replenishment templates
- Menu item: WHSReplenishmentTemplates
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/immediate-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/replenishment-over-location-capacity; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-min-max-replenishment-process; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-step-codes; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/zone-threshold-replenishment

Configure demand-based (wave) replenishment by setting the replenishment type to wave demand so replenishment work is created automatically when a wave has insufficient pick-location inventory. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.20.050.200.100.100` Create a replenishment template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.050.200.100.200` Add template lines and strategy — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.050.200.100.300` Select products for the template — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

## Adjust inventory levels (60.20.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.3.3 Track product availability
- Functional area: Business process catalog > Inventory to deliver

Inventory adjustments in Dynamics 365 finance and operations apps allow users to correct inventory balances due to damage, loss, overages, or other discrepancies. Adjustments are posted via inventory journals and can be tracked for audit and compliance.

### Use adjustment journals to adjust inventory levels in Dynamics 365 Supply Chain Management (60.20.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Item management

Adjustment journals in Dynamics 365 finance and operations apps are used to manually increase or decrease inventory quantities for reasons such as corrections, returns, or write-offs. They provide audit trails and support financial reconciliation.

#### Use adjustment journals to adjust inventory levels in Dynamics 365 Supply Chain Management (60.20.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Item management

Use adjustment journals to adjust inventory levels in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.060.100.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.100.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.100.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.100.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use counting journals to adjust inventory levels in Dynamics 365 Supply Chain Management (60.20.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Item counting > Counting
- Menu item: InventJournalTableCount
- Functional area: Functional areas > Operations > Item management

Counting journals in Dynamics 365 finance and operations apps record inventory counts and reconcile differences, updating inventory levels based on physical counts or cycle counts.

#### Use counting journals to adjust inventory levels in Dynamics 365 Supply Chain Management (60.20.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Item counting > Counting
- Menu item: InventJournalTableCount
- Functional area: Functional areas > Operations > Item management

Use counting journals to adjust inventory levels in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.060.200.100.100` Create a counting journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.200.100.200` Add lines to the counting journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.200.100.300` Validate the counting journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.200.100.400` Post the counting journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Integration with third party system to adjust and maintain inventory levels in Dynamics 365 Supply Chain Management (60.20.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Dynamics 365 finance and operations apps can integrate with third-party systems (e.g., vendor managed inventory, mobile apps) to synchronize inventory adjustments, automate updates, and maintain accurate records.

#### Configure inventory Visibility integration parameters in Dynamics 365 Supply Chain Management (60.20.060.300.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory Visibility integration parameters
- Menu item: &mi=Display:InventoryServiceParameters
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Inventory management > Setup > Inventory Visibility integration parameters for the parent scenario.

Test cases:

- `60.20.060.300.020.100` View Inventory Visibility integration parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.300.020.200` Update Inventory Visibility integration parameters — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.300.020.300` Get Inventory Visibility endpoint — Test type: Named action. Starts from the Dynamics 365 home page; each step is one click.

#### Integration with third party system to adjust and maintain inventory levels in Dynamics 365 Supply Chain Management (60.20.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Integration with third party system to adjust and maintain inventory levels in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.060.300.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.300.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.300.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.300.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use movement journals to adjust inventory levels in Dynamics 365 Supply Chain Management (60.20.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Movement journals in Dynamics 365 finance and operations apps record inventory transfers between locations, bins, or warehouses, without changing overall inventory value.

#### Use movement journals to adjust inventory levels in Dynamics 365 Supply Chain Management (60.20.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use movement journals to adjust inventory levels in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.060.400.100.100` Create a movement journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.400.100.200` Add lines to the movement journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.400.100.300` Validate the movement journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.400.100.400` Post the movement journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use movement journals to adjust inventory levels in Dynamics 365 Business Central (60.20.060.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Enter lot and/or item information to move items from one location to another

### Adjust the Product shelf life for inventory in Dynamics 365 Supply Chain Management (60.20.060.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Dynamics 365 finance and operations apps allows tracking and adjusting product shelf life, including batch expiration dates, to manage aged or expiring inventory and ensure compliance.

#### Adjust the Product shelf life for inventory in Dynamics 365 Supply Chain Management (60.20.060.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Adjust the Product shelf life for inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.060.500.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.500.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.500.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.500.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Adjust the Product shelf life for inventory in Dynamics 365 Business Central (60.20.060.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Expiration date on the lot can be manually adjusted, as long as the lot has not been consumed.

### Scrap inventory in Dynamics 365 Supply Chain Management (60.20.060.600)

- Work item type: Scenario
- Status: 65 - Deprecated (final)
- Products: Supply Chain Management
- Alt. sequence: 60.20.070.300
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Scrapping inventory in Dynamics 365 finance and operations apps involves using adjustment journals to remove unusable or damaged items from inventory, with financial impact and audit trail.

### Scrap inventory in Dynamics 365 Business Central (60.20.060.601)

- Work item type: Scenario
- Status: 65 - Deprecated (final)
- Products: Business Central
- Alt. sequence: 60.20.070.301
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

On Prod Order, Setup Scrap processing to automatically post scrap when BOM is consumed.  Allows for better tracking of inventory

### Account for shrinkages in the warehouse in Dynamics 365 Supply Chain Management (60.20.060.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Item management

Shrinkage is accounted for in Dynamics 365 finance and operations apps through adjustment or counting journals, recording losses due to theft, damage, or unrecorded usage.

#### Account for shrinkages in the warehouse in Dynamics 365 Supply Chain Management (60.20.060.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Item management

Account for shrinkages in the warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.060.700.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.700.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.700.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.700.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Account for shrinkages in the warehouse in Dynamics 365 Business Central (60.20.060.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Setting up shrinking calculation on BOMS allows user to anticipate shrinkage in the build, and account for it during consumption.

### Account for sales samples removed from inventory in Dynamics 365 Supply Chain Management (60.20.060.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Sales samples can be removed from inventory in Dynamics 365 finance and operations apps using adjustment journals, with appropriate reason codes and financial tracking.

#### Account for sales samples removed from inventory in Dynamics 365 Supply Chain Management (60.20.060.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Account for sales samples removed from inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.060.800.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.800.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.800.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.060.800.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Account for sales samples removed from inventory in Dynamics 365 Business Central (60.20.060.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

Allow sales team to remove samples, adjust inventory using Inventory journal, reason "Samples"

## Scrap inventory (60.20.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Inventory to deliver

In base Dynamics 365 Finance & Operations, scrapping defective inventory is performed using an inventory adjustment journal. Warehouse staff identify items that are damaged, expired, or otherwise unfit for use. They create an inventory journal entry, select the relevant items and quantities, and specify a reason code (such as "scrap" or "defective"). Posting the journal reduces on-hand inventory and updates financial records, ensuring accurate stock and cost accounting. The process may include capturing supporting notes, attaching documentation, and, if configured, triggering workflow approvals for audit purposes.

### Scrap expired inventory using journals in Dynamics 365 Supply Chain Management (60.20.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

In base Dynamics 365 finance and operations apps, scrapping expired inventory is handled through inventory adjustment journals. Warehouse or inventory managers periodically review stock for expiration, identify expired items, and create an inventory adjustment journal. They select the expired items, enter the quantities to be scrapped, and use a reason code such as "expired." Posting the journal reduces the on-hand inventory and updates financial records accordingly. This process is straightforward, does not require quality orders, and can be supported by standard reporting and optional workflow approvals.

#### Scrap expired inventory using journals in Dynamics 365 Supply Chain Management (60.20.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Set up and use scrapping expired inventory with a movement/adjustment journal in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.20.070.100.100.100` Create a inventory scrap journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.100.100.200` View a inventory scrap journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.100.100.300` Update a inventory scrap journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.100.100.400` Delete a inventory scrap journal — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Scrap expired inventory using journals in Dynamics 365 Business Central (60.20.070.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Post scrap entries through QA journal to reconcile inventory.  This provides a true measure of inventory consumption and usage, which aids in cost accounting and inventory yields analysis.

### Scrap inventory that failed a quality test from a quality order in Dynamics 365 Supply Chain Management (60.20.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

In base Dynamics 365 finance and operations apps, when inventory fails a quality test, the process typically starts with a quality order. Items are placed in a quality inspection status, and if they fail, the system can trigger a scrap action directly from the quality order. This may involve moving the failed items to a quarantine or scrap location and posting an inventory adjustment to remove them from available stock. The process can be automated with workflows, and quality order results are tracked for compliance and reporting.

#### Scrap inventory that failed a quality test from a quality order in Dynamics 365 Supply Chain Management (60.20.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use scrapping failed inventory directly from a quality order in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.20.070.200.100.100` Create a quality order scrap — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.200.100.200` View a quality order scrap — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.200.100.300` Update a quality order scrap — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.200.100.400` Delete a quality order scrap — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure defect type in Dynamics 365 Finance (60.20.070.200.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Acceptance sampling > Defect types
- Menu item: QMSAQLDefectType
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured Defect types surface to create and configure defect type in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.20.070.200.610.100` Create defect type — Prerequisite: open the cached Defect types page and perform one profile-supported objective: Create defect type. Do not infer continuation beyond captured controls.
- `60.20.070.200.610.200` View defect type — Prerequisite: open the cached Defect types page and perform one profile-supported objective: View defect type. Do not infer continuation beyond captured controls.
- `60.20.070.200.610.300` Delete defect type — Prerequisite: open the cached Defect types page and perform one profile-supported objective: Delete defect type. Do not infer continuation beyond captured controls.

#### Create and configure calibration label layout in Dynamics 365 Finance (60.20.070.200.620)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Calibration label layout
- Menu item: QMSInventCalibrationLabelLayout
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured Calibration label layout surface to create and configure calibration label layout in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.20.070.200.620.100` Create calibration label layout — Prerequisite: open the cached Calibration label layout page and perform one profile-supported objective: Create calibration label layout. Do not infer continuation beyond captured controls.
- `60.20.070.200.620.200` View calibration label layout — Prerequisite: open the cached Calibration label layout page and perform one profile-supported objective: View calibration label layout. Do not infer continuation beyond captured controls.
- `60.20.070.200.620.300` Insert at end of text — Prerequisite: open the cached Calibration label layout page and perform one profile-supported objective: Insert at end of text. Do not infer continuation beyond captured controls.
- `60.20.070.200.620.400` Delete calibration label layout — Prerequisite: open the cached Calibration label layout page and perform one profile-supported objective: Delete calibration label layout. Do not infer continuation beyond captured controls.

#### Create and configure calibration procedure in Dynamics 365 Finance (60.20.070.200.630)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Calibration procedures
- Menu item: QMSInventCalibrationProcedure
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured Calibration procedures surface to create and configure calibration procedure in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.20.070.200.630.100` Create calibration procedure — Prerequisite: open the cached Calibration procedures page and perform one profile-supported objective: Create calibration procedure. Do not infer continuation beyond captured controls.
- `60.20.070.200.630.200` View calibration procedure — Prerequisite: open the cached Calibration procedures page and perform one profile-supported objective: View calibration procedure. Do not infer continuation beyond captured controls.
- `60.20.070.200.630.300` Delete calibration procedure — Prerequisite: open the cached Calibration procedures page and perform one profile-supported objective: Delete calibration procedure. Do not infer continuation beyond captured controls.

#### Create and configure flexible sampling activity change level reason in Dynamics 365 Finance (60.20.070.200.640)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Flexible sampling activity change level reasons
- Menu item: QMSFlexSamplingChangeLevelReasonCode
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured Flexible sampling activity change level reasons surface to create and configure flexible sampling activity change level reason in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.20.070.200.640.100` Create flexible sampling activity change level reason — Prerequisite: open the cached Flexible sampling activity change level reasons page and perform one profile-supported objective: Create flexible sampling activity change level reason. Do not infer continuation beyond captured controls.
- `60.20.070.200.640.200` View flexible sampling activity change level reason — Prerequisite: open the cached Flexible sampling activity change level reasons page and perform one profile-supported objective: View flexible sampling activity change level reason. Do not infer continuation beyond captured controls.
- `60.20.070.200.640.300` Delete flexible sampling activity change level reason — Prerequisite: open the cached Flexible sampling activity change level reasons page and perform one profile-supported objective: Delete flexible sampling activity change level reason. Do not infer continuation beyond captured controls.

#### Create and configure measuring device in Dynamics 365 Finance (60.20.070.200.650)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Measuring devices
- Menu item: QMSScalesDevice
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured Measuring devices surface to create and configure measuring device in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.20.070.200.650.100` Create measuring device — Prerequisite: open the cached Measuring devices page and perform one profile-supported objective: Create measuring device. Do not infer continuation beyond captured controls.
- `60.20.070.200.650.200` View measuring device — Prerequisite: open the cached Measuring devices page and perform one profile-supported objective: View measuring device. Do not infer continuation beyond captured controls.
- `60.20.070.200.650.300` Delete measuring device — Prerequisite: open the cached Measuring devices page and perform one profile-supported objective: Delete measuring device. Do not infer continuation beyond captured controls.

#### Create and configure test instrument tag in Dynamics 365 Finance (60.20.070.200.660)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Test instrument tags
- Menu item: QMSInventTestInstrumentTag
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured Test instrument tags surface to create and configure test instrument tag in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.20.070.200.660.100` Create test instrument tag — Prerequisite: open the cached Test instrument tags page and perform one profile-supported objective: Create test instrument tag. Do not infer continuation beyond captured controls.
- `60.20.070.200.660.200` View test instrument tag — Prerequisite: open the cached Test instrument tags page and perform one profile-supported objective: View test instrument tag. Do not infer continuation beyond captured controls.
- `60.20.070.200.660.300` Calibrate instrument — Prerequisite: open the cached Test instrument tags page and perform one profile-supported objective: Calibrate instrument. Do not infer continuation beyond captured controls.
- `60.20.070.200.660.400` Override usage data — Prerequisite: open the cached Test instrument tags page and perform one profile-supported objective: Override usage data. Do not infer continuation beyond captured controls.
- `60.20.070.200.660.500` Out of service — Prerequisite: open the cached Test instrument tags page and perform one profile-supported objective: Out of service. Do not infer continuation beyond captured controls.

### Scrap inventory that failed a quality test from a quality order in Dynamics 365 Business Central (60.20.070.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

On Quality Setup, choose option to 'scrap' for failed testing, to account for lack of consumption

### Scrap inventory in Dynamics 365 Supply Chain Management (60.20.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Scrapping inventory in Dynamics 365 finance and operations apps involves using adjustment journals to remove unusable or damaged items from inventory, with financial impact and audit trail.

#### Scrap inventory in Dynamics 365 Supply Chain Management (60.20.070.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Inventory adjustment
- Menu item: InventJournalTableInvent
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Scrap inventory in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.20.070.300.100.100` Create a inventory journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.300.100.200` Add lines to the inventory journal — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.300.100.300` Validate the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.20.070.300.100.400` Post the inventory journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure vendor charges group in Dynamics 365 Finance (60.20.070.300.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Accounts payable > Charges setup > Vendor charges group
- Menu item: MarkupGroup_Vend
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Vendor charges group setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `60.20.070.300.110.100` Create vendor charges group — Perform the profile-supported operation "Create vendor charges group" for Vendor charges group from the cached MarkupGroup_Vend surface; do not infer continuation beyond captured controls.
- `60.20.070.300.110.200` View vendor charges group — Perform the profile-supported operation "View vendor charges group" for Vendor charges group from the cached MarkupGroup_Vend surface; do not infer continuation beyond captured controls.
- `60.20.070.300.110.300` Delete vendor charges group — Perform the profile-supported operation "Delete vendor charges group" for Vendor charges group from the cached MarkupGroup_Vend surface; do not infer continuation beyond captured controls.

#### Create and configure cAPA source in Dynamics 365 Supply Chain Management (60.20.070.300.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA sources
- Menu item: QMSCAPASourceCode
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached CAPA sources setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `60.20.070.300.120.100` View cAPA source — Perform the profile-supported operation "View cAPA source" for CAPA sources from the cached QMSCAPASourceCode surface; do not infer continuation beyond captured controls.
- `60.20.070.300.120.200` Open in Microsoft Office — Perform the profile-supported operation "Open in Microsoft Office" for CAPA sources from the cached QMSCAPASourceCode surface; do not infer continuation beyond captured controls.

#### Create and configure cAPA type in Dynamics 365 Supply Chain Management (60.20.070.300.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA types
- Menu item: QMSCAPAType
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached CAPA types setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `60.20.070.300.130.100` View cAPA type — Perform the profile-supported operation "View cAPA type" for CAPA types from the cached QMSCAPAType surface; do not infer continuation beyond captured controls.
- `60.20.070.300.130.200` Open in Microsoft Office — Perform the profile-supported operation "Open in Microsoft Office" for CAPA types from the cached QMSCAPAType surface; do not infer continuation beyond captured controls.

#### Create and configure inventory aisle in Dynamics 365 Supply Chain Management (60.20.070.300.140)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory breakdown > Inventory aisles
- Menu item: WMSAisle
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Inventory aisles setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `60.20.070.300.140.100` Create inventory aisle — Perform the profile-supported operation "Create inventory aisle" for Inventory aisles from the cached WMSAisle surface; do not infer continuation beyond captured controls.
- `60.20.070.300.140.200` Inventory locations — Perform the profile-supported operation "Inventory locations" for Inventory aisles from the cached WMSAisle surface; do not infer continuation beyond captured controls.
- `60.20.070.300.140.300` Copy aisle — Perform the profile-supported operation "Copy aisle" for Inventory aisles from the cached WMSAisle surface; do not infer continuation beyond captured controls.
- `60.20.070.300.140.400` Delete inventory aisle — Perform the profile-supported operation "Delete inventory aisle" for Inventory aisles from the cached WMSAisle surface; do not infer continuation beyond captured controls.

#### Create and configure charges code in Dynamics 365 Supply Chain Management (60.20.070.300.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management>Setup>Charges>Charges codes
- Menu item: MarkupTable
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Charges codes setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `60.20.070.300.150.100` Create charges code — Perform the profile-supported operation "Create charges code" for Charges codes from the cached MarkupTable surface; do not infer continuation beyond captured controls.
- `60.20.070.300.150.200` View charges code — Perform the profile-supported operation "View charges code" for Charges codes from the cached MarkupTable surface; do not infer continuation beyond captured controls.
- `60.20.070.300.150.300` Translations — Perform the profile-supported operation "Translations" for Charges codes from the cached MarkupTable surface; do not infer continuation beyond captured controls.
- `60.20.070.300.150.400` External codes — Perform the profile-supported operation "External codes" for Charges codes from the cached MarkupTable surface; do not infer continuation beyond captured controls.
- `60.20.070.300.150.500` Delete charges code — Perform the profile-supported operation "Delete charges code" for Charges codes from the cached MarkupTable surface; do not infer continuation beyond captured controls.

#### Create and configure inventory owner in Dynamics 365 Supply Chain Management (60.20.070.300.160)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management>Setup>Dimensions>Inventory owners
- Menu item: InventOwner
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Use the cached Inventory owners setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `60.20.070.300.160.100` View inventory owner — Perform the profile-supported operation "View inventory owner" for Inventory owners from the cached InventOwner surface; do not infer continuation beyond captured controls.
- `60.20.070.300.160.200` Attachments — Perform the profile-supported operation "Attachments" for Inventory owners from the cached InventOwner surface; do not infer continuation beyond captured controls.
- `60.20.070.300.160.300` Open in Microsoft Office — Perform the profile-supported operation "Open in Microsoft Office" for Inventory owners from the cached InventOwner surface; do not infer continuation beyond captured controls.

### Scrap inventory in Dynamics 365 Business Central (60.20.070.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

On Prod Order, Setup Scrap processing to automatically post scrap when BOM is consumed.  Allows for better tracking of inventory
