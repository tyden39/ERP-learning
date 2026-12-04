# Control production quality (70.60.000.000)

End-to-end process: **Plan to produce** (70.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3 Produce/Assemble/Test product
- Functional area: Business process catalog > Plan to produce
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/plan-to-produce-control-production-quality-overview

This process area is highly related to the Manage inventory quality process area in the Inventory to deliver end-to-end process. Controlling production quality covers the processes from inspecting manufactured goods to implementing corrective and preventive actions to improve product quality.

For regulated industries, this business process area should be considered critical. It should be addressed initially and continuously referenced throughout the implementation to ensure compliance. In other organizations, this process area may be implemented alongside the Run production operations process area. Also, some companies run production quality processes externally to their systems and onboard to Dynamics 365 at a later date. If an organization has requirements to implement the control production quality process area, it's important to identify that as early as possible because it can increase implementation scope. It's also important to recognize that these processes are often executed in "best of breed" specialized systems that are unique by industry. In that case, integrations to such systems may be required as part of the Dynamics 365 implementation.


## Quarantine manufactured goods (70.60.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Plan to produce

### Use a batch disposition code in Dynamics 365 Supply Chain Management to record the production outcome (70.60.010.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Batch disposition master
- Menu item: $mi=PdsDispositionMaster
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use a batch disposition code to record the production outcome in Dynamics 365 Supply Chain Management (70.60.010.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Batch disposition master
- Menu item: $mi=PdsDispositionMaster
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Batch disposition master page, create a batch disposition code such as Avail (Available) or Unavail (Unavailable) and set its Setup options to block reservation, picking, and shipping so produced material's availability follows its quality outcome automatically. Questions to ask include how the plant signals that a batch is usable or not and who is allowed to change that state. Listen for indicators such as hold-then-release workflows, grade-based availability, or quality outcomes that must block issue transactions.

Test cases:

- `70.60.010.100.100.100` Create a batch disposition code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.010.100.100.200` View a batch disposition code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure batch disposition code in Dynamics 365 Supply Chain Management (70.60.010.100.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Batch > Batch disposition master
- Menu item: PdsDispositionMaster
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Use the cached Batch disposition master form profile to create and configure batch disposition code in Dynamics 365 Supply Chain Management. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `70.60.010.100.710.100` Create batch disposition code — Prerequisite: open the cached Batch disposition master page and perform one profile-supported objective: Create batch disposition code. Do not infer continuation beyond captured controls.
- `70.60.010.100.710.200` View batch disposition code — Prerequisite: open the cached Batch disposition master page and perform one profile-supported objective: View batch disposition code. Do not infer continuation beyond captured controls.
- `70.60.010.100.710.300` Delete batch disposition code — Prerequisite: open the cached Batch disposition master page and perform one profile-supported objective: Delete batch disposition code. Do not infer continuation beyond captured controls.

### Use an inventory blocking in Dynamics 365 Supply Chain Management to record the production outcome (70.60.010.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: $mi=InventBlocking
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use inventory blocking to record the production outcome in Dynamics 365 Supply Chain Management (70.60.010.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: $mi=InventBlocking
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Inventory blocking page, create a manual block for produced material — selecting an Inventory blocking type such as Quality order, a Quantity, and an Expected date — so the stock cannot be issued while a quality decision is pending. Questions to ask include when material must be prevented from moving and how blocks are cleared. Listen for indicators such as pending-inspection holds, manual blocks after a defect, or blocks tied to failed checks.

Test cases:

- `70.60.010.200.100.100` Create an inventory block — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.010.200.100.200` Release an inventory block — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.010.200.100.300` View an inventory block — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Inventory blocking in Dynamics 365 Business Central (70.60.010.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

Use Items and Select which blocking method  to use

### Use an inventory status in Dynamics 365 Supply Chain Management to record the production outcome (70.60.010.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Inventory statuses
- Menu item: $mi=WHSInventStatus
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use an inventory status to record the production outcome in Dynamics 365 Supply Chain Management (70.60.010.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Inventory statuses
- Menu item: $mi=WHSInventStatus
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Inventory statuses page (caption "Inventory statuses"), define and select the inventory status that records a production outcome — each status has an Inventory status code, a Name, and an Inventory blocking checkbox, so a status such as Available leaves blocking off while a status such as Blocking turns Inventory blocking on to hold the stock. Assigning the Blocking status to produced on-hand controls availability by status rather than by physical movement. Questions to ask include which statuses represent good versus blocked stock and how transitions are authorized. Listen for indicators such as available/blocked/quarantine status schemes, warehouse-managed items, or status-driven reservations.

Test cases:

- `70.60.010.300.100.100` Create an inventory status that records the outcome — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.010.300.100.200` Assign the blocking status to production on-hand — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.010.300.100.300` View an inventory status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Inventory status in Dynamics 365 Business Central (70.60.010.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/supply-chain/sales-marketing/tasks/create-new-trade-agreement
https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview
https://community.dynamics.com/blogs/post/?postid=9efee295-5a61-4d84-b54f-3bfafa318203

Using Items to check the status of an item

### Use Quarantine orders in Dynamics 365 Supply Chain Management to quarantine production (70.60.010.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quarantine orders
- Menu item: $mi=InventQuarantineOrder
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use a quarantine order to quarantine production in Dynamics 365 Supply Chain Management (70.60.010.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quarantine orders
- Menu item: $mi=InventQuarantineOrder
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quarantine orders page, create a quarantine order that moves produced items into a quarantine warehouse and run its lifecycle from the Functions menu (Start, Report as finished, End) so suspect stock is physically and logically held until it is released or scrapped. Questions to ask include how suspect production is isolated and who dispositions it. Listen for indicators such as a dedicated quarantine location, mandatory hold-before-release, or automatic quarantine on receipt of finished goods.

Test cases:

- `70.60.010.400.100.100` Create a quarantine order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.010.400.100.200` Report a quarantine order as finished — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.010.400.100.300` View a quarantine order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Quarantine order in Dynamics 365 Business Central (70.60.010.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

A quarantine area is setup in the warehouse and transfer order can be used to move items to it.

## Inspect manufactured goods (70.60.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3.2 Perform testing using the standard testing procedure
- Functional area: Business process catalog > Plan to produce

### Perform an ad hoc production quality inspection in Dynamics 365 Supply Chain Management (70.60.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Perform an ad hoc production quality inspection in Dynamics 365 Supply Chain Management (70.60.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, select New to raise a quality order on demand for a production batch, open Results to enter the measured outcomes, and Validate the order so an unplanned check is documented. Questions to ask include what triggers an unplanned inspection and who authorizes it. Listen for indicators such as customer complaints, visual defects noticed on the line, or supervisor-initiated spot checks.

Test cases:

- `70.60.020.100.100.100` Create an ad hoc quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.100.100.200` Enter results and validate — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.100.100.300` View a quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Execute an ad hoc inspection in Dynamics 365 Business Central (70.60.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

AD Hoc Inspections can be handled using the Service, Assembly or Production Modules

### Perform a routine production quality inspection in Dynamics 365 Supply Chain Management (70.60.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Perform a routine production quality inspection in Dynamics 365 Supply Chain Management (70.60.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, process the quality orders that quality associations generate automatically at defined production events — opening Results, recording outcomes, and selecting Validate — so routine checks happen consistently. Questions to ask include which events should trigger a check and what sampling applies. Listen for indicators such as inspections at report-as-finished, per-batch sampling plans, or fixed inspection frequencies.

Test cases:

- `70.60.020.200.100.100` Process a generated quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.200.100.200` View routine quality orders — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform a routine inspection in Dynamics 365 Business Central (70.60.020.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

Routine Inspections can be handled using the Service, Assembly or Production Modules

### Record batch attributes for a production order from a quality inspection in Dynamics 365 Supply Chain Management (70.60.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Batch attributes > Product specific batch attributes
- Menu item: $mi=InventBatchAttrib; $mi=PdsBatchAttrib
- Functional area: Functional areas > Operations > Production > Manufacturing quality

The "Quality Management" feature will create a quality order associated with the specific inventory batch, then within that quality order, update the relevant batch attributes based on the inspection results, effectively linking the inspection data to the batch details within the system.

#### Record batch attributes from a production quality inspection in Dynamics 365 Supply Chain Management (70.60.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Batch attributes > Product specific batch attributes
- Menu item: $mi=InventBatchAttrib; $mi=PdsBatchAttrib
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the batch record, capture the measured attribute values from a quality inspection so downstream processes can filter and disposition batches by their characteristics. Questions to ask include which attributes drive release or rejection and how tolerances are set. Listen for indicators such as potency or moisture readings, grade-based pricing, or attribute-based customer requirements.

Test cases:

- `70.60.020.300.100.100` Record a batch attribute value — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.300.100.200` View batch attribute values — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Ship finished production samples to external testing in Dynamics 365 Supply Chain Management (70.60.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Ship finished production samples to external testing in Dynamics 365 Supply Chain Management (70.60.020.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, select New to capture the finished samples sent to an external laboratory, then open Results and Validate the order when the returned results are recorded so external verification is documented. Questions to ask include which tests are outsourced and how results are returned. Listen for indicators such as accredited-lab requirements, certificate turnaround times, or regulatory sampling programs.

Test cases:

- `70.60.020.400.100.100` Create a quality order for external testing — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.400.100.200` Record returned external results — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Ship finished production samples to external testing in Dynamics 365 Business Central (70.60.020.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

Create Sales orders for Shipping Finished Samples

### Subcontract quality testing by using a quality order in Dynamics 365 Supply Chain Management (70.60.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Subcontract quality testing by using a quality order in Dynamics 365 Supply Chain Management (70.60.020.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, select New to record subcontracted checks and their outcomes on a quality order, then open Results and Validate so third-party testing is tracked in one place. Questions to ask include which suppliers perform the tests and how their results are trusted. Listen for indicators such as approved-vendor test programs, shared specifications, or supplier scorecards.

Test cases:

- `70.60.020.500.100.100` Create a quality order for subcontracted testing — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.500.100.200` Record subcontracted results — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Subcontract quality testing by using service item and purchase orders in Dynamics 365 Supply Chain Management (70.60.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

#### Subcontract quality testing by using a service item and purchase orders in Dynamics 365 Supply Chain Management (70.60.020.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Accounts payable > Purchase orders > All purchase orders
- Menu item: $mi=PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement

On the All purchase orders page, raise a purchase order for a service item to an external test provider so subcontracted quality testing is procured and received against a purchase order. Questions to ask include how testing services are priced and received. Listen for indicators such as per-sample service charges, milestone-based testing, or test labs treated as vendors.

Test cases:

- `70.60.020.600.100.100` Create a purchase order for a testing service — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.600.100.200` Confirm the purchase order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.600.100.300` View the subcontract testing purchase order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Subcontract quality testing via service item in Dynamics 365 Business Central (70.60.020.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

Set Up Service Items for Subcontract Quality Testing

### Test a specific production process in Dynamics 365 Supply Chain Management (70.60.020.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Test a specific production process in Dynamics 365 Supply Chain Management (70.60.020.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, select New to raise a quality order that targets a specific production process step, open Results to record the in-process measurements, and Validate the order so the process itself is verified rather than only the finished output. Questions to ask include which process parameters are critical and how they are measured. Listen for indicators such as in-process temperature or pressure checks, statistical process control, or first-article inspection.

Test cases:

- `70.60.020.700.100.100` Create a process-focused quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.700.100.200` Record process test results — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Test a specific production process in Dynamics 365 Business Central (70.60.020.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

Setting up specific production orders

### Test the output of a production in Dynamics 365 Supply Chain Management (70.60.020.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Test the output of a production in Dynamics 365 Supply Chain Management (70.60.020.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, select New to create a quality order against finished production output, open Results to record the acceptance tests, and Validate so the produced item is verified before release. Questions to ask include which output characteristics must pass and how failures are handled. Listen for indicators such as final release testing, hold-until-passed policies, or scrap-on-fail rules.

Test cases:

- `70.60.020.800.100.100` Create a quality order for finished output — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.800.100.200` Record output acceptance results — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Test the output of a production in Dynamics 365 Business Central (70.60.020.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/en-us/dynamics365/business-central/across-prices-and-discounts?tabs=current-experience



https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview

Using routes for production manufacturing

### Utilize quick result entry to record quality test results in Dynamics 365 Supply Chain Management (70.60.020.850)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Utilize quick result entry to record quality test results in Dynamics 365 Supply Chain Management (70.60.020.850.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, select Quick results entry to capture multiple test results rapidly across open quality orders so inspectors can record outcomes efficiently. Questions to ask include how many results are entered per shift and where speed matters most. Listen for indicators such as high inspection volumes, repetitive measurements, or operators entering results at the line.

Test cases:

- `70.60.020.850.100.100` Enter results quickly for open orders — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.020.850.100.200` View entered quality results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Record cost of quality (70.60.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Plan to produce

### Define costing sheets and indirect cost structures in Dynamics 365 Supply Chain Management (70.60.030.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure costing sheets and indirect cost structures in Dynamics 365 Supply Chain Management to model overhead, surcharges, and cost breakdowns across production costing scenarios.

#### Configure costing sheets and indirect cost structures in Dynamics 365 Supply Chain Management (70.60.030.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Ledger integration policies setup > Consting sheets
- Menu item: &mi=Display:LedgerCostSheetDesigner
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Cost management > Ledger integration policies setup > Costing sheets for the parent scenario.

Test cases:

- `70.60.030.010.010.100` Create costing sheet node — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.010.010.200` View costing sheet node — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.010.010.300` Update costing sheet node — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.010.010.400` Attempt to create costing sheet node without code — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.010.010.500` Validate costing sheet — Test type: Named action. Starts from the Dynamics 365 home page; each step is one click.

### Record the cost of quality manually on a non conformance in Dynamics 365 Supply Chain Management (70.60.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Record the cost of quality manually on a non conformance in Dynamics 365 Supply Chain Management (70.60.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Non conformances page, raise a non conformance for a production issue and use the Corrections button to record the corrective action and its associated cost of quality so quality failures are quantified. Questions to ask include how quality costs are currently captured and who reviews them. Listen for indicators such as scrap and rework costs tracked in spreadsheets, warranty claims, or cost-of-quality reporting gaps.

Test cases:

- `70.60.030.100.100.100` Create a non conformance — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.100.100.200` Record a correction with its cost — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.100.100.300` View a non conformance correction — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use projects to record the cost of quality with Dynamics 365 Project Operations and Dynamics 365 Supply Chain Management (70.60.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Supply Chain Management
- Menu path: Project management and accounting > Projects > All projects
- Menu item: $mi=ProjProjectsListPage; $mi=ProjTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use projects to record the cost of quality in Dynamics 365 Supply Chain Management (70.60.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Supply Chain Management
- Menu path: Project management and accounting > Projects > All projects
- Menu item: $mi=ProjProjectsListPage; $mi=ProjTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the All projects page, use a project to accumulate the labor, material, and expense costs of a quality initiative so the cost of quality is captured with project accounting. Questions to ask include which quality efforts justify a project and how costs are allocated. Listen for indicators such as recurring improvement programs, chargeable quality work, or cross-department quality budgets.

Test cases:

- `70.60.030.200.100.100` Create a project for cost of quality — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.200.100.200` Post a cost-of-quality transaction — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.200.100.300` View a quality project's costs — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use projects to manage quality in Dynamics 365 Business Central (70.60.030.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality

manufacturing businesses, particularly those with complex production processes, food and beverage companies, pharmaceutical manufacturers, cosmetics brands, medical device companies, and any organization with a strong focus on quality control and compliance across different project phases

### Use route steps and products to record the cost of quality in Dynamics 365 Supply Chain Management (70.60.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use route steps and products to record the cost of quality in Dynamics 365 Supply Chain Management (70.60.030.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > All routes
- Menu item: $mi=RouteTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Routes page, add inspection operations and their cost categories to a route so the cost of in-process quality checks is built into the standard cost of the product. Questions to ask include which quality steps add cost and how they are rated. Listen for indicators such as dedicated inspection operations, test-time charges, or quality steps missing from current routes.

Test cases:

- `70.60.030.300.100.100` Add a quality inspection operation to a route — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.300.100.200` Approve and activate the route — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.300.100.300` View the quality operation cost — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use route steps and products in Dynamics 365 Business Central (70.60.030.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Using production routing  as part of manufacturing

### Use indirect costs to record the cost of quality in Dynamics 365 Supply Chain Management (70.60.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Indirect cost accounting policies > Costing sheets
- Menu item: $mi=ProdIndirectCost
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use indirect costs to record the cost of quality in Dynamics 365 Supply Chain Management (70.60.030.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Indirect cost accounting policies > Costing sheets
- Menu item: $mi=ProdIndirectCost
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the costing sheet, define indirect cost nodes that allocate quality overhead to production so the cost of quality is absorbed into product cost. Questions to ask include how quality overhead is pooled and applied. Listen for indicators such as a quality department burden, surcharge-based costing, or overhead not currently tied to production.

Test cases:

- `70.60.030.400.100.100` Define an indirect cost node for quality — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.030.400.100.200` View the quality indirect cost node — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Report quality test results (70.60.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3.4 Record test results
- Functional area: Business process catalog > Plan to produce

### Create a Certificate of analysis with quality test results in Dynamics 365 Supply Chain Management (70.60.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Certificate of analysis
- Menu item: $mi=InventTestCertOfAnalysisTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Create a Certificate of analysis with quality test results in Dynamics 365 Supply Chain Management (70.60.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Certificate of analysis
- Menu item: $mi=InventTestCertOfAnalysisTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Certificate of analysis page, create a certificate generated from a quality order and select Print to publish the recorded quality test results for a batch so customers receive documented proof of conformance. Questions to ask include which customers require certificates and which results appear on them. Listen for indicators such as regulated shipments, customer-specific certificate layouts, or batch-level documentation demands.

Test cases:

- `70.60.040.100.100.100` Generate a certificate of analysis — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.040.100.100.200` Print a certificate of analysis — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.040.100.100.300` View a certificate of analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use electronic devices and batch tracking to track quality test results in Dynamics 365 Supply Chain Management (70.60.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use electronic devices and batch tracking to track quality test results in Dynamics 365 Supply Chain Management (70.60.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Quality orders page, open Results on a batch-tracked quality order to record test results captured from electronic measurement devices, then Validate so instrument readings flow into the quality record. Questions to ask include which instruments feed results and how batches are tracked. Listen for indicators such as automated gauges, device integration, or batch traceability requirements.

Test cases:

- `70.60.040.200.100.100` Record device-captured results on a batch — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.040.200.100.200` View device-captured quality results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use electronic device and batch tracking in Dynamics 365 Business Central (70.60.040.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Use Batch processing in both A/R and A/P sections and electronics devices

### Use non conformance tags to report quality test results in Dynamics 365 Supply Chain Management (70.60.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use non conformance tags to report quality test results in Dynamics 365 Supply Chain Management (70.60.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the Non conformances page, categorize a non conformance by its Non conformance type (Internal, Customer, Vendor, or Service request) and Problem type, then select Print > Non conformance tag to report quality outcomes so recurring problems are visible. Questions to ask include how quality issues are classified today and what reporting is needed. Listen for indicators such as defect categories, Pareto reporting needs, or untracked recurring failures.

Test cases:

- `70.60.040.300.100.100` Tag a non conformance for reporting — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.040.300.100.200` Print the non conformance tag — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Run quality reports in Dynamics 365 Business Central (70.60.040.301)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Using built-in reports along with Power BI

## Rework defective inventory (70.60.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Plan to produce

### Use a rework batch order to rework production in Dynamics 365 Supply Chain Management (70.60.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a rework batch order to rework production in Dynamics 365 Supply Chain Management (70.60.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Operations > Production > Manufacturing

On the All production orders page, create a batch order to rework nonconforming production output so defective material is reprocessed and re-inspected. Questions to ask include how rework is authorized and costed. Listen for indicators such as frequent rework loops, dedicated rework routings, or rework costs hidden inside standard orders.

Test cases:

- `70.60.060.100.100.100` Create a rework batch order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.060.100.100.200` Estimate the rework order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.060.100.100.300` View the rework batch order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a rework batch order to rework product in Dynamics 365 Business Central (70.60.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Set Up a New Production Order for Rework

### Use a BOM journal to rework production in Dynamics 365 Supply Chain Management (70.60.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Production journals
- Menu item: $mi=ProdJournalTableProd
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a BOM journal to rework production in Dynamics 365 Supply Chain Management (70.60.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Production journals
- Menu item: $mi=ProdJournalTableProd
- Functional area: Functional areas > Operations > Production > Manufacturing

On the production BOM journal, post additional material consumption for rework so the extra components used to correct defects are recorded against the order. Questions to ask include which materials rework consumes and how they are booked. Listen for indicators such as unrecorded rework material, manual adjustments, or variances from unplanned consumption.

Test cases:

- `70.60.060.200.100.100` Post a BOM journal for rework material — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.060.200.100.200` View a posted rework BOM journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Scrap defective production (70.60.065.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Plan to produce

### Use a BOM journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Production journals
- Menu item: $mi=ProdJournalTableProd
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a BOM journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Manufacturing execution > Production journals
- Menu item: $mi=ProdJournalTableProd
- Functional area: Functional areas > Operations > Production > Manufacturing

On the production BOM journal, record scrapped components so material lost during production is removed from inventory and costed to the order. Questions to ask include how scrap is currently captured and at what point. Listen for indicators such as scrap noticed only at count time, unbooked losses, or persistent yield gaps.

Test cases:

- `70.60.065.100.100.100` Post a BOM journal for scrapped material — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.065.100.100.200` View a posted scrap BOM journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a Cycle counting journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Item counting > Counting
- Menu item: $mi=InventCountingJournal
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a cycle counting journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Item counting > Counting
- Menu item: $mi=InventCountingJournal
- Functional area: Functional areas > Operations > Production > Manufacturing

On the counting journal, adjust on-hand quantities down to write off production scrap discovered during a count so inventory reflects the loss. Questions to ask include how discrepancies are found and approved. Listen for indicators such as periodic counts revealing shortages, damaged stock, or unreconciled scrap.

Test cases:

- `70.60.065.200.100.100` Post a counting journal to write off scrap — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.065.200.100.200` View a posted counting journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a Movement journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: $mi=InventJournalTableMovement; $mi=InventMovementJournal
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a movement journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: $mi=InventJournalTableMovement; $mi=InventMovementJournal
- Functional area: Functional areas > Operations > Production > Manufacturing

On the movement journal, post an issue that removes scrapped production material from inventory to a loss account so the write-off is booked directly. Questions to ask include which accounts absorb scrap and who approves it. Listen for indicators such as ad hoc scrap postings, cost-center-specific losses, or manual write-offs.

Test cases:

- `70.60.065.300.100.100` Post a movement journal to scrap material — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.065.300.100.200` View a posted movement journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a Quarantine order to scrap production in Dynamics 365 Supply Chain Management (70.60.065.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quarantine orders
- Menu item: $mi=InventQuarantineOrder
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a quarantine order to scrap production in Dynamics 365 Supply Chain Management (70.60.065.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quarantine orders
- Menu item: $mi=InventQuarantineOrder
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Quarantine orders page, hold suspect production on a quarantine order and, when it fails, assign a scrap Disposition code and select Functions > End so blocked material is resolved. Questions to ask include how quarantined stock is reviewed and released or scrapped. Listen for indicators such as hold areas, disposition backlogs, or aged quarantine stock.

Test cases:

- `70.60.065.400.100.100` Scrap material from a quarantine order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.065.400.100.200` View a scrapped quarantine order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a Quality order to scrap production in Dynamics 365 Supply Chain Management (70.60.065.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a quality order to scrap production in Dynamics 365 Supply Chain Management (70.60.065.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: $mi=InventQualityOrderTable
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Quality orders page, drive a scrap decision from a failed quality order — opening Results to record failing tests, setting the Status to Fail, and selecting Validate — so rejected production is removed from usable inventory. Questions to ask include what result thresholds force scrap and who signs off. Listen for indicators such as automatic fail-to-scrap rules, disposition approvals, or reject dispositions.

Test cases:

- `70.60.065.500.100.100` Fail a quality order and scrap the material — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.065.500.100.200` View a failed quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a Report as Finished Journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use a report-as-finished journal to scrap production in Dynamics 365 Supply Chain Management (70.60.065.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders journals > Report as finished
- Menu item: $mi=ProdJournalTableReportFinish
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Report as finished journal (ProdJournalTableReportFinish), create a journal by journal name and, on the produced item's line, enter the Error quantity separately from the Good quantity before you Post so scrap at completion is separated from good output. The journal header grid shows Journal, Name, Journal type, Description, Lines, Posted, and Production. Questions to ask include how scrap at completion is captured today. Listen for indicators such as error quantities entered manually, yield loss at report-as-finished, or unreported completion scrap.

Test cases:

- `70.60.065.600.100.100` Create a report as finished journal to record scrap — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.065.600.100.200` Enter the scrap quantity and post — Test type: Post. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.065.600.100.300` View the posted report-as-finished journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Report production quality non-conformance (70.60.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3.5 Track and analyze non-conformance trends
- Functional area: Business process catalog > Plan to produce

### Report production quality non-conformance in Dynamics 365 Supply Chain Management (70.60.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report production quality non-conformance in Dynamics 365 Supply Chain Management (70.60.070.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Non conformances page, select New to log a non conformance that documents a production quality problem — choosing its Non conformance type and Problem type — so the issue is formally captured and can drive corrective action. Questions to ask include who can raise a non conformance and what information is required. Listen for indicators such as informal defect logging, missing root-cause detail, or inconsistent problem reporting.

Test cases:

- `70.60.070.100.100.100` Create a production non conformance — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.070.100.100.200` Classify and progress the non conformance — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.070.100.100.300` View a non conformance — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Report production quality non-conformance in Dynamics 365 Business Central (70.60.070.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Use Standard Production Orders Reports

## Implement corrective and preventative actions (70.60.080.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Plan to produce

### Use case management to record details about corrective and preventative actions on production orders in Dynamics 365 Supply Chain Management (70.60.080.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Cases > All cases
- Menu item: $mi=smmCaseManagement
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use case management to record corrective and preventive actions on production orders in Dynamics 365 Supply Chain Management (70.60.080.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Cases > All cases
- Menu item: $mi=smmCaseManagement
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Cases page, open a case to record the details of corrective and preventive actions taken on a production order so quality follow-up is tracked to closure. Questions to ask include how corrective actions are assigned and monitored. Listen for indicators such as open actions with no owner, overdue follow-ups, or actions tracked outside the system.

Test cases:

- `70.60.080.100.100.100` Create a case for corrective action — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.080.100.100.200` Link the case to a production order — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.080.100.100.300` View a corrective-action case — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use case management to record details about corrective and preventative actions on production orders in Dynamics 365 Business Central (70.60.080.101)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Production > Manufacturing

Link cases with specific production orders, items, or lots

### Use corrective and preventative (CAPA) management to record details about CAPA cases in Dynamics 365 Supply Chain Management (70.60.080.120)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > CAPA cases
- Menu item: $mi=smmCAPATable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Use corrective and preventive action management to record CAPA cases in Dynamics 365 Supply Chain Management (70.60.080.120.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > CAPA cases
- Menu item: $mi=smmCAPATable
- Functional area: Functional areas > Operations > Production > Manufacturing quality

On the CAPA cases page, manage corrective and preventive action cases end to end — typically created from the Create CAPA case action on an inspected Quality order or Non conformance — so systemic quality problems are investigated and resolved with documented actions. Questions to ask include how CAPA is triggered and what closure evidence is needed. Listen for indicators such as recurring defects, audit findings, or a formal CAPA process requirement.

Test cases:

- `70.60.080.120.100.100` Create a CAPA case from a quality record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.080.120.100.200` Record CAPA actions and close — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.080.120.100.300` View a CAPA case — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Integrate to a third-party for corrective and preventative actions with Dynamics 365 Supply Chain Management (70.60.080.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Integrate with a third party for corrective and preventive actions in Dynamics 365 Supply Chain Management (70.60.080.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Non conformances page, capture the non conformance and open Inquiries > Related CAPA cases so corrective-action data is linked from the same quality record, whether CAPA is owned in D365 or an external system. Questions to ask include which external system owns CAPA and how data is exchanged. Listen for indicators such as a dedicated external QMS tool, integration requirements, or duplicate quality data entry.

Test cases:

- `70.60.080.200.100.100` Record a non conformance for CAPA — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.080.200.100.200` View related CAPA cases — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use non conformance corrective actions on production orders in Dynamics 365 Supply Chain Management (70.60.080.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use non conformance corrective actions on production orders in Dynamics 365 Supply Chain Management (70.60.080.300.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: $mi=InventNonConformanceTable
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Non conformances page, select Corrections to add corrective actions to a production non conformance so the fix is recorded and tracked against the originating problem. Questions to ask include how corrective actions are verified as effective. Listen for indicators such as repeat non conformances, unverified fixes, or missing effectiveness checks.

Test cases:

- `70.60.080.300.100.100` Add a corrective action to a non conformance — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `70.60.080.300.100.200` View corrective actions on a non conformance — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
