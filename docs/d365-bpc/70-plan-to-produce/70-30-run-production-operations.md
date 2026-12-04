# Run production operations (70.30.000.000)

End-to-end process: **Plan to produce** (70.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3 Produce/Assemble/Test product
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-execute-production-operations-overview

The run production operations business process area covers the activities in an organization's internal production process. Any manufacturing organization finds it critical to track and control production operations. The goal is to ensure consistent product quality and minimize production costs. Running production operations also requires coordination and communication between many departments, such as engineering, operations, quality, sales, planning, and procurement.

The process for executing production operations varies from business to business, depending on industry and product, but it follows the same basic steps. At the beginning of production, materials are consumed into the process. A combination of people and tools or machines then run the specific production steps. Finally, the sub-assembly or finished good is created as the output of the process. The definition of these steps is done as part of the Design to retire end-to-end business processes and refined further in the define production strategies business process area.

Define this business process at the beginning of an implementation of Dynamics 365 Supply Chain Management. It's a foundational process for any manufacturing company.


## Start production (70.30.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.2 Produce/Assemble product
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-execute-production-operations-overview

### Manually start production from the production order form in Dynamics 365 Supply Chain Management (70.30.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing

Starting production involves releasing a production order once prerequisites such as customer PO confirmation and material availability are met. The process includes preparing shop drawings, issuing purchase requisitions for needed materials, and communicating the start to production supervisors.  This process is in scope for both standard and special production, with initiation triggered by customer or internal approval and material readiness

#### Manually start a production order in Dynamics 365 Supply Chain Management (70.30.010.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing

On the All production orders page, select a released order and use the Start process to move it to Started status, which posts the picking list and route card according to the flushing and posting settings and makes the order ready for shop-floor execution. Questions to ask include how supervisors decide the sequence to start jobs and what must be confirmed before starting, such as material availability or a customer PO. Listen for indicators such as manual release based on order urgency, staged shop drawings, or start events driven by supervisor judgement rather than automated scheduling.

Test cases:

- `70.30.010.100.100.100` Start a released production order — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.010.100.100.200` View the started production order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually start production from the production order form in Dynamics 365 Business Central (70.30.010.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Production Orders

### Use the warehouse management mobile device to start production in Dynamics 365 Supply Chain Management (70.30.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use the warehouse management mobile device to start production in Dynamics 365 Supply Chain Management (70.30.010.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

Workers use a warehouse management mobile device menu item to start a production order from the shop floor so the start is recorded without a desktop client. Questions to ask include which roles start jobs from the floor and how the device menu is laid out for production. Listen for indicators such as barcode scanning to select the order, warehouse-controlled production, or a preference to avoid desktop entry at the point of work.

Test cases:

- `70.30.010.200.100.100` Start production on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.010.200.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Release production to the warehouse mobile device to start production in Dynamics 365 Business Central (70.30.010.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Using Barcode scanners, the end-user can start the production process from the device

### Use the Job card device to start production in Dynamics 365 Supply Chain Management (70.30.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card device
- Menu item: $mi=JmgTerminalStart
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use the job card device to start production in Dynamics 365 Supply Chain Management (70.30.010.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card device
- Menu item: $mi=JmgTerminalStart
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use the Job card device to clock on and start a production job from a shop-floor terminal so the start time is captured at the point of work. Questions to ask include how operators identify themselves at the terminal and which jobs are available to start. Listen for indicators such as badge or PIN sign-in, a job list per resource, or start/stop clocking against operations.

Test cases:

- `70.30.010.300.100.100` Start production on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.010.300.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Adjust production plan (70.30.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.2.2 Execute detailed line schedule
- Functional area: Business process catalog > Plan to produce

Adjusting the production plan in Dynamics 365 finance and operations apps refers to modifying scheduled production orders or priorities in response to changing requirements, emergencies, or material availability. In the meeting, adjustments are made manually by supervisors based on order priority or urgent needs, rather than system-driven planning.

### Modify dates or schedule of production or batch orders in Dynamics 365 Supply Chain Management (70.30.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

This scenario is in scope, but only in a limited, manual fashion. Production scheduling and prioritization are handled by supervisors based on order urgency or emergencies, rather than through systematic or automated date changes in Dynamics 365. Adjustments are made ad hoc, not through formal system-driven rescheduling

#### Modify the dates or schedule of a production or batch order in Dynamics 365 Supply Chain Management (70.30.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Production planning

On the All production orders page, reschedule an order using job or operations scheduling to change its start and end dates when priorities or emergencies shift. Questions to ask include who is allowed to reschedule and whether changes are made manually per order or through a scheduling run. Listen for indicators such as supervisor-driven prioritization, frequent expedites, or dates adjusted directly on individual orders rather than by planning optimization.

Test cases:

- `70.30.020.100.100.100` Reschedule a production order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.020.100.100.200` View the revised schedule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure gantt chart in Dynamics 365 Supply Chain Management (70.30.020.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Resources > Gantt chart
- Menu item: GanttTable
- Functional area: Functional areas > Operations > Production > Production planning

Use the captured Gantt charts setup surface to configure setup data for Modify dates or schedule of production or batch orders in Dynamics 365 Supply Chain Management.

Test cases:

- `70.30.020.100.310.100` Create gantt chart — Validate create gantt chart using the profiled setup surface.
- `70.30.020.100.310.200` View gantt chart — Validate view gantt chart using the profiled setup surface.
- `70.30.020.100.310.300` Gantt — Validate gantt using the profiled setup surface.
- `70.30.020.100.310.400` Add — Validate add using the profiled setup surface.
- `70.30.020.100.310.500` Remove — Validate remove using the profiled setup surface.

### Modify dates/schedule in Dynamics 365 Business Central (70.30.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Various documents can be modified to change dates / Schedules

### Modify the  materials for a production or batch order in Dynamics 365 Supply Chain Management (70.30.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdBOM
- Functional area: Functional areas > Operations > Production > Production planning

This scenario is in scope. Situations where substitute materials are picked if specific items are unavailable, especially in fabrication. Material changes are managed manually and reflected in the system when closing out orders, supporting flexibility in material consumption for production orders

#### Modify the materials for a production or batch order in Dynamics 365 Supply Chain Management (70.30.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdBOM
- Functional area: Functional areas > Operations > Production > Production planning

On the production BOM for an order, add, change, or substitute component lines when specific items are unavailable or a fabrication requires a different material so consumption reflects reality. Questions to ask include how substitutions are approved and whether changes must be traced. Listen for indicators such as picking substitutes on the floor, manual edits reflected after the fact, or material changes concentrated in fabrication or custom jobs.

Test cases:

- `70.30.020.200.100.100` Add a material line to the order BOM — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.020.200.100.200` Substitute or change a material quantity — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.020.200.100.300` View the order BOM — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Modify the BOM/Formula in Dynamics 365 Business Central (70.30.020.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

use Production Bill of Materials

### Modify the production flow in Dynamics 365 Supply Chain Management (70.30.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Production flows
- Menu item: $mi=LeanProductionFlow
- Functional area: Functional areas > Operations > Production > Production planning

This scenario is in scope for special or custom jobs. New or unique production requests may require developing or modifying production processes, including documentation and analysis of current flows. For standard products, the flow is established and rarely changed, but for specials, process modification is part of the workflow.

#### Modify the production flow for a production job in Dynamics 365 Supply Chain Management (70.30.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Production flows
- Menu item: $mi=LeanProductionFlow
- Functional area: Functional areas > Operations > Production > Production planning

On the Production flows page, adjust the activities, versions, or kanban rules of a lean production flow when a special or custom job requires a changed process, then reactivate the version. Questions to ask include how often flows change and who documents the revised process. Listen for indicators such as new or unique production requests, one-off custom jobs, or analysis of the current flow before changes are made.

Test cases:

- `70.30.020.300.100.100` Modify a production flow version — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.020.300.100.200` Reactivate the production flow version — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Modify the production flow in Dynamics 365 Business Central (70.30.020.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

To convert material into produced end items, production resources, such as bills of material, routings, machine operators, and machinery must be set up in the system.

### Modify the route or resources for a production or batch order in Dynamics 365 Supply Chain Management (70.30.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdRoute
- Functional area: Functional areas > Operations > Production > Production planning

This scenario is in scope, but primarily handled manually. Labor and resource allocation is adjusted based on job requirements, with supervisors assigning hours and resources as needed. Route changes are not systematically managed in Dynamics 365, but resource adjustments occur as part of manual production management.

#### Modify the route or resources for a production or batch order in Dynamics 365 Supply Chain Management (70.30.020.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdRoute
- Functional area: Functional areas > Operations > Production > Production planning

On the route of a production order, change an operation, its resource requirement, or its times when labor and resource allocation must be adjusted for the job. Questions to ask include how supervisors assign hours and resources and whether route changes are one-offs on the order or pushed back to the master route. Listen for indicators such as manual resource assignment, changes made only on the order route, or adjustments driven by available labor.

Test cases:

- `70.30.020.400.100.100` Change a route operation resource on the order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.020.400.100.200` View the order route — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Modify the Route/resources in Dynamics 365 Business Central (70.30.020.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Using production routing  as part of manufacturing

### Reverse a step in a production or batch order in Dynamics 365 Supply Chain Management (70.30.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableProd
- Functional area: Functional areas > Operations > Production > Production planning

#### Reverse a step in a production or batch order in Dynamics 365 Supply Chain Management (70.30.020.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableProd
- Functional area: Functional areas > Operations > Production > Production planning

From the production order journals, reverse a posted step such as a picking-list, route-card, or report-as-finished posting to correct a mistake, using the journal reversal so inventory and cost transactions are undone. Questions to ask include which steps are most often reversed and what approval a reversal needs. Listen for indicators such as frequent posting corrections, mis-scanned quantities, or a need to fully back out a step before re-posting.

Test cases:

- `70.30.020.500.100.100` Reverse a posted production journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.020.500.100.200` View the reversed step — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reverse a step in a production order in Dynamics 365 Business Central (70.30.020.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Production planning

Using Production order tracking

## Consume materials (70.30.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.2 Produce/Assemble product
- Functional area: Business process catalog > Plan to produce

Consuming materials in Dynamics 365 finance and operations apps means recording the use of raw materials against production orders as work progresses.

### Consume materials automatically based on the flushing principle in Dynamics 365 Supply Chain Management (70.30.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Configure automatic material consumption by flushing principle in Dynamics 365 Supply Chain Management (70.30.030.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Production control parameters and the component flushing principle, configure how components are automatically backflushed when a production order is started or reported as finished so consumption posts without manual entry. Questions to ask include which components are auto-consumed versus hand-picked and whether backflush timing should be at start or at report-as-finished. Listen for indicators such as high-volume standard components, reluctance to enter picking-list journals manually, or a mix of flushed and manually consumed materials.

Test cases:

- `70.30.030.100.100.100` Configure automatic consumption posting — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.100.100.200` View the consumption parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Automatically based on flushing principle in Dynamics 365 Business Central (70.30.030.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

You can define different flushing strategies, to automate registering of consumption of components.

### Consume materials automatically based on IoT sensor integration in Dynamics 365 Supply Chain Management (70.30.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Consume materials automatically based on IoT sensor integration in Dynamics 365 Supply Chain Management (70.30.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Production > Manufacturing

With sensor-based integration, material consumption is posted automatically from equipment signals rather than manual journals, governed by the production control posting settings. Questions to ask include which lines are sensor-instrumented and how signal reliability is handled. Listen for indicators such as connected equipment, automated meter or scale reads, or a goal to eliminate manual consumption entry on instrumented lines.

Test cases:

- `70.30.030.200.100.100` Configure posting for sensor-driven consumption — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.200.100.200` View the posting configuration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Consume materials in a kanban supermarket in Dynamics 365 Supply Chain Management (70.30.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Kanbans > Kanban board for process jobs
- Menu item: $mi=KanbanBoardProcess
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Consume materials in a kanban supermarket in Dynamics 365 Supply Chain Management (70.30.030.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Kanbans > Kanban board for process jobs
- Menu item: $mi=KanbanBoardProcess
- Functional area: Functional areas > Operations > Production > Manufacturing

On the kanban board for process jobs, register the pick and completion of kanbans so supermarket components are consumed as the lean flow pulls them. Questions to ask include how supermarkets are replenished and who registers kanbans. Listen for indicators such as fixed replenishment quantities, visual pull signals, or component consumption tied to kanban completion rather than orders.

Test cases:

- `70.30.030.300.100.100` Register a kanban pick and completion — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.300.100.200` View the kanban status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Consume materials manually through a production picking list journal in Dynamics 365 Supply Chain Management (70.30.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTablePickList
- Functional area: Functional areas > Operations > Production > Manufacturing

Manual recording of material consumption, with materials picked for production and later entered into the system, often using paper-based processes and manual data entry

#### Consume materials manually through a production picking list journal in Dynamics 365 Supply Chain Management (70.30.030.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTablePickList
- Functional area: Functional areas > Operations > Production > Manufacturing

From the production order, create and post a picking list journal to record material consumption that was picked to the floor, often replacing paper-based picking and manual data entry. Questions to ask include how picked quantities reach the system and how timely the entry is. Listen for indicators such as paper pick lists, batch entry at shift end, or reconciliation gaps between physical picks and system postings.

Test cases:

- `70.30.030.400.100.100` Create a picking list journal for a production order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.400.100.200` Post the picking list journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.400.100.300` View the posted picking list journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually through a production picking list journal in Dynamics 365 Business Central (70.30.030.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Using warehousing functions along with Production orders to pick quantities for production

### Pick dispensed production material through the production dispensing ticket in Dynamics 365 Supply Chain Management (70.30.030.450)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=PmfDispensing
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Pick dispensed production material through the production dispensing ticket in Dynamics 365 Supply Chain Management (70.30.030.450.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=PmfDispensing
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the production dispensing ticket, register the dispensed quantities of controlled materials so process manufacturing consumption reflects dispensed amounts. Questions to ask include which materials require controlled dispensing and how weigh-and-dispense is recorded. Listen for indicators such as regulated or hazardous ingredients, scale-based dispensing, or lot-controlled process materials.

Test cases:

- `70.30.030.450.100.100` Create a dispensing picking list — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.450.100.200` Register dispensed quantities — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.450.100.300` View the dispensing ticket — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pick production materials through the warehouse management mobile device in Dynamics 365 Supply Chain Management (70.30.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Pick production materials through the warehouse management mobile device in Dynamics 365 Supply Chain Management (70.30.030.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

Workers use a warehouse management mobile device menu item to pick and register materials for a production order from the floor. Questions to ask include how production picks are directed on the device and whether license plates or locations are scanned. Listen for indicators such as directed work, warehouse-controlled production picking, or scanning at the point of pick.

Test cases:

- `70.30.030.500.100.100` Pick production materials on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.500.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pick production through the WMS mobile device in Dynamics 365 Business Central (70.30.030.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Using warehousing functions along with Assembly orders to pick quantities for production

### Pick production materials through the manufacturing execution device in Dynamics 365 Supply Chain Management (70.30.030.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Manufacturing execution device
- Menu item: $mi=JmgTerminalPick
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Pick production materials through the manufacturing execution device in Dynamics 365 Supply Chain Management (70.30.030.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Manufacturing execution device
- Menu item: $mi=JmgTerminalPick
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use the manufacturing execution device to register material picks for the job they are working on so consumption is captured at the terminal. Questions to ask include which materials are picked at the MES device and how operators identify the job. Listen for indicators such as terminal-based consumption, per-operation picking, or floor entry without a desktop client.

Test cases:

- `70.30.030.600.100.100` Pick production materials on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.600.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure configure production floor execution in Dynamics 365 Supply Chain Management (70.30.030.600.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Manufacturing execution > Configure production floor execution
- Menu item: JmgProductionFloorExecutionConfigurationV2
- Functional area: Functional areas > Operations > Production > Manufacturing

Use the captured Configure production floor execution page to create and configure configure production floor execution in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.30.030.600.710.100` Create configure production floor execution — Perform the profile-supported operation: Create configure production floor execution. Use only captured controls for Configure production floor execution.
- `70.30.030.600.710.200` 0 — Perform the profile-supported operation: 0. Use only captured controls for Configure production floor execution.
- `70.30.030.600.710.300` Cleanup client configurations — Perform the profile-supported operation: Cleanup client configurations. Use only captured controls for Configure production floor execution.
- `70.30.030.600.710.400` Design tabs — Perform the profile-supported operation: Design tabs. Use only captured controls for Configure production floor execution.
- `70.30.030.600.710.500` Add — Perform the profile-supported operation: Add. Use only captured controls for Configure production floor execution.

### Pick production materials through the job card terminal in Dynamics 365 Supply Chain Management (70.30.030.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card terminal
- Menu item: $mi=JmgTerminalPick
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Pick production materials through the job card terminal in Dynamics 365 Supply Chain Management (70.30.030.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card terminal
- Menu item: $mi=JmgTerminalPick
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use the job card terminal to register material picks against the production job so consumption is recorded from the terminal. Questions to ask include which operations require terminal picking and how the terminal lists available jobs. Listen for indicators such as badge sign-in, a per-resource job list, or picking tied to clocking on an operation.

Test cases:

- `70.30.030.700.100.100` Pick production materials on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.700.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Pick through the old job card terminal in Dynamics 365 Business Central (70.30.030.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Using warehousing functions along with Assembly orders to pick quantities for production

### Report scrap materials in Dynamics 365 Supply Chain Management (70.30.030.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTablePickList
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report scrap materials in Dynamics 365 Supply Chain Management (70.30.030.800.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTablePickList
- Functional area: Functional areas > Operations > Production > Manufacturing

From the production order picking list journal, record scrapped material quantities so wasted components are consumed and reflected in cost. Questions to ask include how scrap is identified and whether reasons are captured. Listen for indicators such as recurring scrap on specific components, rework loops, or a need to separate scrap from good consumption for costing.

Test cases:

- `70.30.030.800.100.100` Create a picking list journal for a production order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.800.100.200` Post the picking list journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.030.800.100.300` View the posted picking list journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Report scrap materials in Dynamics 365 Business Central (70.30.030.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Scrap can be tracked using the output journal

## Consume resources (70.30.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.2.2 Execute detailed line schedule
- Functional area: Business process catalog > Plan to produce

Consuming resources refers to logging labor hours and machine usage against production orders.

### Consume resources manually using the job card journal in Dynamics 365 Supply Chain Management (70.30.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableJobCard
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Consume resources manually using the job card journal in Dynamics 365 Supply Chain Management (70.30.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableJobCard
- Functional area: Functional areas > Operations > Production > Manufacturing

From the production order, create and post a job card journal to record labor and machine time consumed against operations. Questions to ask include how hours are captured and whether they must reconcile to payroll. Listen for indicators such as manual timesheets, shift premiums, or time recorded per operation rather than per order.

Test cases:

- `70.30.040.100.100.100` Create a job card journal for a production order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.100.100.200` Post the job card journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.100.100.300` View the posted job card journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually using job card journal in Dynamics 365 Business Central (70.30.040.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

From the Project Card page, you can open the Project Planning Lines page to review and record use on various parts of your project. This information is automatically updated when you modify and transfer information between projects and project journals or project invoices.

### Consume resources manually using the route card journal in Dynamics 365 Supply Chain Management (70.30.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableRouteCard
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Consume resources manually using the route card journal in Dynamics 365 Supply Chain Management (70.30.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableRouteCard
- Functional area: Functional areas > Operations > Production > Manufacturing

From the production order, create and post a route card journal to record operation progress, hours, and good and error quantities by route operation. Questions to ask include how operation completion is reported and whether quantities are confirmed at each step. Listen for indicators such as operation-by-operation reporting, quantity confirmation per step, or route-based time capture.

Test cases:

- `70.30.040.200.100.100` Create a route card journal for a production order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.200.100.200` Post the route card journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.200.100.300` View the posted route card journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually using route card journal in Dynamics 365 Business Central (70.30.040.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Manufacturing companies use routings to visualize and direct the manufacturing process.

### Record indirect production activities in Dynamics 365 Supply Chain Management (70.30.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableJobCard
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Record indirect production activities in Dynamics 365 Supply Chain Management (70.30.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdJournalTableJobCard
- Functional area: Functional areas > Operations > Production > Manufacturing

From the production order job card journal, record indirect activities such as setup, cleaning, or maintenance time that is not direct run time but must be costed to production. Questions to ask include which indirect activities are tracked and how they are distinguished from run time. Listen for indicators such as significant setup or changeover time, cleaning between batches, or a need to cost non-run activities.

Test cases:

- `70.30.040.300.100.100` Create a job card journal for a production order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.300.100.200` Post the job card journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.300.100.300` View the posted job card journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record labor for lean manufacturing production flows in Dynamics 365 Supply Chain Management (70.30.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Registrations
- Menu item: $mi=JmgJobRegistration
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Record labor for lean manufacturing production flows in Dynamics 365 Supply Chain Management (70.30.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Registrations
- Menu item: $mi=JmgJobRegistration
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use lean job registration to record labor time against lean production flow activities so time is captured without discrete production orders. Questions to ask include how lean labor is attributed and whether time ties to activities or products. Listen for indicators such as takt-based flows, labor recorded against value streams, or registration outside the order model.

Test cases:

- `70.30.040.400.100.100` Record lean labor on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.400.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record labor for lean manufacturing production flows in Dynamics 365 Business Central (70.30.040.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Setup work centrals for manufacturing

### Consume resources using the job card terminal in Dynamics 365 Supply Chain Management (70.30.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card terminal
- Menu item: $mi=JmgTerminalJobCard
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Consume resources using the job card terminal in Dynamics 365 Supply Chain Management (70.30.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card terminal
- Menu item: $mi=JmgTerminalJobCard
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use the job card terminal to clock time and register resource consumption against production jobs from the shop floor. Questions to ask include how operators start and stop jobs and how breaks are handled. Listen for indicators such as clock-on/clock-off, terminal-based time capture, or a job list per resource.

Test cases:

- `70.30.040.500.100.100` Register resource consumption on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.500.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Consume resources using the manufacturing execution device in Dynamics 365 Supply Chain Management (70.30.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Manufacturing execution device
- Menu item: $mi=JmgTerminalMES
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Consume resources using the manufacturing execution device in Dynamics 365 Supply Chain Management (70.30.040.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Manufacturing execution device
- Menu item: $mi=JmgTerminalMES
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use the manufacturing execution device to register time and resource consumption on the jobs they are running. Questions to ask include which resources report at the MES device and how consumption maps to operations. Listen for indicators such as terminal-based registration, per-operation resource capture, or floor entry replacing desktop journals.

Test cases:

- `70.30.040.600.100.100` Register resource consumption on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.600.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record production resource consumption in Dynamics 365 Business Central (70.30.040.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

The Manufacturing execution module is intended primarily for manufacturing companies. It can be used to register time and item consumption on production jobs or projects.

### Consume resources using the warehouse management mobile device in Dynamics 365 Supply Chain Management (70.30.040.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Consume resources using the warehouse management mobile device in Dynamics 365 Supply Chain Management (70.30.040.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

Workers use a warehouse management mobile device menu item to register resource-related consumption for a production order from the floor. Questions to ask include which resource registrations occur on the mobile device and how they map to the order. Listen for indicators such as warehouse-controlled production, device scanning, or consumption captured away from a desktop client.

Test cases:

- `70.30.040.700.100.100` Register resource consumption on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.040.700.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Using warehouse mobile device in Dynamics 365 Business Central (70.30.040.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Use mobile devices to read various types of barcodes for inventory & Production controls

## Report production output (70.30.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.2 Produce/Assemble product
- Functional area: Business process catalog > Plan to produce

Reporting production output in Dynamics 365 finance and operations apps involves marking production orders as complete, recording finished goods, and updating inventory.

### Record production output automatically from IoT sensor integration in Dynamics 365 Supply Chain Management (70.30.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Record production output automatically from IoT sensor integration in Dynamics 365 Supply Chain Management (70.30.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Production > Manufacturing

With sensor-based integration, report-as-finished output is posted automatically from equipment signals instead of manual RAF journals, governed by the production control posting settings. Questions to ask include which lines report output via sensors and how good versus scrap is distinguished. Listen for indicators such as connected counters or scales, automated completion signals, or a goal to eliminate manual output entry on instrumented lines.

Test cases:

- `70.30.050.100.100.100` Configure posting for sensor-driven output — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.100.100.200` View the output posting configuration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record production output manually through Report as Finished (RAF) journal in Dynamics 365 Supply Chain Management (70.30.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

This scenario is in scope. The process described involves manually reporting production completion, closing shop orders, and updating inventory, which aligns with the RAF journal approach in Dynamics 365

#### Record production output manually through the report as finished (RAF) journal in Dynamics 365 Supply Chain Management (70.30.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Report as finished journal (ProdJournalTableReportFinish), create a journal by journal name and add a line for the produced item with its Good quantity and to warehouse, then Post to record completed output, close the shop-order step, and increase finished-goods inventory. The journal header grid shows Journal, Name, Journal type, Description, Lines, Posted, and Production. Questions to ask include when output is reported and how completion is confirmed. Listen for indicators such as manual completion reporting, shop-order closeout at shift end, or inventory updated only after RAF posting.

Test cases:

- `70.30.050.200.100.100` Create a report as finished journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.200.100.200` Add output and post the RAF journal — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.200.100.300` View the posted RAF journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record catch weights for batch orders in Dynamics 365 Supply Chain Management (70.30.050.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Record catch weights for batch orders in Dynamics 365 Supply Chain Management (70.30.050.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Report as finished journal (ProdJournalTableReportFinish), create a journal by journal name and add a line for a catch-weight item, entering both the reported Good quantity (nominal) and the actual catch weight before you Post so nominal and actual quantities are both captured. The journal header grid shows Journal, Name, Journal type, Description, Lines, Posted, and Production. Questions to ask include which items are catch-weight and how the weighed quantity is captured. Listen for indicators such as variable-weight products, scale readings at completion, or dual-unit inventory.

Test cases:

- `70.30.050.300.100.100` Create a report as finished journal for a catch-weight item — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.300.100.200` Enter the catch weight and post — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.300.100.300` View the posted catch weight — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record catch weights for production in Dynamics 365 Business Central (70.30.050.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Can use receipts, production and or shipments

### Report by-products for batch orders in Dynamics 365 Supply Chain Management (70.30.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report by-products for batch orders in Dynamics 365 Supply Chain Management (70.30.050.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Report as finished journal (ProdJournalTableReportFinish), create a journal by journal name and add a line for the by-product produced as a residual of the process — with its Good quantity and receiving warehouse — then Post so the by-product is received into inventory alongside the primary output. The journal header grid shows Journal, Name, Journal type, Description, Lines, Posted, and Production. Questions to ask include which by-products have value and how they are received or costed. Listen for indicators such as recyclable or saleable residuals, planned by-product yields, or by-products entering stock at completion.

Test cases:

- `70.30.050.400.100.100` Create a report as finished journal for a batch order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.400.100.200` Report the by-product and post — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.400.100.300` View the reported by-product — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Report by products in Dynamics 365 Business Central (70.30.050.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

By-products are materials of value that are produced as a residual of, or incidental to, the production process. By-products can be recycled, sold as is, or used for other purposes. You can set up by-products to contribute costs, burden, to the overall production process.

### Report co-products for batch orders in Dynamics 365 Supply Chain Management (70.30.050.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report co-products for batch orders in Dynamics 365 Supply Chain Management (70.30.050.500.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Report as finished journal (ProdJournalTableReportFinish), create a journal by journal name and add a line for each co-product produced alongside the primary output — each with its Good quantity and receiving warehouse — then Post so every co-product is received and costed. The journal header grid shows Journal, Name, Journal type, Description, Lines, Posted, and Production. Questions to ask include which co-products are produced together and how cost is allocated among them. Listen for indicators such as planned co-product families, cost apportionment rules, or multiple saleable outputs per batch.

Test cases:

- `70.30.050.500.100.100` Create a report as finished journal for a batch order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.500.100.200` Report the co-products and post — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.500.100.300` View the reported co-products — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Report co products in Dynamics 365 Business Central (70.30.050.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Co-products are desirable secondary goods that are generated during the manufacturing process and can be sold or reused profitably. They might also be products that are usually manufactured together or sequentially because of product or process similarities. Although co-products are usually planned, desirable outputs from the manufacturing process, they can also be used as ingredients in other production processes.

### Report damage or error quantities for production in Dynamics 365 Supply Chain Management (70.30.050.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report damage or error quantities for production in Dynamics 365 Supply Chain Management (70.30.050.600.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Report as finished journal (ProdJournalTableReportFinish), create a journal by journal name and, on the produced item's line, enter the Error quantity separately from the Good quantity before you Post so damaged or scrapped output is reflected in yield and cost. The journal header grid shows Journal, Name, Journal type, Description, Lines, Posted, and Production. Questions to ask include how error quantities are identified and whether reasons are captured. Listen for indicators such as first-pass yield tracking, defect reasons, or a need to separate good and error output for costing.

Test cases:

- `70.30.050.600.100.100` Create a report as finished journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.600.100.200` Enter good and error quantities and post — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.600.100.300` View the reported error quantity — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Report damage or error quantities for production in Dynamics 365 Business Central (70.30.050.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Production reporting in Business Central allows production and business professionals to get insights and statistics about current and past production activities.

### Report production output by using the job card terminal in Dynamics 365 Supply Chain Management (70.30.050.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card terminal
- Menu item: $mi=JmgTerminalReportFinished
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report production output by using the job card terminal in Dynamics 365 Supply Chain Management (70.30.050.700.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Job card terminal
- Menu item: $mi=JmgTerminalReportFinished
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use the job card terminal to report completed output for the job so finished quantities are captured from the terminal. Questions to ask include how good versus scrap is reported at the terminal and how completion is confirmed. Listen for indicators such as terminal-based completion, per-operation output reporting, or floor entry without a desktop client.

Test cases:

- `70.30.050.700.100.100` Report production output on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.700.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Using job card terminal in Dynamics 365 Business Central (70.30.050.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Project Card can be used

### Report production output by using the manufacturing execution device in Dynamics 365 Supply Chain Management (70.30.050.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Manufacturing execution device
- Menu item: $mi=JmgTerminalMES
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report production output by using the manufacturing execution device in Dynamics 365 Supply Chain Management (70.30.050.800.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Manufacturing execution device
- Menu item: $mi=JmgTerminalMES
- Functional area: Functional areas > Operations > Production > Manufacturing

Operators use the manufacturing execution device to report completed output for the job so finished quantities are captured at the device. Questions to ask include which output is reported at the MES device and how it maps to the order. Listen for indicators such as terminal-based completion, automated counts, or output entry replacing desktop RAF journals.

Test cases:

- `70.30.050.800.100.100` Report production output on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.800.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Report production output in Dynamics 365 Business Central (70.30.050.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

Having the ability to manufacturer products using BC allows the end user to use Bill of Materials to capture both material and labor usage.

### Report production output by using the warehouse management device in Dynamics 365 Supply Chain Management (70.30.050.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report production output by using the warehouse management device in Dynamics 365 Supply Chain Management (70.30.050.900.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Warehouse management mobile device
- Menu item: $mi=WHSRFMenuItem
- Functional area: Functional areas > Operations > Production > Manufacturing

Workers use a warehouse management mobile device menu item to report production output and put finished goods away from the floor. Questions to ask include how output is reported on the device and whether put-away is directed. Listen for indicators such as warehouse-controlled production, scanning of finished license plates, or output captured at the point of completion.

Test cases:

- `70.30.050.900.100.100` Report production output on the device — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.050.900.100.200` View the device result on the order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Using WMS device in Dynamics 365 Business Central (70.30.050.901)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/srb/working-with-contracts/price-update

Advanced Warehousing could be used

## Subcontract production (70.30.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.2 Produce/Assemble product
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-outsource-production-operations-overview

Subcontracting production in Dynamics 365 finance and operations apps covers sending parts of production (e.g., heat treating, powder coating) to external vendors, managing requisitions, RFQs, and purchase orders.

### Subcontract materials during production in Dynamics 365 Supply Chain Management (70.30.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Subcontract materials during production in Dynamics 365 Supply Chain Management (70.30.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

On the All purchase orders page, create and process a subcontract purchase order that sends production materials to an external vendor for an outsourced step, then receive the returned work. Questions to ask include which steps are outsourced and how the vendor and materials are tracked. Listen for indicators such as heat treating or coating sent out, materials shipped to a vendor, or subcontract steps embedded in the route.

Test cases:

- `70.30.060.100.100.100` Create a subcontract purchase order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.060.100.100.200` Receive the subcontracted work — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.060.100.100.300` View the subcontract purchase order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Subcontract services using production in Dynamics 365 Supply Chain Management (70.30.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

Subcontracting services for production in Dynamics 365 finance and operations apps is in scope for sending parts of production (e.g., heat treating, powder coating) to external vendors, managing requisitions, RFQs, and purchase orders. This is in scope, with established vendor relationships and occasional need for new vendor selection, quote management, and PO issuance.

#### Subcontract services during production in Dynamics 365 Supply Chain Management (70.30.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

On the All purchase orders page, create and process a subcontract purchase order for an outsourced production service linked to a route operation, managing pricing and lead time with the vendor. Questions to ask include which services are outsourced and how requisitions and pricing are agreed. Listen for indicators such as external heat treating or powder coating, service items tied to route steps, or preferred subcontract vendors with agreed rates.

Test cases:

- `70.30.060.200.100.100` Create a subcontract service purchase order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.060.200.100.200` Receive the subcontracted service — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.060.200.100.300` View the subcontract service purchase order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Record production costs (70.30.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.2 Produce/Assemble product
- Functional area: Business process catalog > Plan to produce

Recording production costs in Dynamics 365 finance and operations apps means capturing material, labor, and overhead costs for each production order, supporting cost analysis and financial reporting.

### End production and use approximate costs (backflush costing) in Dynamics 365 Supply Chain Management (70.30.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

#### Calculate backflush costing for lean manufacturing in Dynamics 365 Supply Chain Management (70.30.070.100.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Manufacturing accounting > Backflush costing calculation
- Menu item: &mi=Display:LeanCosting
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/backflush-costing

Configure and maintain Cost management > Manufacturing accounting > Backflush costing calculation for the parent scenario.

Test cases:

- `70.30.070.100.010.100` View backflush costing calculation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.070.100.010.200` Calculate production flow period costing — Test type: Action. Starts from the Dynamics 365 home page; each step is one click.

#### End production and use approximate (backflush) costs in Dynamics 365 Supply Chain Management (70.30.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

On the All production orders page, run the End process to complete the order using approximate backflush costs so the order can be closed quickly with estimated resource and overhead costs. Questions to ask include when orders are ended and whether approximate costs are acceptable before month-end. Listen for indicators such as rapid shop-order closeout, reliance on estimated costs for speed, or actual cost adjustment deferred to a later run.

Test cases:

- `70.30.070.100.100.100` End a production order with backflush costs — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.070.100.100.200` View the ended order and WIP — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record costs through an integration with Dynamics 365 Supply Chain Management and a third-party system (70.30.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

#### Record production costs through an integration with a third-party system in Dynamics 365 Supply Chain Management (70.30.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

When execution and costing occur in a third-party system, production costs are brought back to the production order through an integration so the order can be ended with the imported costs. Questions to ask include which cost elements come from the external system and how the integration reconciles them. Listen for indicators such as a shop-floor or MES system of record, imported cost transactions, or the order ended only after external costs land.

Test cases:

- `70.30.070.200.100.100` End a production order with integrated costs — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.070.200.100.200` View the posted integrated costs — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### End product and record actual costs in Dynamics 365 Supply Chain Management (70.30.070.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

This scenario is in scope for closing shop orders and recording actual material and labor costs, which aligns with the standard actual cost recording in Dynamics 365.

#### End production and record actual costs in Dynamics 365 Supply Chain Management (70.30.070.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

On the All production orders page, run the End process using actual material and labor costs to close the shop order and post the true cost of the order. Questions to ask include when actual costs are available and how variances are reviewed. Listen for indicators such as month-end shop-order closeout, actual cost reporting requirements, or variance analysis against estimates.

Test cases:

- `70.30.070.300.100.100` End a production order with actual costs — Test type: Process. Starts from the Dynamics 365 home page; each step is one click.
- `70.30.070.300.100.200` View the costed production order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
