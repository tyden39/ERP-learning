# Analyze warehouse operations (60.80.000.000)

End-to-end process: **Inventory to deliver** (60.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4 Manage logistics and warehousing
- Functional area: Business process catalog > Inventory to deliver

Analyzing warehouse operations in Dynamics 365 finance and operations apps includes reporting and analytics on inventory levels, movement, picking/put-away performance, cycle count accuracy, order fulfillment, and warehouse productivity. It leverages embedded Power BI, configurable dashboards, and supports custom KPIs.


## Define warehouse management KPIs (60.80.100.000)

- Work item type: Process
- Status: 65 - Deprecated (final)
- Products: Supply Chain Management
- APQC: 4.4.1.6 Define key performance measures
- Alt. sequence: 60.10.050.000
- Functional area: Business process catalog > Inventory to deliver

In base Dynamics 365 finance and operations apps, users can define warehouse management KPIs (Key Performance Indicators) such as inventory accuracy, order picking accuracy, put-away efficiency, and cycle count compliance. These KPIs are typically configured using Power BI, embedded analytics, or custom reports, leveraging transactional data from warehouse operations.

### Define key performance indicators for warehouse operations in Dynamics 365 Supply Chain Management (60.80.100.100)

- Work item type: Scenario
- Status: 65 - Deprecated (final)
- Products: Supply Chain Management
- Alt. sequence: 60.10.050.100
- Functional area: Functional areas > Operations > Item management

Key Performance Indicators (KPIs) in Dynamics 365 Supply Chain Management for warehouse operations help track efficiency and effectiveness. Examples include order fill rate, on-time shipments, order fulfillment timeliness, picks per hour, inventory turnover, and inventory accuracy. These metrics provide insights into inventory performance, demand management, and overall operational efficiency.

## Measure warehouse performance (60.80.200.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.1.6 Define key performance measures
- Functional area: Business process catalog > Inventory to deliver

Dynamics 365 finance and operations apps provides tools to measure warehouse performance, including standard and custom reports on picking rates, put-away times, inventory movements, and worker productivity. These can be visualized through dashboards or exported for further analysis.

### Analyze on time and in full delivery in Dynamics 365 Supply Chain Management (60.80.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Sales and marketing > Inquiries and reports > On time in full
- Menu item: OTIFWorkspace
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

In Dynamics 365 Supply Chain Management, analyzing on-time and in-full (OTIF) delivery is crucial for assessing vendor performance and overall supply chain efficiency. This involves evaluating the percentage of purchase orders that are delivered on time and in full, and identifying potential risks associated with late or incomplete deliveries. The system provides tools and workspaces to monitor these metrics and take corrective actions.

#### Analyze on time and in full delivery in Dynamics 365 Supply Chain Management (60.80.200.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Sales and marketing > Inquiries and reports > On time in full
- Menu item: OTIFWorkspace
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

Use analyzing on-time-in-full delivery performance in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.200.100.100.100` Open and review OTIF analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.100.100.200` Filter OTIF analysis for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.100.100.300` Export or act on OTIF analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create vendor performance scorecards in Dynamics 365 Supply Chain Management (60.80.200.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor information
- Menu item: VendVendorProfileManagementWorkspace
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

To create vendor performance scorecards in Dynamics 365 Supply Chain Management, you need to configure vendor evaluation criteria groups and criteria, assign them to procurement categories and vendors, and then manually rate vendors based on these criteria.

#### Create vendor performance scorecards in Dynamics 365 Supply Chain Management (60.80.200.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Vendors > Vendor information
- Menu item: VendVendorProfileManagementWorkspace
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces

Use vendor performance scorecards in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.200.200.100.100` Open and review vendor scorecard — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.200.100.200` Filter vendor scorecard for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.200.100.300` Export or act on vendor scorecard — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Review warehouse capacity in Dynamics 365 Supply Chain Management (60.80.200.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inquiries and reports > Capacity
- Menu item: WHSCapacityWorkspace
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Dynamics 365 Supply Chain Management offers robust features for managing warehouse capacity, including location stocking limits, workload capacity setups, and cycle counting. These tools help businesses optimize storage space, track inventory, and ensure efficient warehouse operations.

#### Configure space utilization in Dynamics 365 Supply Chain Management (60.80.200.300.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup >  Warehouse monitoring > Space utilization
- Menu item: &mi=Display:WMSSpaceUtilSetup
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/schedule-load-utilization

Configure and maintain Inventory management > Setup >  Warehouse monitoring > Space utilization for the parent scenario.

Test cases:

- `60.80.200.300.030.100` Create space utilization setup — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.030.200` View space utilization setup — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.030.300` Update space utilization setup — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.030.400` Delete space utilization setup — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure workload capacity in Dynamics 365 Supply Chain Management (60.80.200.300.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup >  Warehouse monitoring > Workload capacity
- Menu item: &mi=Display:WMSWorkloadCapacity
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/schedule-workload-capacity

Configure and maintain Inventory management > Setup >  Warehouse monitoring > Workload capacity for the parent scenario.

Test cases:

- `60.80.200.300.040.100` Create workload capacity setup — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.040.200` View workload capacity setup — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.040.300` Update workload capacity setup — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.040.400` Delete workload capacity setup — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Review warehouse capacity in Dynamics 365 Supply Chain Management (60.80.200.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inquiries and reports > Capacity
- Menu item: WHSCapacityWorkspace
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use reviewing warehouse capacity utilization in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.200.300.100.100` Open and review warehouse capacity review — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.100.200` Filter warehouse capacity review for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.300.100.300` Export or act on warehouse capacity review — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Review worker efficiency in Dynamics 365 Supply Chain Management (60.80.200.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inquiries and reports > Work user performance
- Menu item: WHSWorkUserPerformance
- Functional area: Functional areas > Human resources > Human resources

Dynamics 365 Supply Chain Management enhances worker efficiency through features like optimized mobile app layouts for warehouse workers, automated time and attendance tracking, and labor standards for defining work completion times. These capabilities streamline operations, improve accuracy, and reduce manual effort, ultimately boosting productivity and profitability.

#### Configure labor standards in Dynamics 365 Supply Chain Management (60.80.200.400.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Labor standards
- Menu item: &mi=Display:WHSLaborStandards
- Functional area: Functional areas > Human resources > Human resources
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Configure and maintain Warehouse management > Setup > Labor standards for the parent scenario.

Test cases:

- `60.80.200.400.020.100` Create labor standard — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.400.020.200` View labor standard — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.400.020.300` Update labor standard — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.400.020.400` Delete labor standard — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.400.020.500` Select items for a labor standard — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.400.020.600` Select locations for a labor standard — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.

#### Review worker efficiency in Dynamics 365 Supply Chain Management (60.80.200.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Inquiries and reports > Work user performance
- Menu item: WHSWorkUserPerformance
- Functional area: Functional areas > Human resources > Human resources

Use reviewing warehouse worker efficiency in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.200.400.100.100` Open and review worker efficiency review — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.400.100.200` Filter worker efficiency review for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.200.400.100.300` Export or act on worker efficiency review — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Review warehouse workload insights using Copilot in Dynamics 365 Supply Chain Management (60.80.200.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > On-hand inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-management-mobile-app-insights
https://learn.microsoft.com/dynamics365/supply-chain/get-started/copilot-summaries-overview

Warehouse supervisors use Copilot in the Warehouse Management mobile app for Dynamics 365 Supply Chain Management to see summaries of current warehouse work and AI-generated workload insights. The insights help supervisors spot backlogs and rebalance work across workers during the shift.

## Analyze inventory levels (60.80.300.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.1.6 Define key performance measures
- Functional area: Business process catalog > Inventory to deliver

Dynamics 365 finance and operations apps offers real-time inventory visibility, allowing users to analyze inventory levels by location, product, batch, or other dimensions. Standard reports and inquiries support stock analysis, reorder point monitoring, and inventory valuation.

### Analyze aged inventory in Dynamics 365 Supply Chain Management (60.80.300.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Cost management > Inquiries and reports > Inventory aging report
- Menu item: InventAging
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

To analyze aged inventory in Dynamics 365 Supply Chain Management, you can utilize the Inventory Aging Report Storage feature, which provides a detailed breakdown of inventory age by various dimensions like item, site, and warehouse. This report helps identify slow-moving or obsolete inventory, allowing you to take corrective actions like markdowns, promotions, or even obsolescence planning.

#### Analyze aged inventory in Dynamics 365 Supply Chain Management (60.80.300.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Cost management > Inquiries and reports > Inventory aging report
- Menu item: InventAging
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use analyzing aged inventory in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.300.100.100.100` Open and review aged inventory analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.100.100.200` Filter aged inventory analysis for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.100.100.300` Export or act on aged inventory analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Analyze expired inventory in Dynamics 365 Supply Chain Management (60.80.300.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Batch expiration
- Menu item: InventBatchExpiration
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

To analyze expired inventory in Dynamics 365 Supply Chain Management, you can utilize reports and functionalities focused on tracking expiration dates and adjusting inventory levels. The "Item Expiration - Quantity" report helps monitor inventory expiring within specific periods. You can also leverage inventory adjustment journals to manage expired stock by adjusting quantities, and explore inventory status blocking for handling expired items.

#### Analyze expired inventory in Dynamics 365 Supply Chain Management (60.80.300.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Batch expiration
- Menu item: InventBatchExpiration
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use analyzing expired or soon-to-expire batches in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.300.200.100.100` Open and review expired inventory analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.200.100.200` Filter expired inventory analysis for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.200.100.300` Export or act on expired inventory analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use the on hand inquiry to view inventory levels in Dynamics 365 Supply Chain Management (60.80.300.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > On-hand list
- Menu item: InventOnhandItem
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/track-running-average-cost-per-inventory-dimension; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-on-hand-list; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/check-availability-stock; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-consignment-replenishment-order

To view inventory levels in Dynamics 365 Supply Chain Management, use the On-hand list inquiry. Navigate to Inventory management > Inquiries and reports > On-hand list, then filter by item number, site, warehouse, or other relevant dimensions to refine your search. The results will display the on-hand quantities for your selected criteria.

#### Use the on hand inquiry to view inventory levels in Dynamics 365 Supply Chain Management (60.80.300.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > On-hand list
- Menu item: InventOnhandItem
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/running-average-cost-price; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/track-running-average-cost-per-inventory-dimension; https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-on-hand-list; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/check-availability-stock; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-consignment-replenishment-order

On the On-hand page, review physical, reserved, available, and ordered inventory quantities by item and dimension. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.300.300.100.100` Open and review on-hand inventory — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.300.100.200` Filter on-hand inventory for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.300.100.300` Export or act on on-hand inventory — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform a product trace to analyze on hand inventory in Dynamics 365 Supply Chain Management (60.80.300.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: InventTrackingDimTracing
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/inventory/trace-items-raw-materials-inventory-production-sales

To perform a product trace for on-hand inventory analysis in Dynamics 365 Supply Chain Management, you can utilize the Inventory On-hand list and the Trace functionality. The Inventory On-hand list allows you to view current inventory levels for specific items and locations. The Trace functionality, available for items with tracking dimensions (like serial or batch numbers), enables you to track the movement of those items through the supply chain.

#### Perform a product trace to analyze on hand inventory in Dynamics 365 Supply Chain Management (60.80.300.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: InventTrackingDimTracing
- Functional area: Functional areas > Operations > Item management > Product information management
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/trace-item-or-raw-material; https://learn.microsoft.com/dynamics365/supply-chain/inventory/trace-items-raw-materials-inventory-production-sales

Use tracing a product/batch through inventory transactions in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.300.400.100.100` Open and review product trace — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.400.100.200` Filter product trace for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.300.400.100.300` Export or act on product trace — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Report on inventory quality (60.80.400.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.4.1.6 Define key performance measures
- Functional area: Business process catalog > Inventory to deliver

Dynamics 365 finance and operations apps can report on inventory quality using quality orders, nonconformance tracking, and quarantine management. Reports can show failed inspections, scrap rates, and quality trends.

### Generate certificates of analysis in Dynamics 365 Supply Chain Management (60.80.400.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Certificate of analysis
- Menu item: InventCertOfAnalysis
- Functional area: Functional areas > Operations > Logistics > Inventory quality

In Dynamics 365 Supply Chain Management, you can generate Certificates of Analysis (COA) for quality orders and customer-specific COAs. These COAs can be generated from various entry points like quality orders, inventory batches, and even linked to sales order packing slips. The system allows for customization of COAs to meet specific customer requirements.

#### Generate certificates of analysis in Dynamics 365 Supply Chain Management (60.80.400.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Certificate of analysis
- Menu item: InventCertOfAnalysis
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use generating certificates of analysis in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.400.100.100.100` Open and review certificate of analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.100.100.200` Filter certificate of analysis for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.100.100.300` Export or act on certificate of analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Generate customer specific certificates of analysis in Dynamics 365 Supply Chain Management (60.80.400.150)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Certificate of analysis
- Menu item: InventCertOfAnalysis
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Generate customer-specific certificates of analysis in Dynamics 365 Supply Chain Management to provide documented quality results tailored to each customer's requirements.

#### Generate customer specific certificates of analysis in Dynamics 365 Supply Chain Management (60.80.400.150.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Certificate of analysis
- Menu item: InventCertOfAnalysis
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use generating customer-specific certificates of analysis in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.400.150.100.100` Open and review customer certificate of analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.150.100.200` Filter customer certificate of analysis for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.150.100.300` Export or act on customer certificate of analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use electronic devices and batch tracking to report on quality test results in Dynamics 365 Supply Chain Management (60.80.400.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Utilizing electronic devices and batch tracking to report on quality test results in Dynamics 365 Supply Chain Management Dynamics 365 Supply Chain Management (SCM) can effectively leverage electronic devices and batch tracking for robust quality control and reporting. This involves integrating devices for data capture, assigning batch numbers to products, conducting quality tests, and then using the system's capabilities to generate detailed reports linked to specific batches.

#### Use electronic devices and batch tracking to report on quality test results in Dynamics 365 Supply Chain Management (60.80.400.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Use capturing quality test results via electronic devices and batch tracking in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.400.200.100.100` Open and review quality test result capture — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.200.100.200` Filter quality test result capture for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.200.100.300` Export or act on quality test result capture — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Print reports about quality orders in Dynamics 365 Supply Chain Management (60.80.400.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Quality management reports
- Menu item: InventQualityOrderReport
- Functional area: Functional areas > Operations > Logistics > Inventory quality

To print reports related to quality orders in Dynamics 365 Supply Chain Management, you'll primarily use the Certificate of Analysis (COA) functionality and potentially customized reports based on quality order data.

#### Print reports about quality orders in Dynamics 365 Supply Chain Management (60.80.400.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Quality management reports
- Menu item: InventQualityOrderReport
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use printing quality order reports in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.400.300.100.100` Open and review quality order report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.300.100.200` Filter quality order report for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.300.100.300` Export or act on quality order report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Print acceptance sampling inspection report in Dynamics 365 Supply Chain Management (60.80.400.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Quality management reports
- Menu item: QMSAcceptanceSamplingReport
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Print an acceptance sampling inspection report in Dynamics 365 Supply Chain Management to document acceptance sampling inspection outcomes.

#### Print acceptance sampling inspection report in Dynamics 365 Supply Chain Management (60.80.400.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Quality management reports
- Menu item: QMSAcceptanceSamplingReport
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use printing the acceptance sampling inspection report in Dynamics 365 Supply Chain Management. Questions to ask include which metrics and exceptions matter most and who reviews them, and how often. Listen for indicators such as service-level targets, aging thresholds, capacity limits, and audit needs.

Test cases:

- `60.80.400.400.100.100` Open and review acceptance sampling report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.400.100.200` Filter acceptance sampling report for analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.80.400.400.100.300` Export or act on acceptance sampling report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
