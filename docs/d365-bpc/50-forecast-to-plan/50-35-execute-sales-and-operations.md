# Execute sales and operations (50.35.000.000)

End-to-end process: **Forecast to plan** (50.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- APQC: 4.1 Plan for and align supply chain resources
- Functional area: Business process catalog > Forecast to plan

In Dynamics 365 finance and operations apps, “Conduct Supply Chain Planning” encompasses demand forecasting, inventory optimization, procurement, and replenishment processes. The system leverages historical data, sales orders, and forecasts to generate supply plans, recommend purchase orders, and maintain optimal stock levels. Advanced planning features include safety stock calculations, lead time management, and automated replenishment triggers, ensuring products are available when needed while minimizing excess inventory.


## Plan procurement (50.35.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.1.2.1 Develop baseline demand forecasts
- Functional area: Business process catalog > Forecast to plan

In Dynamics 365 finance and operations apps, procurement planning is a core supply chain function that ensures timely and cost-effective sourcing of goods and materials. The system enables users to define procurement policies, manage supplier relationships, and automate purchase order creation. Integrated analytics provide visibility into supplier performance, lead times, and cost trends, supporting informed decision-making and efficient replenishment.

### Use planned production orders to plan production in Dynamics 365 Supply Chain Management (50.35.200.810)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Review and firm planned production orders to plan production in Dynamics 365 Supply Chain Management (50.35.200.810.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Use planned production orders to plan production in Dynamics 365 Supply Chain Management".

Test cases:

- `50.35.200.810.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.810.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.810.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.810.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use planned Kanbans to plan production in Dynamics 365 Supply Chain Management (50.35.200.820)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Kanban rules
- Menu item: KanbanRules
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/lean-manufacturing-overview; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/add-kanban-quantity-calculation-policy-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/change-kanban-rules-process-job; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-bom-line-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-fixed-quantity-kanban-rule-manufacturing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-kanban-line-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-minimum-stock-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-multiple-activities; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-new-kanban-rule-duplicating-existing-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-replacement-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-sales-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/material-replenishment-withdrawal-kanban

#### Set up kanban rules to plan production with planned kanbans in Dynamics 365 Supply Chain Management (50.35.200.820.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Kanban rules
- Menu item: KanbanRules
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/lean-manufacturing-overview; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/add-kanban-quantity-calculation-policy-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/change-kanban-rules-process-job; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-bom-line-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-fixed-quantity-kanban-rule-manufacturing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-kanban-line-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-minimum-stock-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-multiple-activities; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-new-kanban-rule-duplicating-existing-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-replacement-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-sales-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/material-replenishment-withdrawal-kanban

On the Kanban rules page, configure the settings that back "Use planned Kanbans to plan production in Dynamics 365 Supply Chain Management".

Test cases:

- `50.35.200.820.100.100` Create a Kanban rules record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.820.100.200` View a Kanban rules record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.820.100.300` Update a Kanban rules record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.820.100.400` Delete a Kanban rules record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Import planned production orders to be firmed in Dynamics 365 Supply Chain Management (50.35.200.830)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Production planning

### Import production forecasts in Dynamics 365 Supply Chain Management (50.35.200.840)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Production planning

### Import production orders in Dynamics 365 Supply Chain Management (50.35.200.850)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Production planning

### Use planned purchase order to plan purchases (50.35.200.910)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned purchase orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Review and firm planned purchase orders to plan purchases in Dynamics 365 Supply Chain Management (50.35.200.910.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned purchase orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Use planned purchase order to plan purchases".

Test cases:

- `50.35.200.910.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.910.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.910.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.910.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use planned purchase order to plan purchases in Dynamics 365 Supply Chain Management (50.35.200.920)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned purchase orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Review and firm planned purchase orders to plan purchases in Dynamics 365 Supply Chain Management (50.35.200.920.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned purchase orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Use planned purchase order to plan purchases in Dynamics 365 Supply Chain Management".

Test cases:

- `50.35.200.920.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.920.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.920.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.200.920.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Import purchase forecasts for procurement planning (50.35.200.930)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Import purchase orders (50.35.200.940)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement

### Import purchase orders into many legal entities in a single import in Dynamics 365 Supply Chain using Avantiico's AMCS Solution (50.35.200.941)

- Work item type: Scenario
- Status: 40 - Published
- Products: Supply Chain Management
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Import purchase orders into many legal entities in a single import from an Excel or CSV file using Avantiico's AMCS Solution.  A single file can have headers and lines for many POs and legal entities, and those can be imported and if desireable also confirmed.

### Import purchase orders from Azure, SFTP, or Sharepoint location automatically in Dynamics 365 Supply Chain using Avantiico's AMCS Solution (50.35.200.942)

- Work item type: Scenario
- Status: 40 - Published
- Products: Supply Chain Management
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Automatically ingest and archive files to create purchase orders from an external Azure, SFTP, or Sharepoint location using Avantiico's AMCS Solution.  This gives the ability to receive purchase orders via API or file from an external purchasing solution.

### Ingest purchase orders via external webservice API endpoint in Dynamics 365 Supply Chain using Avantiico's AMCS Solution (50.35.200.943)

- Work item type: Scenario
- Status: 40 - Published
- Products: Supply Chain Management
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Receive API calls with purchase order information for use in external integrations to create purchase orders using Avantiico's AMCS Solution. This gives the ability to receive purchase orders via API from an external purchasing solution.

### Plan for direct delivery purchases from sales (50.35.200.950)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Plan for direct delivery purchases from sales in Dynamics 365 Supply Chain Management (50.35.200.960)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

## Plan production (50.35.250.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Forecast to plan

Production planning in Dynamics 365 finance and operations apps coordinates manufacturing schedules, resource allocation, and material requirements to ensure efficient fulfillment of demand. The system supports production order management, capacity planning, and shop floor control, integrating with inventory and procurement modules for seamless operations.

### Use planned production orders to plan production (50.35.250.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Review and firm planned production orders to plan production in Dynamics 365 Supply Chain Management (50.35.250.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Use planned production orders to plan production".

Test cases:

- `50.35.250.100.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.250.100.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.250.100.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.250.100.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use planned kanbans to plan production (50.35.250.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Kanban rules
- Menu item: KanbanRules
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/lean-manufacturing-overview; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/add-kanban-quantity-calculation-policy-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/change-kanban-rules-process-job; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-bom-line-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-fixed-quantity-kanban-rule-manufacturing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-kanban-line-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-minimum-stock-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-multiple-activities; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-new-kanban-rule-duplicating-existing-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-replacement-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-sales-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/material-replenishment-withdrawal-kanban

#### Set up kanban rules to plan production with planned kanbans in Dynamics 365 Supply Chain Management (50.35.250.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Kanban rules
- Menu item: KanbanRules
- Functional area: Functional areas > Operations > Production > Production planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/lean-manufacturing-overview; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/add-kanban-quantity-calculation-policy-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/change-kanban-rules-process-job; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-bom-line-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-fixed-quantity-kanban-rule-manufacturing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-kanban-line-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-minimum-stock-event; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-kanban-rule-multiple-activities; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-new-kanban-rule-duplicating-existing-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-replacement-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-sales-event-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-withdrawal-kanban-rule; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/material-replenishment-withdrawal-kanban

On the Kanban rules page, configure the settings that back "Use planned kanbans to plan production".

Test cases:

- `50.35.250.200.100.100` Create a Kanban rules record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.250.200.100.200` View a Kanban rules record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.250.200.100.300` Update a Kanban rules record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.250.200.100.400` Delete a Kanban rules record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Import planned production orders to be firmed (50.35.250.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Production planning

### Import production orders (50.35.250.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Production planning

## Plan logistics and distribution (50.35.400.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.2.4.2 Prepare/Analyze procurement and supplier performance
- Functional area: Business process catalog > Forecast to plan

Logistics and distribution planning in Dynamics 365 finance and operations apps optimizes the movement of goods from suppliers to warehouses and customers. The system supports transportation management, route optimization, and carrier integration, ensuring timely and cost-effective delivery.

### Plan intercompany trade in Dynamics 365 Supply Chain Management (50.35.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Plan for cross docking in Dynamics 365 Supply Chain Management (50.35.400.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Plan for warehouse transfers in Dynamics 365 Supply Chain Management (50.35.400.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

## Select internal and investment projects to undertake (50.35.450.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Forecast to plan

Project planning in Dynamics 365 finance and operations apps integrates resource management, scheduling, and cost tracking to support project-based operations. The system enables users to define project milestones, allocate resources, and monitor progress.

### Plan projects in Dynamics 365 Finance (50.35.450.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Operations > Project delivery > Project delivery

## Plan service operations (50.35.550.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Forecast to plan

Service operations planning in Dynamics 365 finance and operations apps coordinates field service activities, resource scheduling, and service order management. The system supports dispatching, work order tracking, and service analytics.

### Plan service operations in Dynamics 365 Supply Chain (50.35.550.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

## Allocate inventory (50.35.650.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Forecast to plan

Inventory allocation in Dynamics 365 finance and operations apps ensures that available stock is distributed optimally across locations and orders. The system supports allocation rules, reservation management, and exception handling to maximize fulfillment efficiency.

### Allocate inventory in Dynamics 365 Supply Chain Management (50.35.650.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

## React to supply chain signals (50.35.700.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.1 Schedule production
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps enables organizations to respond rapidly to supply chain signals such as stockouts, delays, or demand spikes. The system supports real-time monitoring, alerting, and automated response workflows to maintain operational continuity.

### Cancel orders in Dynamics 365 Supply Chain Management (50.35.700.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Cancel planned orders from the planned orders page in Dynamics 365 Supply Chain Management (50.35.700.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Cancel orders in Dynamics 365 Supply Chain Management".

Test cases:

- `50.35.700.100.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.100.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.100.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.100.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Change dates on existing orders in Dynamics 365 Supply Chain Management (50.35.700.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Change dates on planned orders from the planned orders page in Dynamics 365 Supply Chain Management (50.35.700.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Change dates on existing orders in Dynamics 365 Supply Chain Management".

Test cases:

- `50.35.700.200.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.200.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.200.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.200.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Change quantities on existing orders in Dynamics 365 Supply Chain Management (50.35.700.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Change quantities on planned orders from the planned orders page in Dynamics 365 Supply Chain Management (50.35.700.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Change quantities on existing orders in Dynamics 365 Supply Chain Management".

Test cases:

- `50.35.700.300.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.300.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.300.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.300.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Consolidate orders in Dynamics 365 Supply Chain Management (50.35.700.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

#### Consolidate planned orders from the planned orders page in Dynamics 365 Supply Chain Management (50.35.700.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Planned orders > Planned orders
- Menu item: ReqPOGridViewPurchase
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/maintain-planned-orders; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-material-plan-co-products; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/sequence-production-jobs-process-manufacturing

On the Planned purchase orders page, configure the settings that back "Consolidate orders in Dynamics 365 Supply Chain Management".

Test cases:

- `50.35.700.400.100.100` Create a Planned purchase orders record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.400.100.200` View a Planned purchase orders record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.400.100.300` Update a Planned purchase orders record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.35.700.400.100.400` Delete a Planned purchase orders record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
