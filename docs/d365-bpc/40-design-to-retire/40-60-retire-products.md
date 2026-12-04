# Retire products (40.60.000.000)

End-to-end process: **Design to retire** (40.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1 Govern and manage product/service development program
- Functional area: Business process catalog > Design to retire

Retiring products refers to the process of removing products from active use, sale, or inventory. In Dynamics 365 finance and operations apps, this would typically involve changing product lifecycle states, deactivating items, and managing inventory disposition


## Assess product portfolio (40.60.100.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1.2.3 Retire outdated products/services
- Functional area: Business process catalog > Design to retire

This process in Dynamics 365 finance and operations apps involves reviewing the current product catalog to evaluate product performance, sales trends, and lifecycle status, using analytics and reporting tools to identify candidates for retirement or rationalization.

### Analyze product performance with Power BI (40.60.100.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Functional area: Functional areas > Operations > Item management

This scenario involves leveraging Power BI to visualize and analyze product sales, inventory, and profitability data sourced from Dynamics 365 finance and operations apps, enabling data-driven decisions about product lifecycle and retirement.

### Use Dynamics 365 Customer Insights to assess product portfolio (40.60.100.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Functional area: Functional areas > Operations > Item management

### Use Business Performance Planning to asses product portfolio in Dynamics 365 Supply Chain Management (40.60.100.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management

This scenario refers to using Dynamics 365 finance and operations apps’s business performance planning features to evaluate the product portfolio, including forecasting, demand planning, and profitability analysis to inform product retirement decisions.

## Plan product retirement (40.60.200.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1.2.3 Retire outdated products/services
- Functional area: Business process catalog > Design to retire

This process covers defining the strategy and timeline for retiring a product in Dynamics 365 finance and operations apps, including setting lifecycle states, communicating changes, and coordinating with planning, sales, and inventory teams to ensure a controlled phase-out.

### Plan product retirement with Azure DevOps (40.60.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

This scenario involves using Azure DevOps for project management, task tracking, and workflow automation related to product retirement, integrating with Dynamics 365 finance and operations apps for status updates and documentation.

### Plan product retirement with Microsoft Project (40.60.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

This scenario would use Microsoft 365 tools (such as Teams, SharePoint, or Planner) for collaboration, documentation, and communication during product retirement planning, possibly linking with Dynamics 365 finance and operations apps.

### Plan product retirement with Microsoft 365 (40.60.200.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

This scenario would use Microsoft 365 tools (such as Teams, SharePoint, or Planner) for collaboration, documentation, and communication during product retirement planning, possibly linking with Dynamics 365 finance and operations apps.

### Plan product retirement with projects in Dynamics 365 Project Operations (40.60.200.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

This scenario involves managing product retirement as a formal project within Dynamics 365 Project Operations, including budgeting, resource management, and timeline tracking, with direct integration to Dynamics 365 finance and operations apps.

#### Plan product retirement with a project (40.60.200.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Projects > All projects
- Menu item: ProjProjectsListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/post-project-invoice-payment-slip; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-02-customer-debit-note-project-sales-2016-11; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00011-03-customer-credit-note-project-sales; https://learn.microsoft.com/dynamics365/supply-chain/asset-management/integration-to-project-management-and-accounting/customer-billing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order

System process for plan product retirement with a project, grounded in the ProjProjectsListPage form.

Test cases:

- `40.60.200.400.100.100` Create a product retirement project — Test case: create a product retirement project.
- `40.60.200.400.100.200` Plan retirement activities — Test case: plan retirement activities.

## Plan product transitions (40.60.300.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 2.1.2.3 Retire outdated products/services
- Functional area: Business process catalog > Design to retire

This process covers defining the strategy and timeline for retiring a product in Dynamics 365 finance and operations apps, including setting lifecycle states, communicating changes, and coordinating with planning, sales, and inventory teams to ensure a controlled phase-out.

### End pricing agreements in Dynamics 365 Supply Chain Management (40.60.300.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

#### End pricing agreements (40.60.300.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Prices and discounts > Trade agreement journals
- Menu item: PriceDiscAdmTable_Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

System process for end pricing agreements, grounded in the PriceDiscAdmTable_Sales form.

Test cases:

- `40.60.300.100.100.100` Create and configure the record — Test case: create and configure the record.
- `40.60.300.100.100.200` Use Lines — Test case: use lines.
- `40.60.300.100.100.300` Use Post — Test case: use post.
- `40.60.300.100.100.400` Delete the record — Test case: delete the record.

### End pricing agreements in Dynamics 365 Sales (40.60.300.125)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

### End pricing agreements in Dynamics 365 Business Central (40.60.300.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales strategy > Sales pricing and rebates

### End approved customer list entries in Dynamics 365 Supply Chain Management (40.60.300.170)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing quality

### Remove product from marketing materials (40.60.300.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

### Remove products from catalogs in Dynamics 365 Commerce (40.60.300.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Operations > Item management

#### Remove products from catalogs (40.60.300.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Catalogs and assortments > All catalogs
- Menu item: RetailCatalogs
- Functional area: Functional areas > Operations > Item management

System process for remove products from catalogs, grounded in the RetailCatalogs form.

Test cases:

- `40.60.300.300.100.100` Remove products from the catalog — Test case: remove products from the catalog.

### Communicate about product retirement with Microsoft 365 (40.60.300.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management

### Use Dynamics 365 Customer Insights to communicate about product retirement (40.60.300.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Functional area: Functional areas > Operations > Item management

## Dispose of obsolete inventory (40.60.400.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 2.1.2.3 Retire outdated products/services
- Functional area: Business process catalog > Design to retire

This process refers to identifying, recording, and removing obsolete, damaged, or expired inventory in Dynamics 365 finance and operations apps, using inventory adjustments, write-offs, or sales, and updating financial and inventory records accordingly.

### Remove damaged inventory in Dynamics 365 Supply Chain Management (40.60.400.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

This scenario involves using Dynamics 365 finance and operations apps to identify, record, and remove damaged inventory items from stock, updating inventory balances and financial records accordingly.

#### Remove damaged inventory (40.60.400.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

System process for remove damaged inventory, grounded in the InventJournalMovement form.

Test cases:

- `40.60.400.100.100.100` Create and configure the record — Test case: create and configure the record.

### Remove expired inventory in Dynamics 365 Supply Chain Management (40.60.400.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

This scenario refers to tracking inventory expiration dates in Dynamics 365 finance and operations apps and removing expired items from stock, ensuring compliance and accurate inventory valuation.

#### Remove expired inventory (40.60.400.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

System process for remove expired inventory, grounded in the InventJournalMovement form.

Test cases:

- `40.60.400.200.100.100` Create and configure the record — Test case: create and configure the record.

### Remove sales samples from inventory in Dynamics 365 Supply Chain Management (40.60.400.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

This scenario covers the process of removing sales samples from inventory in Dynamics 365 finance and operations apps, ensuring samples are not counted as sellable stock and are properly accounted for.

#### Remove sales samples from inventory (40.60.400.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

System process for remove sales samples from inventory, grounded in the InventJournalMovement form.

Test cases:

- `40.60.400.300.100.100` Create and configure the record — Test case: create and configure the record.

### Scrap or sell obsolete inventory in Dynamics 365 Supply Chain Management (40.60.400.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

This scenario involves identifying obsolete inventory in Dynamics 365 finance and operations apps and either scrapping it (removing from inventory and writing off) or selling it (processing as a sale or transfer), with appropriate financial and inventory updates.

#### Scrap or sell obsolete inventory (40.60.400.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Movement
- Menu item: InventJournalMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-other-modules-like-sales-invoices; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-journals; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/initialize-stock-levels-warehouse

System process for scrap or sell obsolete inventory, grounded in the InventJournalMovement form.

Test cases:

- `40.60.400.400.100.100` Create and configure the record — Test case: create and configure the record.

## End product sales (40.60.500.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- APQC: 2.1.2.3 Retire outdated products/services
- Functional area: Business process catalog > Design to retire

This process involves configuring Dynamics 365 finance and operations apps to restrict or block sales, purchasing, and inventory transactions for retired products, ensuring they are no longer available for new business processes and removing associated demand from planning.

### Remove associated demand for item in Dynamics 365 Supply Chain Management (40.60.500.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

This scenario refers to removing or canceling any open demand (planned orders, forecasts, requisitions) for a retired item in Dynamics 365 finance and operations apps, ensuring no further replenishment or planning occurs.

#### Remove associated demand for item (40.60.500.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

System process for remove associated demand for item, grounded in the InventUpdateBlockedItem form.

Test cases:

- `40.60.500.100.100.100` Create and configure the record — Test case: create and configure the record.
- `40.60.500.100.100.200` Delete the record — Test case: delete the record.

### Restrict item from use in planning in Dynamics 365 Supply Chain Management (40.60.500.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

This scenario involves configuring Dynamics 365 finance and operations apps to prevent obsolete or retired items from being included in planning processes such as master planning, demand forecasting, or production scheduling.

#### Restrict item from use in planning (40.60.500.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

System process for restrict item from use in planning, grounded in the InventUpdateBlockedItem form.

Test cases:

- `40.60.500.200.100.100` Create and configure the record — Test case: create and configure the record.
- `40.60.500.200.100.200` Delete the record — Test case: delete the record.

### Restrict item from use in sales, purchasing, and inventory in Dynamics 365 Supply Chain Management (40.60.500.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

This scenario refers to setting up Dynamics 365 finance and operations apps to block retired items from being used in sales orders, purchase orders, or inventory transactions, ensuring they are not available for new business processes.

#### Restrict item from use in sales, purchasing, and inventory (40.60.500.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

System process for restrict item from use in sales, purchasing, and inventory, grounded in the InventUpdateBlockedItem form.

Test cases:

- `40.60.500.300.100.100` Create and configure the record — Test case: create and configure the record.
- `40.60.500.300.100.200` Delete the record — Test case: delete the record.

### Prevent transactions for a product in Dynamics 365 Supply Chain Management (40.60.500.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

This scenario means configuring Dynamics 365 finance and operations apps to fully prevent any transactions (sales, purchase, inventory movement) for a retired product, ensuring it cannot be processed in the system.

#### Prevent transactions for a product (40.60.500.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Items blocked for inventory updates
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

System process for prevent transactions for a product, grounded in the InventUpdateBlockedItem form.

Test cases:

- `40.60.500.400.100.100` Create and configure the record — Test case: create and configure the record.
- `40.60.500.400.100.200` Delete the record — Test case: delete the record.

### Prevent transactions for a product in Dynamics 365 Commerce (40.60.500.425)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Commerce
- Menu path: Inventory management > Periodic tasks > Item blocking
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

#### Prevent transactions for a product (40.60.500.425.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Commerce
- Menu path: Inventory management > Periodic tasks > Item blocking
- Menu item: InventUpdateBlockedItem
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/upgrade-migration-warehouse-management-processes

System process for prevent transactions for a product, grounded in the InventUpdateBlockedItem form.

Test cases:

- `40.60.500.425.100.100` Block an item from transactions — Test case: block an item from transactions.
