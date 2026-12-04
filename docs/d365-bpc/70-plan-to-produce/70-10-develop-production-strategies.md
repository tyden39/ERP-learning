# Develop production strategies (70.10.000.000)

End-to-end process: **Plan to produce** (70.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.1 Plan for and align supply chain resources
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-define-production-strategies

This process area includes the processes that establish how the organization intends to run, measure, and account for production. By taking the time to map and analyze production processes, the organization can make better decisions based on real data.

This process area should be implemented whenever any other production processes are implemented. For implementations that include Dynamics 365 Finance and Supply Chain Management, production and other supply chain processes are often part of a second phase. Alternatively, all processes are implemented at once.


## Develop production processes (70.10.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.1.1.7 Define production process
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-track-production-costs-overview

### Define Units of measures (UOMs), tolerances, and so on in Dynamics 365 Supply Chain Management (70.10.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Units of measure > Units
- Menu item: $mi=UnitOfMeasure
- Functional area: Functional areas > Operations > Item management

Establishing UOMs and tolerances ensures consistency in inventory, production, and costing. In Dynamics 365 SCM, this involves configuring product-specific UOMs (e.g., pieces, gallons) and setting acceptable tolerances for quality and quantity.   Review current manual processes for tracking quantities and quality (e.g., manual time sheets, visual inspections) and standardize them in Dynamics 365 SCM by defining UOMs for all products and setting tolerances for key materials and finished goods.

#### Define units of measure and conversions in Dynamics 365 Supply Chain Management (70.10.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Units of measure > Units
- Menu item: $mi=UnitOfMeasure
- Functional area: Functional areas > Operations > Item management

On the Units page (Units master, caption "Units"), create the units of measure and unit conversions used by production and inventory so quantities are consistent across BOMs, formulas, and journals — each unit carries a Symbol, Description, and Unit class, and the Unit conversions button defines how quantities translate between units. Questions to ask include which measurement bases the plant records output in and where dual units or catch weight apply. Listen for indicators such as recipes expressed in volume but stocked in each, or suppliers quoting in a different unit than production consumes.

Test cases:

- `70.10.010.100.100.100` Create a unit of measure — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.100.100.200` Define a unit conversion — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.100.100.300` View a unit of measure — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define Units of measures (UOMs), tolerances, and so on in Dynamics 365 Business Central (70.10.010.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management

Unit of Measures are handled through the inventory item setup

### Determine if a product should use Lean, Discrete, or Process manufacturing in Dynamics 365 Supply Chain Management (70.10.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: $mi=EcoResProductPerCompanyListPage
- Functional area: Functional areas > Operations > Item management > Product information management

Selecting the right manufacturing type (Lean, Discrete, Process) in Dynamics 365 SCM aligns system functionality with production realities. Analyze product and process characteristics discussed (e.g., custom fabrication, encapsulation, specials) to decide the best fit.  Use : Lean for repetitive, flow-based work; Discrete for distinct items/orders;  Process for batch/continuous production. Map current workflows to Dynamics 365 SCM manufacturing types for each product line.

#### Set the production type on a released product in Dynamics 365 Supply Chain Management (70.10.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Products > Released products
- Menu item: $mi=EcoResProductPerCompanyListPage
- Functional area: Functional areas > Operations > Item management > Product information management

On the released product, use the Engineer FastTab to set the Production type (Lean, BOM/Discrete, or Formula/Process) that determines which manufacturing capabilities apply. Questions to ask include how each product family is actually built and whether any items follow a recipe with co-products or by-products. Listen for indicators such as continuous or batch processing, yield variability, or takt-based flow that point to process versus discrete versus lean.

Test cases:

- `70.10.010.200.100.100` Set the production type on a product — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.200.100.200` View the production type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain circulating card in Dynamics 365 Supply Chain Management (70.10.010.200.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Lean manufacturing > Circulating cards
- Menu item: KanbanCirculatingCards
- Functional area: Functional areas > Operations > Item management > Product information management

Use the captured Circulating cards surface to maintain circulating card configuration within Product information management. The profile confirms the menu route, visible command buttons, grid columns, and any captured tabs; steps stop where dialogs or confirmations were not inspected.

Test cases:

- `70.10.010.200.510.100` View circulating card — Prerequisite: open the cached Circulating cards profile evidence and use only the captured controls. Verify one concrete objective: view circulating card; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.
- `70.10.010.200.510.200` Delete circulating card — Prerequisite: open the cached Circulating cards profile evidence and use only the captured controls. Verify one concrete objective: delete circulating card; stop at captured boundaries without inferring uncaptured dialog continuation, validation, persistence, or downstream business outcomes.

### Determine if a product should us Lean, Discrete, or Process manufacturing in Dynamics 365 Business Central (70.10.010.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management > Engineering

Process manufacturing is associated with formulas and manufacturing recipes, in contrast with discrete manufacturing, which uses discrete units, and bills of materials. Process manufacturing is used in manufacturing environments where production is completed in batch or semi-continuous processes.

### Determine where production will be run in Dynamics 365 Supply Chain Management (70.10.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory breakdown > Sites
- Menu item: $mi=InventSite
- Functional area: Functional areas > Operations > Item management > Engineering

Deciding production locations (sites, warehouses, work centers) in Dynamics 365 SCM ensures proper resource allocation and inventory management. Determine locations where Fabrication and encapsulation occur, including subcontracting steps. Set up production sites and work centers in Dynamics 365 SCM to match real-world locations, ensuring materials and finished goods are tracked accurately across internal and external facilities

#### Define sites and warehouses where production runs in Dynamics 365 Supply Chain Management (70.10.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory breakdown > Sites
- Menu item: $mi=InventSite
- Functional area: Functional areas > Operations > Item management > Engineering

On the Sites page (caption "Sites"), define the manufacturing sites — and the warehouses attached to each — that represent where production is performed so orders, resources, and inventory are anchored to a location; New creates a site and its warehouses are maintained on the site. Questions to ask include how many physical plants operate and whether resources and inventory are shared across them. Listen for indicators such as multiple legal entities per plant, inter-site transfers, or site-specific calendars and resources.

Test cases:

- `70.10.010.300.100.100` Create a site — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.300.100.200` Attach a warehouse to the site — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.300.100.300` View a site — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure production units in Dynamics 365 Supply Chain Management (70.10.010.300.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production > Production units
- Menu item: &mi=Display:ProdUnitTable
- Functional area: Functional areas > Operations > Item management > Engineering

Create production units and set their captured site, name, and warehouse controls. During discovery, ask how Input warehouse, Output warehouse, and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Input warehouse, missing ownership, or dependencies that require a separate design decision.

Maintain the production-unit header through the captured editable controls, requiring an existing Site for Create and using explicit caller selectors. Name and input/output warehouses remain optional. Distinguish Overview1 editable inputs from GridReadOnlyOverview1 observations. Validate exact saved header values; do not treat header maintenance as resource-group membership editing or automatic changes to existing orders.

Test cases:

- `70.10.010.300.200.100` Create a production unit — Create one production-unit header using the captured controls. Require approved company, exact caller production-unit selector, existing Site, approved optional assignments and collision preflight before New. Product optional Production unit input remains distinct from this safe selector rule. Set only supplied optionals, Save once and independently compare identity/Site plus supplied fields. Compatibility profile Create is the same operation, never a second write.
- `70.10.010.300.200.200` Update production unit header — Update the already source-authored Name/input/output warehouse fields on an exact existing production unit. Explicit approved company and unit selector, before-images and at least one approved changed field are prerequisites. Do not change unit identity or Site; no Hierarchy membership editor is inferred. Save once and compare supplied changes plus omitted-field before-images.
- `70.10.010.300.200.300` Validate production-unit context with existing resource groups — For exact existing @productionUnit/@company, inspect its Site and optional warehouse context, then validate every caller-approved representative existing group through the separately owned resource-group production-unit procedure. Request assignment only when explicitly authorized and different. Keep expected group Site/warehouse context separately approved; unit defaults do not automatically overwrite group fields. Return exact observations/discrepancies. Do not create groups, change this unit's header, invoke broad resource-group Update or claim existing orders/reservations changed.

### Determine where production will be run in Dynamics 365 Business Central (70.10.010.301)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management > Engineering

This process area includes the processes that establish how the organization intends to run, measure, and account for production. By taking the time to map and analyze production processes, the organization can make better decisions based on real data.

### Create production flows for lean manufacturing in Dynamics 365 Supply Chain Management (70.10.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Production flows
- Menu item: $mi=LeanProductionFlow
- Functional area: Functional areas > Operations > Item management > Engineering

Production flows in Dynamics 365 SCM define the sequence and timing of activities for Lean manufacturing, supporting kanban and pull systems. Identify repetitive, flow-based processes (e.g., standard encapsulation) and configure Lean production flows in Dynamics 365 SCM. Use kanban boards and automated triggers to replace manual paper-based tracking, improving visibility and reducing delays

#### Create a production flow for lean manufacturing in Dynamics 365 Supply Chain Management (70.10.010.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Production flows
- Menu item: $mi=LeanProductionFlow
- Functional area: Functional areas > Operations > Item management > Engineering

On the Production flows page, create a production flow and its version with the activities and kanban rules that model a lean value stream. Questions to ask include how work actually flows between cells and where inventory accumulates. Listen for indicators such as takt time targets, supermarket replenishment, or fixed sequences that suit a lean production flow.

Test cases:

- `70.10.010.400.100.100` Create a production flow — ### Create the production flow header  Required inputs: - `@flowName`: nonempty unique Name. - `@description`: explicit string. - `@valueStream`: existing operating unit of type Value stream in intended legal entity. - `@productionGroup`: existing exact production group.  Expected result: One independently verified header exists for the intended value stream and accounting production group.  - 1. Confirm the explicit legal entity has lean production parameters and time-class units, and that the supplied value stream and production group already exist. - 2. Go to Production control > Setup > Lean production flow > Production flows. Check that @flowName is not already present, then select New. - 3. Enter @flowName in the flow Name and @description in Description. In the operating-unit Name lookup select the exact @valueStream of type Value stream, not the unrelated flow-name input. - 4. In Production group select @productionGroup. The public procedure does not require a production flow model in this header; do not follow the existing task's unsupported model instruction or its LeanFlow1 example. - 5. Select Save once. Reopen Production flows, select @flowName, and compare Description, value-stream operating unit, legal-entity context and Production group. A header is not a configured version.
- `70.10.010.400.100.200` Activate a production flow version — ### Activate the selected draft production flow version  Required inputs: - `@flowName`: exact existing flow. - `@version`: exact version whose Plan status is Draft. - `@activate`: explicitly requested true; not implied by setup.  Expected result: The requested version's actual post-activation status is independently reported; operational throughput is untested.  - 1. Open Production flows and select exactly @flowName and @version. Confirm Plan status Draft and review its dates and activity-network validation results before activation. - 2. Only for the explicit activation request, select Activate, then OK as documented. Do not invent a separate confirmation or rerun activation after an uncertain response. - 3. Independently reopen the same version and read its actual Plan status and effective dates. Report the actual result, including errors or unchanged Draft status. - 4. Do not create a kanban, post production or release output to a warehouse to prove activation. Those are separate operational requests.
- `70.10.010.400.100.300` Add a production flow version — ### Create the production flow version and takt parameters  Required inputs: - `@flowName`: existing exact flow. - `@expiration`: optional explicit datetime. - `@unit`: existing cycle quantity unit. - `@taktUnit`: existing time-class unit. - `@averageTakt`: positive number. - `@quantityPerCycle`: positive number. - `@minimumTakt`: number <= average. - `@maximumTakt`: number >= average. - `@actualCycleDays`: explicit number of aggregation days.  Expected result: A version with verified dates, quantity/time units and takt parameters exists separately from its activities and activation.  - 1. Open exactly @flowName on Production flows and review existing versions/dates before adding one. For a later version, reconcile effective dates with the existing version; do not overwrite an active design. - 2. Select Add. Supply @expiration only when requested, then select OK. Identify the newly added version, retaining its actual identity and dates rather than assuming a version number. - 3. On that version set Unit, Takt unit, Average takt time and Quantity per cycle from the explicit input set. - 4. Expand Version details and set Minimum takt time, Maximum takt time and Period for actual cycle time (days). Require minimum <= average <= maximum. Do not substitute example takt quantities. - 5. Select Save. Independently reopen the same flow/version and compare each unit, takt value, period and effective/expiration date. Keep the version's actual plan status; creation does not imply activation.
- `70.10.010.400.100.400` Create a process activity in a draft production flow version — ### Define process activities in a draft version  Required inputs: - `@flowName`: exact flow. - `@version`: exact inactive/draft version. - `@activities`: explicit process definitions: name,processQuantity,workCell,updateOnHandReceipt,picking rows with itemNumber/warehouse/location/registerScrap,required Runtime and optional Queue time rows with time,unit,timeUnit,perQuantity.  Expected result: The requested process-activity definitions are independently readable within the correct draft version.  - 1. Select exactly the intended draft version of @flowName. Select Activities and Create new plan activity, then Next. - 2. Enter the requested Name, unique across all versions of that flow, and Process quantity for the process activity. Do not reuse the article's example values. Select Next. - 3. Select the exact Work cell. Set only the requested inventory-update choices according to the product/semifinished-product design; do not derive business choices from a checkbox's current state. - 4. Select Next to reach picking activities. Review the automatically created picking activity for the work cell input location. Only when requested, select Add for an explicit item-specific picking row; set Item number and select its exact Warehouse/location context. Set Register scrap from the explicit row input. Preserve the default input-location activity rather than guessing that it represents every item. - 5. Select Next to activity times. A Runtime is required; set Time, Unit, Time unit and Per quantity from the requested runtime row. Queue time is optional: maintain only explicitly requested queue-time rows using their own Time, Unit, Time unit and Per quantity. Runtime controls costing/throughput, not the capacity load derived from cycle time. - 6. Select Next, then Finish, and close the page as documented. If a required stage or field does not match that source, stop without guessing. - 7. Reopen Activities for the same flow/version, identify each newly requested activity by its unique Name, and compare work cell, process quantity, inventory-update choices and activity-time rows. Do not declare the flow network valid merely because an activity exists.
- `70.10.010.400.100.500` Create a transfer activity in a draft production flow version — ### Define transfer activities in a draft version  Required inputs: - `@flowName`: exact flow. - `@version`: exact draft version. - `@activities`: explicit transfer definitions: name,processQuantity,productType,from/to warehouse+location or replenishing/replenished work cells,inventory update choices,freightedBy,required Runtime and optional Queue time rows with time,unit,timeUnit,perQuantity.  Expected result: The requested material-transfer activities are independently readable; no transfer, picking or receiving has been executed.  - 1. Select the intended draft flow version, Activities > Create new plan activity > Next. - 2. Enter the unique activity Name, select Activity type Transfer, enter Process quantity and select Next. - 3. Select Replenishing/Replenished work cells only when supplied; they define source/output and target/input locations. Otherwise use the explicitly requested from/to warehouse and location values in the documented inventory stage. - 4. Set Product type and the requested inventory-update choices. A transfer does not change product type; distinguish finished and semifinished transfers without inventing inventory transactions. - 5. Select Next to define transfer locations. Select the intended Warehouse and Location for each displayed source/target context. Set Freighted by to the explicitly requested Shipper, Recipient or Carrier; do not copy the article's Shipper example as a default. A vendor-operated transfer requires the existing subcontracting agreement described by the source. - 6. Select Next. On activity times set the required Runtime row's Time, Unit, Time unit and Per quantity. Maintain an optional Queue time row only when explicitly supplied, with its own four values. - 7. Select Next, Finish and close the page as documented. Stop if a required stage lacks a matched documented field; do not choose defaults. - 8. Reopen the same version's Activities and compare each transfer activity's identity, locations, product type, inventory-update choices and time rows. Preserve the observed draft status.

#### Create and configure a default production flow in Dynamics 365 Supply Chain Management (70.10.010.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean production flow > Default production flow
- Menu item: &mi=BOMDefaultProductionFlow
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured New, exact profile fields, and Save controls to configure this setup surface. During discovery, ask who owns the values, which policy or planning decisions constrain them, and what dependencies require separate approval. Listen for conflicting definitions, missing ownership, duplicate setup, or site-specific exceptions.

Test cases:

- `70.10.010.400.200.100` Create a default production flow — Create a default production-flow assignment only through a verified writable editor. The retained BOMDefaultProductionFlow grid has explicitly noneditable Site, Item number, Quantity and Production flow fields; its displayed values support inspection, not this creation task.

#### Create and configure a production flow model in Dynamics 365 Supply Chain Management (70.10.010.400.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean production flow > Production flow models
- Menu item: &mi=LeanProductionFlowModel
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured New, exact profile fields, and Save controls to configure this setup surface. During discovery, ask who owns the values, which policy or planning decisions constrain them, and what dependencies require separate approval. Listen for conflicting definitions, missing ownership, duplicate setup, or site-specific exceptions.

Test cases:

- `70.10.010.400.300.100` Create a production flow model — Use only the captured New, exact fields, and Save controls; stop without asserting persistence or downstream effects.

#### Create and configure kanban quantity calculation policy in Dynamics 365 Supply Chain Management (70.10.010.400.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Periodic tasks > Kanban quantity calculation > Kanban quantity calculation policies
- Menu item: KanbanQuantityPolicy
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Kanban quantity calculation policies page to create and configure kanban quantity calculation policy in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.400.710.100` Create kanban quantity calculation policy — Perform the profile-supported operation: Create kanban quantity calculation policy. Use only captured controls for Kanban quantity calculation policies.
- `70.10.010.400.710.200` View kanban quantity calculation policy — Perform the profile-supported operation: View kanban quantity calculation policy. Use only captured controls for Kanban quantity calculation policies.
- `70.10.010.400.710.300` Delete kanban quantity calculation policy — Perform the profile-supported operation: Delete kanban quantity calculation policy. Use only captured controls for Kanban quantity calculation policies.

#### Create and configure default production flow in Dynamics 365 Supply Chain Management (70.10.010.400.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean production flow > Default production flow
- Menu item: BOMDefaultProductionFlow
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Default production flow page to create and configure default production flow in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.400.720.100` Create default production flow — Create a default production-flow assignment only through a verified writable editor. The retained BOMDefaultProductionFlow grid has explicitly noneditable Site, Item number, Quantity and Production flow fields; its displayed values support inspection, not this creation task.
- `70.10.010.400.720.200` View default production flow — Perform the profile-supported operation: View default production flow. Use only captured controls for Default production flow.
- `70.10.010.400.720.300` Delete default production flow — Perform the profile-supported operation: Delete default production flow. Use only captured controls for Default production flow.

#### Create and configure production flow model in Dynamics 365 Supply Chain Management (70.10.010.400.730)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean production flow > Production flow models
- Menu item: LeanProductionFlowModel
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Production flow models page to create and configure production flow model in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.400.730.100` Create production flow model — Perform the profile-supported operation: Create production flow model. Use only captured controls for Production flow models.
- `70.10.010.400.730.200` View production flow model — Perform the profile-supported operation: View production flow model. Use only captured controls for Production flow models.
- `70.10.010.400.730.300` Delete production flow model — Perform the profile-supported operation: Delete production flow model. Use only captured controls for Production flow models.

#### Create and configure manufacturing execution parameters in Dynamics 365 Supply Chain Management (70.10.010.400.740)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Manufacturing execution > Manufacturing execution parameters
- Menu item: JmgMEParameters
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Manufacturing execution parameters page to create and configure manufacturing execution parameters in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.400.740.100` Update manufacturing execution parameters — Perform the profile-supported operation: Update manufacturing execution parameters. Use only captured controls for Manufacturing execution parameters.
- `70.10.010.400.740.200` View manufacturing execution parameters — Perform the profile-supported operation: View manufacturing execution parameters. Use only captured controls for Manufacturing execution parameters.

#### Create and configure manufacturing execution system integration in Dynamics 365 Supply Chain Management (70.10.010.400.750)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Manufacturing execution > Manufacturing execution system integration
- Menu item: JmgMES3PMessageProcessorMessage
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Manufacturing execution system integration page to create and configure manufacturing execution system integration in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.400.750.100` Update manufacturing execution system integration — Perform the profile-supported operation: Update manufacturing execution system integration. Use only captured controls for Manufacturing execution system integration.
- `70.10.010.400.750.200` View manufacturing execution system integration — Perform the profile-supported operation: View manufacturing execution system integration. Use only captured controls for Manufacturing execution system integration.

### Create routes for discrete or process manufacturing in Dynamics 365 Supply Chain Management (70.10.010.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Item management > Engineering

Routes in Dynamics 365 SCM specify the steps, resources, and timing for discrete or process manufacturing orders. Document current production steps for both standard and special items (e.g., shop order creation, material picking, fabrication, quality checks) and build corresponding routes in Dynamics 365 SCM. This will automate scheduling, costing, and resource assignment, replacing manual prioritization and reporting.

#### Create a route for discrete or process manufacturing in Dynamics 365 Supply Chain Management (70.10.010.500.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Routes page, create a route with its operations, resource requirements, and times, then approve and activate it so it can be used on production orders. Questions to ask include which operations add value and how times are established. Listen for indicators such as setup versus run time distinctions, parallel operations, or outsourced steps that shape the route.

Test cases:

- `70.10.010.500.100.100` Create a route — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.500.100.200` Add an operation to the route — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.500.100.300` Approve and activate the route — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure route operations in Dynamics 365 Supply Chain Management (70.10.010.500.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Routes > Operations
- Menu item: &mi=Display:RouteOprTable
- Functional area: Functional areas > Operations > Item management > Engineering

Create a route operation using only the captured setup controls. During discovery, ask how Operation and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Operation, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `70.10.010.500.200.100` Create a route operation — Use only the captured controls and stop after Save.

### Maintain work instructions on routes for batch production record in Dynamics 365 Supply Chain Management (70.10.010.550)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Maintain work instructions on route operations for batch production records in Dynamics 365 Supply Chain Management (70.10.010.550.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On a route operation, attach and maintain the work instructions that flow into the batch production record so operators follow controlled steps. Questions to ask include which operations require documented instructions and how versions are controlled. Listen for indicators such as regulated processes, electronic batch records, or frequent instruction revisions.

Test cases:

- `70.10.010.550.100.100` Add work instructions to a route operation — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.550.100.200` Update work instructions — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure property in Dynamics 365 Supply Chain Management (70.10.010.550.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Routes > Properties
- Menu item: WrkCtrProperty
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Use the captured Properties page to create and configure property in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.550.710.100` Create property — Perform the profile-supported operation: Create property. Use only captured controls for Properties.
- `70.10.010.550.710.200` View property — Perform the profile-supported operation: View property. Use only captured controls for Properties.
- `70.10.010.550.710.300` Add — Perform the profile-supported operation: Add. Use only captured controls for Properties.
- `70.10.010.550.710.400` Remove — Perform the profile-supported operation: Remove. Use only captured controls for Properties.
- `70.10.010.550.710.500` Delete property — Perform the profile-supported operation: Delete property. Use only captured controls for Properties.

### Determine production steps/statuses (parameters) in Dynamics 365 Supply Chain Management (70.10.010.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Item management > Engineering

#### Configure production steps and statuses in Production control parameters in Dynamics 365 Supply Chain Management (70.10.010.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: $mi=ProdParameters
- Functional area: Functional areas > Operations > Item management > Engineering

On the Production control parameters Status tab, configure how production orders move through steps and which statuses are used, and set related route and posting behavior. Questions to ask include which lifecycle stages the plant tracks and whether any steps are skipped. Listen for indicators such as combined estimate-schedule-release flows, mandatory approvals, or automatic posting preferences.

Test cases:

- `70.10.010.600.100.100` Configure production status and step behavior — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.010.600.100.200` View production control parameters — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a production control parameter in Dynamics 365 Finance (70.10.010.600.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters
- Menu item: ProdParameters
- Functional area: Functional areas > Operations > Item management > Engineering

Use the cached Production control parameters profile to create and configure a production control parameter in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.600.110.100` View production control parameter — Perform the profile-supported operation: View production control parameter. Do not infer continuation beyond captured controls.

#### Create and configure a production control parameters by site- Site: 5 in Dynamics 365 Finance (70.10.010.600.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production control parameters by site
- Menu item: ProdParametersSite
- Functional area: Functional areas > Operations > Item management > Engineering

Use the cached Production control parameters by site- Site: 5 profile to create and configure a production control parameters by site- Site: 5 in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `70.10.010.600.120.100` Create production control parameters by site- Site: 5 — Perform the profile-supported operation: Create production control parameters by site- Site: 5. Do not infer continuation beyond captured controls.
- `70.10.010.600.120.200` Update production control parameters by site- Site: 5 — Perform the profile-supported operation: Update production control parameters by site- Site: 5. Do not infer continuation beyond captured controls.
- `70.10.010.600.120.300` View production control parameters by site- Site: 5 — Perform the profile-supported operation: View production control parameters by site- Site: 5. Do not infer continuation beyond captured controls.
- `70.10.010.600.120.400` Delete production control parameters by site- Site: 5 — Perform the profile-supported operation: Delete production control parameters by site- Site: 5. Do not infer continuation beyond captured controls.

### Define production control policies in Dynamics 365 Supply Chain Management (70.10.010.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Manufacturing

Define shared production-control classifications, allocation behavior, production pools, and journal conventions used to govern production execution.

#### Configure and maintain Document groups in Dynamics 365 Supply Chain Management (70.10.010.700.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Document groups
- Menu item: &mi=Display:JmgDocumentGroup
- Functional area: Functional areas > Operations > Production > Manufacturing

Use Document groups to perform the observed configuration task. Questions to ask include which business conditions determine Description, who owns exceptions affecting Document group ID, and how changes affect downstream operations or reporting.

Test cases:

- `70.10.010.700.010.100` Create Document groups — Prerequisites/setup: use an authorized user and representative Document groups data. Validate the observed create behavior on Document groups; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.010.200` View Document groups — Prerequisites/setup: use an authorized user and representative Document groups data. Validate the observed view behavior on Document groups; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.010.300` Update Document groups — Prerequisites/setup: use an authorized user and representative Document groups data. Validate the observed update behavior on Document groups; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.010.400` Delete Document groups — Prerequisites/setup: use an authorized user and representative Document groups data. Validate the observed delete behavior on Document groups; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Allocation keys in Dynamics 365 Supply Chain Management (70.10.010.700.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production > Allocation keys
- Menu item: &mi=Display:JmgBundleSlize
- Functional area: Functional areas > Operations > Production > Manufacturing

Use Allocation keys to perform the observed configuration task. Questions to ask include which business conditions determine Bundle type, who owns exceptions affecting Site, and how changes affect downstream operations or reporting.

Test cases:

- `70.10.010.700.020.100` Create Allocation keys — Prerequisites/setup: use an authorized user and representative Allocation keys data. Validate the observed create behavior on Allocation keys; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.020.200` View Allocation keys — Prerequisites/setup: use an authorized user and representative Allocation keys data. Validate the observed view behavior on Allocation keys; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.020.300` Update Allocation keys — Prerequisites/setup: use an authorized user and representative Allocation keys data. Validate the observed update behavior on Allocation keys; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.020.400` Delete Allocation keys — Prerequisites/setup: use an authorized user and representative Allocation keys data. Validate the observed delete behavior on Allocation keys; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Production pools in Dynamics 365 Supply Chain Management (70.10.010.700.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production > Production pools
- Menu item: &mi=Display:ProdPool
- Functional area: Functional areas > Operations > Production > Manufacturing

Use Production pools to perform the observed configuration task. Questions to ask include which business conditions determine Company, who owns exceptions affecting Pool, and how changes affect downstream operations or reporting.

Test cases:

- `70.10.010.700.030.100` View Production pools — Prerequisites/setup: use an authorized user and representative Production pools data. Validate the observed view behavior on Production pools; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Production journal names in Dynamics 365 Supply Chain Management (70.10.010.700.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Production journal names
- Menu item: &mi=Display:ProdJournalName
- Functional area: Functional areas > Operations > Production > Manufacturing

Use Production journal names to perform the observed configuration task. Questions to ask include which business conditions determine Private for user group, who owns exceptions affecting Name, and how changes affect downstream operations or reporting.

Test cases:

- `70.10.010.700.040.100` Create Production journal names — Prerequisites/setup: use an authorized user and representative Production journal names data. Validate the observed create behavior on Production journal names; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.040.200` View Production journal names — Prerequisites/setup: use an authorized user and representative Production journal names data. Validate the observed view behavior on Production journal names; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.040.300` Update Production journal names — Prerequisites/setup: use an authorized user and representative Production journal names data. Validate the observed update behavior on Production journal names; the page must complete the action without unexpected validation or data loss.
- `70.10.010.700.040.400` Delete Production journal names — Prerequisites/setup: use an authorized user and representative Production journal names data. Validate the observed delete behavior on Production journal names; the page must complete the action without unexpected validation or data loss.

## Map value streams (70.10.030.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.1.1.5 Define capacities
- Functional area: Business process catalog > Plan to produce

Mapping value streams involves analyzing and visualizing the flow of materials and information from order intake to finished goods, identifying bottlenecks and opportunities for efficiency.

### Map production value streams in Dynamics 365 Supply Chain Management (70.10.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Value streams
- Menu item: $mi=OMValueStream; $mi=PmfValueStreamTable
- Functional area: Functional areas > Operations > Item management > Engineering

Identify all steps from order intake to finished goods, including material flow, information flow, and handoffs. Document each process (e.g., order creation, procurement, production, quality, shipping) and assign responsible roles. Configure value streams in Dynamics 365 finance and operations apps by linking products, resources, work centers, and process steps, using production flows (for Lean) or routes (for Discrete/Process). Set up tracking for inventory movements, production statuses, and resource utilization. * Capture both standard and special production flows, reflecting the mix of repeatable and one-off jobs discussed (e.g., encapsulation, fabrication, specials).  * Include manual and automated steps, such as procurement, shop order creation, material picking, and order closure. * Map handoffs between roles (e.g., production manager, fabrication superintendent, procurement) and integrate subcontracting steps (e.g., heat treating, powder coating) as part of the value stream. * Reflect current manual tracking and reporting (e.g., time sheets, visual inspections, manual order closure) and plan for automation in Dynamics 365 finance and operations apps to improve visibility and reduce delays. * Use Dynamics 365 finance and operations apps to visualize and analyze the entire value stream, supporting process corrections and continuous improvement as discussed.

#### Define value streams for production in Dynamics 365 Supply Chain Management (70.10.030.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Lean manufacturing > Value streams
- Menu item: $mi=OMValueStream; $mi=PmfValueStreamTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Value streams page, define the value streams that group production flows so lean planning and reporting align to the end-to-end flow of value. Questions to ask include how the organization groups its production into value streams and who owns each. Listen for indicators such as product-family based streams, shared operating units, or distinct performance targets per stream.

Test cases:

- `70.10.030.100.100.100` Create a value stream — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.030.100.100.200` View a value stream — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.030.100.100.300` Create a value stream operating unit — Use only the captured New, exact fields, and Save controls; stop without asserting persistence or downstream effects.

### Map production value streams in Dynamics 365 Business Central (70.10.030.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management > Engineering

Value streams are operating units, that group one or multiple production flows. To define a production flows.

## Identify production resources (70.10.040.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.1.1.5 Define capacities
- Functional area: Business process catalog > Plan to produce

This process focuses on determining and managing the people, machines, materials, and subcontractors required for production

### Configure Dynamics 365 Human Resources for labor tracking in production with Dynamics 365 Supply Chain Management (70.10.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Human resources
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Workers
- Menu item: $mi=HRMWorker
- Functional area: Functional areas > Operations > Item management > Engineering

Labor tracking is currently manual, using time sheets to record hours per job, which are then entered into cost accounting. Dynamics 365 finance and operations apps should automate labor assignment and tracking, linking labor hours directly to production orders for real-time costing and resource planning. The solution must address the need for more automation and reduce tedious manual entry, as noted by Matt

#### Configure workers for production labor tracking in Dynamics 365 Supply Chain Management (70.10.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Human resources
- Products: Supply Chain Management
- Menu path: Human resources > Workers > Workers
- Menu item: $mi=HRMWorker
- Functional area: Functional areas > Operations > Item management > Engineering

On the Workers page and time registration setup, configure the workers and their registration so labor hours can be captured against production jobs. Questions to ask include how labor is recorded today and whether hours must reconcile to payroll. Listen for indicators such as manual timesheets, shift premiums, or a need to tie labor to specific operations.

Test cases:

- `70.10.040.100.100.100` Enable a worker for job registration — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.100.100.200` View a worker's registration setup — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Configure human resources for labor tracking in production in Dynamics 365 Business Central (70.10.040.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management > Engineering

using shop floor management allows for the tracking of employee hours.

### Configure location type resources for space tracking in production with Dynamics 365 Supply Chain Management (70.10.040.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

Production and storage locations (e.g., fabrication shop, encapsulation area, quarantine warehouse) are referenced in the transcript. Dynamics 365 finance and operations apps should be configured to track space usage, inventory locations, and movement of materials/products between areas. This will improve visibility into inventory, support reordering, and enable better planning for space constraints.

#### Configure a Location resource in Dynamics 365 Supply Chain Management (70.10.040.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Resources page, create a resource of type Location and set its calendar, capabilities, and ledger so it can be scheduled and costed on routes. This resource represents production/storage space for space tracking. Questions to ask include how this resource class is scheduled and costed today and where capacity is constrained. Listen for indicators such as shared resources across products, calendar exceptions, or cost rates that vary by shift.

Test cases:

- `70.10.040.200.100.100` Create a Location resource — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.200.100.200` Assign a calendar to the resource — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.200.100.300` View the resource — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Configure location resources for space tracking in production in Dynamics 365 Business Central (70.10.040.201)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Item management > Engineering

Use Location / Warehousing

### Configure machine type resources for cost and equipment tracking in production with Dynamics 365 Supply Chain Management (70.10.040.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

Machines are used in both fabrication and encapsulation, with some jobs requiring specific setups. Dynamics 365 finance and operations apps should track machine usage, setup times, and associated costs, enabling accurate costing and scheduling. The system should reflect current practices where machine setup impacts job prioritization and production flow.

#### Configure a Machine resource in Dynamics 365 Supply Chain Management (70.10.040.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Resources page, create a resource of type Machine and set its calendar, capabilities, and ledger so it can be scheduled and costed on routes. Machine resources carry cost categories and capacity for equipment tracking. Questions to ask include how this resource class is scheduled and costed today and where capacity is constrained. Listen for indicators such as shared resources across products, calendar exceptions, or cost rates that vary by shift.

Test cases:

- `70.10.040.300.100.100` Create a Machine resource — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.300.100.200` Assign a calendar to the resource — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.300.100.300` View the resource — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure cost group in Dynamics 365 Supply Chain Management (70.10.040.300.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Routes > Cost groups
- Menu item: RouteCostGroup
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Cost groups page to create and configure cost group in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.040.300.710.100` Update cost group — Perform the profile-supported operation: Update cost group. Use only captured controls for Cost groups.
- `70.10.040.300.710.200` View cost group — Perform the profile-supported operation: View cost group. Use only captured controls for Cost groups.
- `70.10.040.300.710.300` Related items — Perform the profile-supported operation: Related items. Use only captured controls for Cost groups.
- `70.10.040.300.710.400` Related cost categories — Perform the profile-supported operation: Related cost categories. Use only captured controls for Cost groups.
- `70.10.040.300.710.500` Related indirect cost nodes — Perform the profile-supported operation: Related indirect cost nodes. Use only captured controls for Cost groups.

#### Maintain profit settings for cost group in Dynamics 365 Supply Chain Management (70.10.040.300.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Routes > Cost groups
- Menu item: RouteCostGroup
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Cost groups page to maintain profit settings for cost group in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `70.10.040.300.720.100` Update cost group — Perform the profile-supported operation: Update cost group. Use only captured controls for Cost groups.
- `70.10.040.300.720.200` View cost group — Perform the profile-supported operation: View cost group. Use only captured controls for Cost groups.
- `70.10.040.300.720.300` Related items — Perform the profile-supported operation: Related items. Use only captured controls for Cost groups.
- `70.10.040.300.720.400` Related cost categories — Perform the profile-supported operation: Related cost categories. Use only captured controls for Cost groups.
- `70.10.040.300.720.500` Related indirect cost nodes — Perform the profile-supported operation: Related indirect cost nodes. Use only captured controls for Cost groups.

### Configure tool type resources for movable equipment in production with Dynamics 365 Supply Chain Management (70.10.040.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

Movable tools and equipment are tracked using a tool and supply app, with requests, approvals, and inventory release. Dynamics 365 finance and operations apps should integrate or replace this process, allowing for tool assignment, tracking, and inventory management tied to production orders. This will streamline tool usage and reduce manual data entry.

#### Configure a Tool resource in Dynamics 365 Supply Chain Management (70.10.040.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Resources page, create a resource of type Tool and set its calendar, capabilities, and ledger so it can be scheduled and costed on routes. Tool resources represent movable equipment used across operations. Questions to ask include how this resource class is scheduled and costed today and where capacity is constrained. Listen for indicators such as shared resources across products, calendar exceptions, or cost rates that vary by shift.

Test cases:

- `70.10.040.400.100.100` Create a Tool resource — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.400.100.200` Assign a calendar to the resource — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.400.100.300` View the resource — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Configure vendor resources for outsourcing production with Dynamics 365 Supply Chain Management (70.10.040.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

Subcontracting is common for processes like heat treating and powder coating. Dynamics 365 finance and operations apps should manage vendor relationships, track outsourced work, and integrate purchase orders and requisitions for subcontracted steps. The solution must support both set and ad-hoc vendor selection, and handle scenarios where vendor capacity or availability changes.

#### Configure a Vendor resource in Dynamics 365 Supply Chain Management (70.10.040.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: $mi=WrkCtrTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Resources page, create a resource of type Vendor and set its calendar, capabilities, and ledger so it can be scheduled and costed on routes. Vendor resources model outsourced/subcontracted capacity; no capacity is calculated for scheduling. Questions to ask include how this resource class is scheduled and costed today and where capacity is constrained. Listen for indicators such as shared resources across products, calendar exceptions, or cost rates that vary by shift.

Test cases:

- `70.10.040.500.100.100` Create a Vendor resource — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.500.100.200` Assign a calendar to the resource — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.500.100.300` View the resource — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Identify and configure resource capabilities, constraints, and capacity with Dynamics 365 Supply Chain Management (70.10.040.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Capabilities
- Menu item: $mi=WrkCtrCapability; $mi=WrkCtrCapabilityTable
- Functional area: Functional areas > Operations > Item management > Engineering

Resource planning is currently informal, with annual budgeting and ad-hoc prioritization. Dynamics 365 finance and operations apps should formalize resource capabilities (e.g., machine specs, labor skills), constraints (e.g., lead times, vendor limits), and capacity (e.g., available hours, machine throughput). This will enable better production planning, support prioritization, and improve response to emergencies or special jobs.

#### Define resource capabilities and capacity in Dynamics 365 Supply Chain Management (70.10.040.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Capabilities
- Menu item: $mi=WrkCtrCapability; $mi=WrkCtrCapabilityTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Capabilities page and resource capacity settings, define the capabilities resources provide and their capacity/efficiency so scheduling can match operations to qualified resources. Questions to ask include how the plant decides which resource can perform an operation and how capacity is measured. Listen for indicators such as skills-based routing, finite capacity needs, or efficiency percentages that differ by resource.

Test cases:

- `70.10.040.600.100.100` Create a resource capability — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.040.600.100.200` Assign a capability to a resource — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure resource capability in Dynamics 365 Supply Chain Management (70.10.040.600.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Resources > Resource capabilities
- Menu item: WrkCtrCapability
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Resource capabilities setup surface to configure setup data for Identify and configure resource capabilities, constraints, and capacity with Dynamics 365 Supply Chain Management.

Test cases:

- `70.10.040.600.310.100` Create resource capability — Validate create resource capability using the profiled setup surface.
- `70.10.040.600.310.200` Record info — Validate record info using the profiled setup surface.
- `70.10.040.600.310.300` Read mode — Validate read mode using the profiled setup surface.
- `70.10.040.600.310.400` Revert — Validate revert using the profiled setup surface.
- `70.10.040.600.310.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure resource capability in Dynamics 365 Supply Chain Management (70.10.040.600.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Resources > Resource capabilities
- Menu item: WrkCtrCapability
- Functional area: Functional areas > Operations > Item management > Engineering

Use the captured Resource capabilities surface to create and configure resource capability in Dynamics 365 Supply Chain Management. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `70.10.040.600.710.100` Create resource capability — Prerequisite: open the cached Resource capabilities page and perform one profile-supported objective: Create resource capability. Do not infer continuation beyond captured controls.
- `70.10.040.600.710.200` Add — Prerequisite: open the cached Resource capabilities page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `70.10.040.600.710.300` Remove — Prerequisite: open the cached Resource capabilities page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `70.10.040.600.710.400` Edit — Prerequisite: open the cached Resource capabilities page and perform one profile-supported objective: Edit. Do not infer continuation beyond captured controls.
- `70.10.040.600.710.500` View — Prerequisite: open the cached Resource capabilities page and perform one profile-supported objective: View. Do not infer continuation beyond captured controls.

## Develop subcontracting strategy (70.10.050.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.1.1.3 Define outsourcing policies
- Functional area: Business process catalog > Plan to produce

Designing a subcontracting strategy means establishing when and how external vendors are used for specific production steps (e.g., heat treating, powder coating, steel rolling).

### Design production outsourcing strategy for Dynamics 365 Supply Chain Management (70.10.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > Purchase agreements
- Menu item: $mi=PurchAgreementListPage
- Functional area: Functional areas > Operations > Item management > Engineering

Subcontracting Processes * Developing a requisition process that includes RFQs sent to multiple vendors when necessary, converting accepted quotes into purchase orders. * Evaluating the size of items for subcontractors' capacity (e.g., oven size for heat treatment) before sending out work. * Maintaining set relationships with subcontractors but having contingency plans for emergencies (e.g., fire at a vendor's facility).

#### Set up purchase agreements for production outsourcing in Dynamics 365 Supply Chain Management (70.10.050.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase agreements > Purchase agreements
- Menu item: $mi=PurchAgreementListPage
- Functional area: Functional areas > Operations > Item management > Engineering

On the Purchase agreements page, create the agreements with subcontract vendors that govern outsourced production services and pricing — the header grid carries Purchase agreement, Status, Vendor account, Purchase agreement classification, and Currency, and New captures the vendor and classification before you add commitment lines and confirm the agreement (Activities and Pro forma confirmation are on the Action Pane). Questions to ask include which operations are outsourced and how pricing and lead times are agreed. Listen for indicators such as heat treating or coating steps, volume commitments, or preferred subcontractors.

Test cases:

- `70.10.050.100.100.100` Create a purchase agreement for subcontracting — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.050.100.100.200` Confirm the purchase agreement — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.050.100.100.300` View a purchase agreement — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Correct production processes (70.10.060.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.1.1.7 Define production process
- Functional area: Business process catalog > Plan to produce

This process addresses the need to adjust or improve production workflows based on feedback, errors, or changing requirements.

### Conduct time studies and adjust production routes in Dynamics 365 Supply Chain Management (70.10.060.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Conduct time studies and adjust route operation times in Dynamics 365 Supply Chain Management (70.10.060.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Routes page, revise operation setup and run times based on time-study findings, then re-approve the route so schedules reflect reality. Questions to ask include how times are measured and how often they are reviewed. Listen for indicators such as consistent schedule slippage, learning-curve effects, or new equipment changing cycle times.

Test cases:

- `70.10.060.100.100.100` Adjust operation times on a route — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.060.100.100.200` Re-approve the adjusted route — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Review bottlenecks and add capacity in Dynamics 365 Supply Chain Management (70.10.060.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Resource loads > Capacity load
- Menu item: $mi=WrkCtrCapacityLoad
- Functional area: Functional areas > Operations > Item management > Engineering

Manual Steps for Reviewing Bottlenecks and Adjusting Capacity: * Review current workload and discuss urgent jobs or emergencies informally among team members. * Assess available materials and labor based on historical experience and current inventory, without system-driven alerts. * Prioritize jobs manually, often by "who's screaming the loudest" or first-come, first-served, rather than by systemic analysis. * For large capital projects, plan material needs annually and adjust based on anticipated demand, but not through automated tools. * If a bottleneck is identified (e.g., vendor outage, material shortage), seek alternative suppliers or adjust schedules through direct communication.

#### Review resource capacity load and add capacity in Dynamics 365 Supply Chain Management (70.10.060.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Resource loads > Capacity load
- Menu item: $mi=WrkCtrCapacityLoad
- Functional area: Functional areas > Operations > Item management > Engineering

On the Capacity load inquiry, review loaded versus available capacity to find bottlenecks, then adjust resource calendars or add capacity. Questions to ask include where queues form and how capacity decisions are made. Listen for indicators such as recurring overload on a work center, overtime patterns, or deferred orders waiting on one resource.

Test cases:

- `70.10.060.200.100.100` Review capacity load for a resource — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.10.060.200.100.200` Add capacity by adjusting the resource calendar — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
