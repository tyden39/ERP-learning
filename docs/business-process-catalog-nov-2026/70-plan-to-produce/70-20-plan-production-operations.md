# Plan production operations (70.20.000.000)

End-to-end process: **Plan to produce** (70.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3 Produce/Assemble/Test product
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-plan-production-operations-overview

Planning production operations picks up where the plan supply and replenishment process area finishes. Production orders are either firmed from the generated planned orders or they're manually created. Then, the orders are organized into a production schedule that often includes sequencing or otherwise organizing production based on efficiency, due dates, and material and machinery availability. Once the production schedule is complete for the next time period, the information is sent to the shop floor, and the run production operations process area can begin.

This business process area should be included as part of the initial implementation, unless the business is only implementing financial business processes in the first phase. Additionally, some organizations choose to continue with a manual production planning and scheduling process and implement the functionality in Dynamics 365 Supply Chain Management in a later phase. The production planning functionality is flexible and can be adapted as the business changes over time.


## Modify production plan (70.20.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.1.4 Schedule production orders and create lots
- Functional area: Business process catalog > Plan to produce

### Cancel production or batch orders in Dynamics 365 Supply Chain Management (70.20.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

The ability to cancel production or batch orders in Dynamics 365 is required for handling situations where customer requirements change, materials are unavailable, or urgent jobs take precedence. Currently, cancellations are managed manually and informally, often through verbal communication or email, without a formal workflow.

#### Cancel a production or batch order in Dynamics 365 Supply Chain Management (70.20.010.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, select an in-progress production or batch order and cancel its remaining quantity so capacity and materials are freed for other work. Questions to ask include how a stopped job is recorded today and who authorizes stopping committed work. Listen for indicators such as customer changes late in the run, material shortages, or higher-priority jobs pre-empting the line.

Test cases:

- `70.20.010.100.100.100` Cancel the remaining quantity on an order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.100.100.200` View the order after cancellation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Cancel orders in Dynamics 365 Business Central (70.20.010.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

All Assembly, Productions, Purchasing and Sales orders can be cancelled providing certain conditions are followed

### Change dates on existing production or batch orders in Dynamics 365 Supply Chain Management (70.20.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Changing dates on production or batch orders is necessary to accommodate shifting priorities, material delays, or urgent customer requests. Supervisors currently reprioritize work based on immediate needs, but this is done manually and not tracked in a system. Dynamics 365 should enable users to update start and end dates for orders, with changes reflected in scheduling, resource allocation, and downstream processes.

#### Change the dates on an existing production or batch order in Dynamics 365 Supply Chain Management (70.20.010.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, open an order and revise its scheduled start or delivery date, then reschedule so the plan reflects the new timing. Questions to ask include how date changes are communicated to the floor and whether downstream demand is kept in sync. Listen for indicators such as recurring delivery slippage, material delays, or expedite requests that move dates frequently.

Test cases:

- `70.20.010.200.100.100` Change the delivery date on an order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.200.100.200` View the rescheduled dates — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Change dates on existing orders in Dynamics 365 Business Central (70.20.010.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Using Production Orders

### Change quantities on existing production or batch orders in Dynamics 365 Supply Chain Management (70.20.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Adjusting quantities is often required when customer orders change, material shortages occur, or production constraints arise. The current process is manual, with quantity changes communicated informally and not systematically tracked. Dynamics 365 should allow users to update order quantities, automatically adjusting inventory, cost calculations, and production schedules.

#### Change the quantity on an existing production or batch order in Dynamics 365 Supply Chain Management (70.20.010.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, open an order and update its production quantity so output matches revised demand or material availability. Questions to ask include how quantity changes are approved and how they flow to picking and reporting. Listen for indicators such as partial fulfilment, scrap allowances, or last-minute order size changes from customers.

Test cases:

- `70.20.010.300.100.100` Update the order quantity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.300.100.200` Re-estimate after the quantity change — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.300.100.300` View the updated quantity — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Change quantities on existing orders in Dynamics 365 Business Central (70.20.010.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Using Production Orders, Sales Orders, Purchase Orders

### Change resources on existing production or batch orders in Dynamics 365 Supply Chain Management (70.20.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Resource changes may be needed due to equipment availability, labor constraints, or process adjustments. Rresource allocation is currently handled informally, without system support. Dynamics 365 should provide functionality to reassign resources (machines, labor, etc.) to orders, updating schedules and capacity plans accordingly

#### Change the resources on an existing production or batch order in Dynamics 365 Supply Chain Management (70.20.010.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, select an order and use Change route to reassign operations to different resources or resource groups, then reschedule. Questions to ask include how alternate resources are chosen and who decides reassignments today. Listen for indicators such as equipment breakdowns, labor shortages, or bottleneck work centers that force resource swaps.

Test cases:

- `70.20.010.400.100.100` Reassign an operation to a different resource — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.400.100.200` Reschedule after the resource change — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.400.100.300` View the route after the change — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Change resources in Dynamics 365 Business Central (70.20.010.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Use Resources edit processing

### Consolidate batch orders in Dynamics 365 Supply Chain Management (70.20.010.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Batch orders > Batch order consolidation
- Menu item: $mi=PmfBatchConsolidation
- Functional area: Functional areas > Operations > Production > Production planning

Consolidating batch orders can improve efficiency and reduce setup times, but Miller Corp suggests that production planning is not complex and is managed manually. Dynamics 365 can support batch consolidation, but adoption may be limited by current practices. The solution should enable users to combine orders when appropriate, updating inventory and production schedules, but must be flexible to accommodate the informal, ad-hoc nature of current operations.

#### Consolidate batch orders in Dynamics 365 Supply Chain Management (70.20.010.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Batch orders > Batch order consolidation
- Menu item: $mi=PmfBatchConsolidation
- Functional area: Functional areas > Operations > Production > Production planning

On the batch order consolidation page, combine multiple batch requirements for the same formula item into a single batch order to reduce setup and improve utilization. Questions to ask include how similar demand is grouped today and what drives batch sizing. Listen for indicators such as repeated small runs of the same recipe, long changeovers, or minimum vessel charges that favor consolidation.

Test cases:

- `70.20.010.500.100.100` Consolidate batch requirements into one order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.500.100.200` Review the consolidated result — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reserve production for a particular customer using marking in Dynamics 365 Supply Chain Management (70.20.010.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Reserving production for specific customers ensures that urgent or priority orders are fulfilled. For Artera, prioritization is handled manually, with no formal reservation process. Dynamics 365 marking can provide a way to link inventory to customer orders, improving accuracy and therefore in scope.

#### Reserve production for a customer using marking in Dynamics 365 Supply Chain Management (70.20.010.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, select an order and use Update markings to peg its output to a specific customer order so the supply is dedicated end to end. Questions to ask include how priority orders are guaranteed supply and how pegging is tracked today. Listen for indicators such as make-to-order commitments, allocation disputes, or a need to trace which job serves which customer.

Test cases:

- `70.20.010.600.100.100` Mark a production order to a demand order — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.600.100.200` View the marking on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.600.100.300` Remove a marking — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Reserve production for a particular customer using reservations in Dynamics 365 Supply Chain Management (70.20.010.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Reserving production for specific customers ensures that urgent or priority orders are fulfilled. For Artera, prioritization is handled manually, with no formal reservation process. Dynamics 365 marking can provide a way to link inventory to customer orders, improving accuracy and therefore in scope.

#### Reserve production for a customer using reservations in Dynamics 365 Supply Chain Management (70.20.010.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, reserve the produced item against on-hand or expected inventory so the quantity is held for a priority customer. Questions to ask include how held stock is protected from other picks and whether reservations are manual or automatic. Listen for indicators such as allocation to key accounts, safety-stock carve-outs, or picks that must not consume reserved quantity.

Test cases:

- `70.20.010.700.100.100` Reserve the produced quantity — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.700.100.200` View the reservation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.700.100.300` Cancel the reservation — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Reserve production for a particular customer - Reservation in Dynamics 365 Business Central (70.20.010.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

The supply could be made up of purchase, assembly or production orders using reservations

### Update the production BOM or Formula to meet to production requirements in Dynamics 365 Supply Chain Management (70.20.010.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Updating the BOM or formula is necessary when materials change, substitutions are needed, or production requirements shift. Such changes are managed manually, often through spreadsheets or verbal communication. Dynamics 365 should enable users to update BOMs and formulas within the system, ensuring that changes are tracked, inventory is adjusted, and production orders reflect the latest requirements. The solution must solve the lack of documentation and provide a clear audit trail for changes, improving accuracy and compliance

#### Update the production BOM or formula on an order in Dynamics 365 Supply Chain Management (70.20.010.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the production order BOM lines, revise components — substituting materials, adjusting quantities, or adding lines — so the job reflects what will actually be consumed. Questions to ask include how substitutions are approved and how material changes are kept traceable. Listen for indicators such as component shortages, engineering changes, or yield-driven quantity adjustments during a run.

Test cases:

- `70.20.010.800.100.100` Substitute a component on the order BOM — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.800.100.200` Change a component quantity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.800.100.300` Add a component line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

### Update production BOM due to substitution requirements in Dynamics 365 Business Central (70.20.010.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Using Production Orders & Item BOMs

### Update the production operations to meet production requirements in Dynamics 365 Supply Chain Management (70.20.010.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

#### Update the production operations on an order in Dynamics 365 Supply Chain Management (70.20.010.900.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the production order route, revise operations — times, sequence, or resource requirements — so the job reflects the way it will actually be run. Questions to ask include how operation changes are validated and how they affect the schedule. Listen for indicators such as added rework steps, revised cycle times, or operations moved to a different work center mid-order.

Test cases:

- `70.20.010.900.100.100` Update an operation time on the order route — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.900.100.200` Add an operation to the order route — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.010.900.100.300` Reschedule after the route change — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

## Create production plan (70.20.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.1.4 Schedule production orders and create lots
- Functional area: Business process catalog > Plan to produce

Foundational process of translating demand—whether from customer orders, forecasts, or internal requirements—into actionable production orders that drive manufacturing operations. The goal is to ensure that the right products are produced at the right time, in the right quantities, and with optimal use of resources, while aligning with business objectives such as cost control, inventory management, and timely delivery. This process involves identifying production requirements, developing a plan that sequences and schedules orders, documenting the plan for visibility and approval, and coordinating with procurement and inventory to ensure material availability. Scenarios addressed by "Create Production Plan" include routine manufacturing of standard products, planning for special or custom orders, accommodating long-lead-time items, and responding to capital projects or internal requests. The process also supports the integration of resource constraints, lead times, and prioritization rules, enabling planners to balance efficiency with responsiveness.

### Create a batch order manually in Dynamics 365 Supply Chain Management (70.20.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

This scenario involves planners or supervisors manually entering batch orders into the system to initiate production for specific products, often in response to identified needs such as customer orders, inventory replenishment, or internal requests.  Much of the current planning is informal and relies on manual processes, with orders prioritized based on urgency or sequence rather than system-driven logic. The main need is to formalize and document these manual entries, ensuring visibility, traceability, and alignment with inventory and resource availability, while supporting the flexibility required for both routine and special production runs.

#### Create a batch order manually in Dynamics 365 Supply Chain Management (70.20.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, use New batch order to create a batch order for a formula item, setting the quantity, site, and dates. Questions to ask include what triggers a new batch and who is authorized to create one. Listen for indicators such as recipe-based production, campaign runs, or demand identified outside of planning that must be entered by hand.

Test cases:

- `70.20.020.100.100.100` Create a batch order for a formula item — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.100.100.200` Estimate the new batch order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.100.100.300` View the new batch order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create batch order manually in Dynamics 365 Business Central (70.20.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Create Production orders

### Create a consolidated batch order in Dynamics 365 Supply Chain Management (70.20.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Batch orders > Batch order consolidation
- Menu item: $mi=PmfBatchConsolidation
- Functional area: Functional areas > Operations > Production > Production planning

This scenario addresses the need to group multiple similar production requirements into a single batch order to optimize resource usage, reduce setup times, and streamline production. While the Artera environment is not highly complex, there are instances where efficiency can be gained by consolidating orders, especially for standard products or recurring needs. The solution should enable planners to identify opportunities for consolidation, document the rationale, and coordinate material and scheduling requirements, all while maintaining the flexibility to handle exceptions and urgent requests.

#### Create a consolidated batch order in Dynamics 365 Supply Chain Management (70.20.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Batch orders > Batch order consolidation
- Menu item: $mi=PmfBatchConsolidation
- Functional area: Functional areas > Operations > Production > Production planning

On the batch order consolidation page, group multiple similar requirements into one new batch order to optimize a single run. Questions to ask include how planners decide when to combine demand and what constraints limit batch size. Listen for indicators such as shared formulas across orders, setup-heavy processes, or fixed equipment capacities that reward pooling demand.

Test cases:

- `70.20.020.200.100.100` Create a consolidated batch order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.200.100.200` Review the consolidated batch order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create production or batch orders from sales order in Dynamics 365 Supply Chain Management (70.20.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Automatically or semi-automatically generating production or batch orders directly from confirmed sales orders, ensuring that customer demand is translated into actionable manufacturing tasks. Production is often triggered by customer POs or order confirmations, with the need to coordinate procurement and ensure timely fulfillment. The key requirement is to streamline the handoff from sales to production, reduce manual data entry, and improve the accuracy and responsiveness of the planning process, while accommodating both standard and special/custom orders.

#### Create a production or batch order from a sales order in Dynamics 365 Supply Chain Management (70.20.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Create a production or batch order tied to a sales order so customer demand is converted directly into a manufacturing job with a reference. Questions to ask include how make-to-order demand is turned into production today and how the link is maintained. Listen for indicators such as configured-to-order items, direct order pegging, or a need to trace each job back to its customer line.

Test cases:

- `70.20.020.300.100.100` Create an order referencing a sales order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.300.100.200` View the reference on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create production orders from sales order in Dynamics 365 Business Central (70.20.020.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

The process of selling items or services

### Create Kanbans in Dynamics 365 Supply Chain Management (70.20.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Kanbans > Process jobs
- Menu item: $mi=KanbanBoardProcess
- Functional area: Functional areas > Operations > Production > Production planning

Kanban scenarios support lean manufacturing by enabling pull-based production and inventory replenishment. Artera did not indicate a formal Kanban system in use, the manual and just-in-time nature of some processes suggests that Kanban principles could be beneficial, particularly for managing subassemblies, raw materials, or frequently used items. The need is to provide a mechanism for visualizing and triggering replenishment in a way that fits the current operational style, without imposing unnecessary complexity.

#### Create kanbans for pull-based production in Dynamics 365 Supply Chain Management (70.20.020.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Kanbans > Process jobs
- Menu item: $mi=KanbanBoardProcess
- Functional area: Functional areas > Operations > Production > Production planning

On the process job kanban board, create kanbans that signal pull-based replenishment against a production flow. Questions to ask include where the shop uses pull versus push and how replenishment is triggered today. Listen for indicators such as supermarket storage, takt-based cells, or repetitive high-volume items suited to kanban replenishment.

Test cases:

- `70.20.020.400.100.100` Create a kanban for a production flow — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.400.100.200` View kanbans on the board — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create a production order manually in Dynamics 365 Supply Chain Management (70.20.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Similar to batch orders, this scenario covers the manual creation of discrete production orders for items that require manufacturing. Supervisors and planners often decide what to produce based on current needs, priorities, and available information, with little systemic prioritization.

#### Create a production order manually in Dynamics 365 Supply Chain Management (70.20.020.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, use New production order to create a discrete order for a manufactured item, setting quantity, site, and dates. Questions to ask include what prompts a manual order and how it is prioritized against planned work. Listen for indicators such as supervisor-initiated jobs, rush orders, or demand recognized on the floor that bypasses planning.

Test cases:

- `70.20.020.500.100.100` Create a discrete production order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.500.100.200` Estimate the new order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.500.100.300` View the new order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure gantt chart in Dynamics 365 Supply Chain Management (70.20.020.500.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Resources > Gantt chart
- Menu item: GanttTable
- Functional area: Functional areas > Operations > Production > Production planning

Use the captured Gantt charts setup surface to configure setup data for Create a production order manually in Dynamics 365 Supply Chain Management.

Test cases:

- `70.20.020.500.310.100` Create gantt chart — Validate create gantt chart using the profiled setup surface.
- `70.20.020.500.310.200` View gantt chart — Validate view gantt chart using the profiled setup surface.
- `70.20.020.500.310.300` Gantt — Validate gantt using the profiled setup surface.
- `70.20.020.500.310.400` Add — Validate add using the profiled setup surface.
- `70.20.020.500.310.500` Remove — Validate remove using the profiled setup surface.

#### Create and configure production order defaults in Dynamics 365 Supply Chain Management (70.20.020.500.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Manufacturing execution > Production order defaults
- Menu item: JmgProdParameters
- Functional area: Functional areas > Operations > Production > Production planning

Use the captured Production order defaults page to create and configure production order defaults in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.20.020.500.710.100` Update production order defaults — Perform the profile-supported operation: Update production order defaults. Use only captured controls for Production order defaults.
- `70.20.020.500.710.200` View production order defaults — Perform the profile-supported operation: View production order defaults. Use only captured controls for Production order defaults.

#### Create and configure production order defaults in Dynamics 365 Supply Chain Management (70.20.020.500.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Manufacturing execution > Production order defaults by site
- Menu item: JmgProdParametersDim
- Functional area: Functional areas > Operations > Production > Production planning

Use the captured Production order defaults page to create and configure production order defaults in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.20.020.500.720.100` Update production order defaults — Perform the profile-supported operation: Update production order defaults. Use only captured controls for Production order defaults.
- `70.20.020.500.720.200` View production order defaults — Perform the profile-supported operation: View production order defaults. Use only captured controls for Production order defaults.

### Create production order manually in Dynamics 365 Business Central (70.20.020.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Production Orders

### Firm planned production or batch orders in Dynamics 365 Supply Chain Management (70.20.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Master planning > Planned orders
- Menu item: $mi=ReqPOGridView; $mi=ReqTransPO
- Functional area: Functional areas > Operations > Production > Production planning

This scenario involves reviewing, adjusting, and confirming planned production or batch orders—moving them from a tentative to a committed state. There is a need to formalize the approval and scheduling of production, especially for items with long lead times, capital projects, or special requirements. The main need is to provide a structured process for validating material and resource availability, sequencing orders, and communicating commitments to stakeholders, thereby reducing uncertainty and improving coordination across departments.

#### Firm planned production or batch orders in Dynamics 365 Supply Chain Management (70.20.020.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Master planning > Planned orders
- Menu item: $mi=ReqPOGridView; $mi=ReqTransPO
- Functional area: Functional areas > Operations > Production > Production planning

On the planned orders page, review planned production or batch orders and firm the approved ones so they become committed orders. Questions to ask include who reviews planning output and what criteria gate firming. Listen for indicators such as a formal approval step, capacity checks before commitment, or planners batching firming decisions on a cadence.

Test cases:

- `70.20.020.600.100.100` Firm a planned order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.600.100.200` Change the planned order before firming — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.020.600.100.300` View firmed orders — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Firming planned orders in Dynamics 365 Business Central (70.20.020.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

When planned orders are firmed, they become actual purchase orders, transfer orders, or production orders.

## Schedule production jobs (70.20.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.1.4 Schedule production orders and create lots
- Functional area: Business process catalog > Plan to produce

This process involves assigning planned production orders or jobs to specific time slots, work centers, and resources based on demand, resource availability, and business priorities. This process enables businesses to sequence and allocate manufacturing tasks efficiently, ensuring that production runs are coordinated with material availability, labor, and equipment constraints. It supports the alignment of production activities with customer delivery requirements, inventory targets, and cost objectives, while providing visibility into shop floor workloads and potential bottlenecks. By formalizing the scheduling of production jobs, organizations can improve on-time delivery, optimize resource utilization, and respond more effectively to changes in demand or operational disruptions, ultimately supporting agile and reliable manufacturing operations.

### Creating shifts and notify workers in Dynamics 365 Supply Chain Management (70.20.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Manufacturing execution > Shifts
- Menu item: $mi=JmgShiftTable
- Functional area: Functional areas > Operations > Production > Production planning

Shift scheduling and worker notifications are not managed systematically; production planning is informal, with supervisors communicating priorities directly and no mention of formal shift management or automated notifications. The need for this scenario is minimal, as the current environment relies on manual communication and flexible assignment rather than structured shift planning.

#### Create shifts and notify workers in Dynamics 365 Supply Chain Management (70.20.030.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Manufacturing execution > Shifts
- Menu item: $mi=JmgShiftTable
- Functional area: Functional areas > Operations > Production > Production planning

On the shifts setup page, define the shifts that determine working time for resources and workers so scheduling and notifications align to real availability. Questions to ask include how shift patterns are defined and how the floor learns of assignments today. Listen for indicators such as rotating crews, premium shifts, or informal verbal communication of who works when.

Test cases:

- `70.20.030.100.100.100` Create a shift — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.030.100.100.200` View a shift — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Creating shifts and notifying workers in Dynamics 365 Business Central (70.20.030.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

A work center or machine calendar specifies the working days and hours, shifts, holidays, and absences that determine the center’s gross available capacity, measured in time, according to its defined efficiency and capacity values.

### Schedule production using Job scheduling in Dynamics 365 Supply Chain Management (70.20.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Job-level scheduling is not currently formalized, there is recognition that production orders are prioritized and released based on urgency and supervisor discretion. The need is to provide a more systematic approach to scheduling jobs, which could improve visibility, resource allocation, and responsiveness, but the current process is largely manual and may not require the full capabilities of system-driven job scheduling.

#### Configure and maintain Scheduling tracing cockpit in Dynamics 365 Supply Chain Management (70.20.030.200.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Scheduling > Scheduling tracing cockpit
- Menu item: &mi=Display:WrkCtrSchedulingCockpit
- Functional area: Functional areas > Operations > Production > Production planning

Use Scheduling tracing cockpit to perform the observed configuration task. Questions to ask include how teams use Scheduling tracing cockpit, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `70.20.030.200.010.100` View Scheduling tracing cockpit — Prerequisites/setup: use an authorized user and representative Scheduling tracing cockpit data. Validate the observed view behavior on Scheduling tracing cockpit; the page must complete the action without unexpected validation or data loss.
- `70.20.030.200.010.200` Delete Scheduling tracing cockpit — Prerequisites/setup: use an authorized user and representative Scheduling tracing cockpit data. Validate the observed delete behavior on Scheduling tracing cockpit; the page must complete the action without unexpected validation or data loss.

#### Schedule a production order using job scheduling in Dynamics 365 Supply Chain Management (70.20.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, run job scheduling on an order to schedule each operation to the job level against resource capacity. Questions to ask include how detailed the shop needs its schedule and whether finite capacity is enforced. Listen for indicators such as job-level dispatch lists, tight resource contention, or a need to sequence individual jobs on a machine.

Test cases:

- `70.20.030.200.100.100` Run job scheduling on an order — Test type: Schedule. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.030.200.100.200` View the scheduled jobs — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Schedule production in Dynamics 365 Business Central (70.20.030.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Job Scheduling is available to schedule and send notifications to employees. .

### Schedule production using Operations scheduling in Dynamics 365 Supply Chain Management (70.20.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

Operations scheduling, which involves sequencing and allocating tasks across resources and time, is not systematically performed. Supervisors currently manage priorities and sequencing informally. The scenario would address the need for better coordination and optimization of production activities, but the current scale and complexity may not justify a highly automated approach.

#### Schedule a production order using operations scheduling in Dynamics 365 Supply Chain Management (70.20.030.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, run operations scheduling on an order to schedule at the operation level for a rough-cut plan. Questions to ask include how far ahead the shop plans and whether operation-level timing is sufficient. Listen for indicators such as capacity planning at a coarse level, longer horizons, or scheduling that does not need job-level detail.

Test cases:

- `70.20.030.300.100.100` Run operations scheduling on an order — Test type: Schedule. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.030.300.100.200` View the scheduled operations — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Operations scheduling in Dynamics 365 Business Central (70.20.030.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

The scheduling direction is fundamental to the scheduling process. A production can be scheduled forward or backward from any date, depending on timing and scheduling requirements.

### Optimize production sequence and plan change overs in Dynamics 365 Supply Chain Management (70.20.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Scheduling > Schedule board
- Menu item: $mi=WrkCtrScheduleBoard
- Functional area: Functional areas > Operations > Production > Production planning

Changeover optimization and advanced sequencing are not relevant due to the simplicity of the production environment and lack of complex machine setups. Production is managed on a first-come, first-served basis, with minimal need for changeover planning or sequence optimization.

#### Optimize the production sequence and plan changeovers in Dynamics 365 Supply Chain Management (70.20.030.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Scheduling > Schedule board
- Menu item: $mi=WrkCtrScheduleBoard
- Functional area: Functional areas > Operations > Production > Production planning

On the schedule board, review and resequence scheduled operations across resources to minimize changeovers and balance load. Questions to ask include what drives changeover cost and how sequencing decisions are made today. Listen for indicators such as color or grade grouping, long setups between certain products, or bottleneck resources that dictate the sequence.

Test cases:

- `70.20.030.400.100.100` Resequence operations on the board — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.030.400.100.200` Review load and changeovers — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure sequence group in Dynamics 365 Supply Chain Management (70.20.030.400.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Sequencing > Sequence group
- Menu item: PMFSequenceGroup
- Functional area: Functional areas > Operations > Production > Production planning

Use the captured Sequence group page to create and configure sequence group in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.20.030.400.710.100` Create sequence group — Perform the profile-supported operation: Create sequence group. Use only captured controls for Sequence group.
- `70.20.030.400.710.200` View sequence group — Perform the profile-supported operation: View sequence group. Use only captured controls for Sequence group.
- `70.20.030.400.710.300` Resources — Perform the profile-supported operation: Resources. Use only captured controls for Sequence group.
- `70.20.030.400.710.400` Resource groups — Perform the profile-supported operation: Resource groups. Use only captured controls for Sequence group.
- `70.20.030.400.710.500` Add — Perform the profile-supported operation: Add. Use only captured controls for Sequence group.

### Optimize production sequence and plan change overs in Dynamics 365 Business Central (70.20.030.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

BC provides a comprehensive production planning Scheduling solution, empowering manufacturers to streamline processes and optimize operational efficiency

### Plan downtime on production resources in Dynamics 365 Supply Chain Management (70.20.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Capacity reservations
- Menu item: $mi=WrkCtrCapacityReservation
- Functional area: Functional areas > Operations > Production > Production planning

No evidence in the transcript of formal downtime planning or the need to schedule maintenance or resource unavailability. The environment is described as straightforward, with little mention of planned downtime or the need for system-based downtime management.

#### Plan downtime on production resources in Dynamics 365 Supply Chain Management (70.20.030.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Capacity reservations
- Menu item: $mi=WrkCtrCapacityReservation
- Functional area: Functional areas > Operations > Production > Production planning

On the capacity reservation page, reserve or block resource capacity for planned downtime such as maintenance so scheduling avoids unavailable time. Questions to ask include how maintenance windows are planned and whether they are visible to scheduling today. Listen for indicators such as preventive maintenance calendars, recurring cleaning stops, or unplanned downtime that keeps disrupting the plan.

Test cases:

- `70.20.030.500.100.100` Reserve capacity for planned downtime — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.030.500.100.200` View planned downtime — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Plan downtime on production resources in Dynamics 365 Business Central (70.20.030.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Using Shop Schedules can track downtown for various production lines

### Sequence production orders in Dynamics 365 Supply Chain Management (70.20.030.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Sequence production orders
- Menu item: $mi=PmfSequenceProdOrders
- Functional area: Functional areas > Operations > Production > Production planning

Sequencing of production orders is handled manually by supervisors, who prioritize based on order of receipt and urgency. While the transcript suggests that systemic sequencing is not currently practiced, there may be value in providing tools to support order sequencing, especially if production volume or complexity increases. The main need is to enhance visibility and coordination without overcomplicating the process.

#### Sequence production orders in Dynamics 365 Supply Chain Management (70.20.030.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Sequence production orders
- Menu item: $mi=PmfSequenceProdOrders
- Functional area: Functional areas > Operations > Production > Production planning

On the sequencing page, set the run order of production orders on a resource or line so priority and setup considerations are reflected. Questions to ask include how run order is decided today and who owns the sequence. Listen for indicators such as first-come-first-served handling, urgency overrides, or setup dependencies that should shape the order sequence.

Test cases:

- `70.20.030.600.100.100` Set the run sequence for orders — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.030.600.100.200` View the order sequence — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure sequence item in Dynamics 365 Supply Chain Management (70.20.030.600.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Sequencing > Sequence value
- Menu item: PMFSequenceItemTable
- Functional area: Functional areas > Operations > Production > Production planning

Use the captured Sequence item page to create and configure sequence item in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.20.030.600.710.100` Create sequence item — Perform the profile-supported operation: Create sequence item. Use only captured controls for Sequence item.
- `70.20.030.600.710.200` View sequence item — Perform the profile-supported operation: View sequence item. Use only captured controls for Sequence item.
- `70.20.030.600.710.300` Delete sequence item — Perform the profile-supported operation: Delete sequence item. Use only captured controls for Sequence item.

### Sequence production orders in Dynamics 365 Business Central (70.20.030.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Using the No. Series to track or count production orders

## Release production to the shop floor (70.20.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.1.4 Schedule production orders and create lots
- Functional area: Business process catalog > Plan to produce

This process in Dynamics 365 Finance & Operations production module involves transitioning a planned or scheduled production order from the planning phase into active execution on the shop floor. This process starts when a production order is confirmed and all necessary materials, drawings, and documentation are prepared and provided to the production team. The release triggers procurement of any required raw materials not already in stock, and ensures that all relevant information—such as shop drawings, specifications, and instructions—is communicated to the appropriate supervisors or workers. In practice, this step formalizes the start of manufacturing activities, allowing workers to begin assembling, fabricating, or processing items according to the order’s requirements. The process also establishes accountability for tracking progress, managing inventory consumption, and updating order status as work proceeds. By releasing production to the shop floor, organizations ensure that production activities are coordinated, resources are allocated efficiently, and the transition from planning to execution is clearly documented, supporting accurate reporting, cost tracking, and timely fulfillment of customer or internal orders.

### Automatically release production to the warehouse in Dynamics 365 Supply Chain Management (70.20.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Warehouse management > Release to warehouse > Automatic release of production orders
- Menu item: $mi=ProdWHSReleaseWorkbench
- Functional area: Functional areas > Operations > Production > Production planning

#### Automatically release production orders to the warehouse in Dynamics 365 Supply Chain Management (70.20.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Warehouse management > Release to warehouse > Automatic release of production orders
- Menu item: $mi=ProdWHSReleaseWorkbench
- Functional area: Functional areas > Operations > Production > Production planning

On the release to warehouse workbench, run the automatic release so eligible production orders and their material are released to warehouse work in a batch. Questions to ask include what criteria decide readiness for release and whether release is scheduled or on demand. Listen for indicators such as wave-based release, availability checks before release, or a need to release many orders at once.

Test cases:

- `70.20.040.100.100.100` Run the automatic release to warehouse — Test type: Release. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.040.100.100.200` Review released orders — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Automatically release production to the warehouse in Dynamics 365 Business Central (70.20.040.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Release to warehouse is the process of making inventory ready for dispatch processing.

### Release a production or batch order manually in Dynamics 365 Supply Chain Management (70.20.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

This scenario involves a user manually confirming and releasing a production or batch order within Dynamics 365, signaling that all prerequisites (materials, documentation, approvals) are met and production can begin. The manual release ensures that supervisors or production staff receive the necessary information to start work, and triggers any required procurement or inventory movements. It is a controlled step that transitions the order from planning to execution, allowing for oversight and adjustment before work commences.  Production orders are released manually, with supervisors initiating work after receiving customer POs and required documentation.

#### Release a production or batch order manually in Dynamics 365 Supply Chain Management (70.20.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, select a scheduled order and release it so production can begin and material is made available to the floor. Questions to ask include what prerequisites must be confirmed before release and who authorizes it. Listen for indicators such as material and documentation checks, approval gates, or a formal handoff from planning to the floor.

Test cases:

- `70.20.040.200.100.100` Release a scheduled order — Test type: Release. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.040.200.100.200` View the released order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Release a production or batch order manually in Dynamics 365 Business Central (70.20.040.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

navigate to the relevant production order page, then on the Action Pane, select "Release" - this will change the order status to "Released", signifying that production can begin; you can also access the "Released Production Order" page to create a new released order

### Release production flows to the warehouse in Dynamics 365 Supply Chain Management (70.20.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Lean manufacturing > Release production flows
- Menu item: $mi=LeanProductionFlow; $mi=PmfProductionFlowTable
- Functional area: Functional areas > Operations > Production > Production planning

The process of making finished goods or production outputs available to the warehouse after production is completed. It involves updating inventory records, transferring items from production to warehouse locations, and ensuring that goods are ready for shipping, further processing, or internal use.  Once production is finished, items are moved to the warehouse or made available for shipping, with inventory and order status updated accordingly.

#### Release production flows to the warehouse in Dynamics 365 Supply Chain Management (70.20.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Lean manufacturing > Release production flows
- Menu item: $mi=LeanProductionFlow; $mi=PmfProductionFlowTable
- Functional area: Functional areas > Operations > Production > Production planning

Release completed production flow output to the warehouse so finished goods are recorded and available for downstream picking. Questions to ask include how lean flow completions are recorded and how output reaches the warehouse today. Listen for indicators such as backflush reporting, kanban completions, or handoffs from flow cells to the finished-goods store.

Test cases:

- `70.20.040.300.100.100` Release production flow output to the warehouse — Test type: Release. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.040.300.100.200` Review released flow output — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Release production flows to the warehouse in Dynamics 365 Business Central (70.20.040.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

To release production flows to the warehouse in Microsoft Dynamics 365 Business Central, you need to change the status of a production order to "Released" which will then generate a warehouse pick document for the finished goods

## Estimate the cost of production (70.20.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.1.4 Schedule production orders and create lots
- Functional area: Business process catalog > Plan to produce

The process of "Estimate the cost of production" within the planning production operations area involves calculating the anticipated expenses required to manufacture a product or complete a specific job. This estimation typically includes the costs of raw materials, labor, overhead, and any subcontracted services, and is based on the bill of materials, historical data, and current pricing. For standard production, organizations rely on established cost structures and known material requirements, while for custom or special jobs, the estimation process may require gathering quotes from vendors, assessing labor hours, and factoring in unique project requirements. The estimated cost is documented, reviewed, and often submitted for approval—especially when quoting to customers or planning for internal budgeting.

### Calculate estimated production cost in Dynamics 365 Supply Chain Management (70.20.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders > Estimation
- Menu item: $mi=ProdBOMCalc
- Functional area: Functional areas > Operations > Production > Production planning

Calculating estimated production cost in Dynamics 365 Supply Chain Management is in scope only for special or custom jobs that require unique cost estimation prior to customer approval. For these scenarios, the process involves gathering material, labor, and subcontracting costs, preparing a detailed estimate, and ensuring the customer is informed of the expected cost before production begins. This supports accurate quoting and profitability analysis for non-standard work. Routine estimation for standard products is not in scope, as those costs are already established and do not require formal calculation

#### Calculate estimated production cost in Dynamics 365 Supply Chain Management (70.20.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders > Estimation
- Menu item: $mi=ProdBOMCalc
- Functional area: Functional areas > Operations > Production > Production planning

On the cost estimation for an order, run the calculation to price the BOM/formula and route so an estimate is available before commitment. Questions to ask include which jobs need an up-front estimate and how estimates are reviewed. Listen for indicators such as custom or special orders, quote approval steps, or margin checks that require a cost figure before production.

Test cases:

- `70.20.050.100.100.100` Run the cost estimate for an order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.050.100.100.200` Review the estimated cost — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manage production estimates in Dynamics 365 Supply Chain Management (70.20.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders > Price calculations
- Menu item: $mi=ProdCalcTrans
- Functional area: Functional areas > Operations > Production > Production planning

Managing production estimates in Dynamics 365 Supply Chain Management is also in scope for special or custom production scenarios. This includes tracking, updating, and approving estimates for unique jobs, ensuring that all relevant cost components are considered and that the estimate is reviewed and accepted by the customer before work proceeds. The management of estimates for routine, repeatable production is not in scope, as these do not require ongoing estimate management due to their established cost structures

#### Manage production estimates in Dynamics 365 Supply Chain Management (70.20.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders > Price calculations
- Menu item: $mi=ProdCalcTrans
- Functional area: Functional areas > Operations > Production > Production planning

On the estimate transactions for an order, review, adjust, and approve the calculated estimate so special jobs carry a validated cost. Questions to ask include how estimates are reviewed and who signs off before production. Listen for indicators such as estimate-versus-actual tracking, revised material prices, or approval routing for high-value custom jobs.

Test cases:

- `70.20.050.200.100.100` Review estimate transactions — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.20.050.200.100.200` Adjust and re-run an estimate — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
