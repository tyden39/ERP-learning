# Process outbound goods (60.40.000.000)

End-to-end process: **Inventory to deliver** (60.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4 Manage logistics and warehousing
- Functional area: Business process catalog > Inventory to deliver

Processing outbound goods in Dynamics 365 finance and operations apps covers sales order picking, packing, shipping, transfer orders, and crew requisitions. It supports batch and order picking, packing station management, carrier integration, and real-time inventory deduction. It can automate backorder management and provide shipment tracking.


## Allocate goods (60.40.015.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Allocation in Dynamics 365 finance and operations apps reserves inventory for outbound orders, ensuring goods are available for picking. The system can allocate based on order priority, location, and inventory status.

### Use Picking list registrations to allocate and reserve inventory from orders in Dynamics 365 Supply Chain Management (60.40.015.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Operations > Item management

n Dynamics 365, "Use Picking List Registrations" refers to the process of confirming and updating information related to the picking list, which is a document used to identify items and quantities to be picked from inventory for fulfilling orders. This registration process ensures the accuracy of the pick, records serial numbers or batch details, and ultimately completes the output order lines.

#### Use Picking list registrations to allocate and reserve inventory from orders in Dynamics 365 Supply Chain Management (60.40.015.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Operations > Item management

Use Picking list registrations to allocate and reserve inventory from orders in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.015.100.100.100` Perform use picking list registrations to allocate and reserve inventory from orders — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.015.100.100.200` Review use picking list registrations to allocate and reserve inventory from orders results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Picking list registrations to allocate and reserve inventory from orders in Dynamics 365 Business Central (60.40.015.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

View all available lots/license plates, break if Setup allows, to reserve - does not consume pick, holds it in reserve

### Use the Picking workbench to allocated and generate picking lists in Dynamics 365 Supply Chain Management (60.40.015.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

In Microsoft Dynamics 365, the Picking Workbench is a tool used to generate and manage picking lists for outbound work. It helps consolidate order lines, define routes, and optimize the picking process, potentially directing work to mobile devices. This workbench facilitates the creation of a consolidated picking list, which can then be used to pick materials and prepare for shipping.

#### Configure box definitions in Dynamics 365 Supply Chain Management (60.40.015.200.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Picking workbench > Box definitions
- Menu item: &mi=Display:MCRPackingboxTable
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Inventory management > Setup > Picking workbench > Box definitions for the parent scenario.

Test cases:

- `60.40.015.200.030.010` Create box definition — Create box definition for Configure box definitions in Dynamics 365 Supply Chain Management.
- `60.40.015.200.030.020` View box definition — View box definition for Configure box definitions in Dynamics 365 Supply Chain Management.
- `60.40.015.200.030.030` Delete box definition — Delete box definition for Configure box definitions in Dynamics 365 Supply Chain Management.

#### Configure workbench profiles in Dynamics 365 Supply Chain Management (60.40.015.200.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Picking workbench > Workbench profiles
- Menu item: &mi=Display:MCRPickingWorkbenchProfile
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Configure and maintain Inventory management > Setup > Picking workbench > Workbench profiles for the parent scenario.

Test cases:

- `60.40.015.200.040.010` Create workbench profile — Create workbench profile for Configure workbench profiles in Dynamics 365 Supply Chain Management.
- `60.40.015.200.040.020` View workbench profile — View workbench profile for Configure workbench profiles in Dynamics 365 Supply Chain Management.
- `60.40.015.200.040.030` Delete workbench profile — Delete workbench profile for Configure workbench profiles in Dynamics 365 Supply Chain Management.

#### Use the Picking workbench to allocated and generate picking lists in Dynamics 365 Supply Chain Management (60.40.015.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the Picking workbench to allocated and generate picking lists in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.015.200.100.100` Perform use the picking workbench to allocated and generate picking lists — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.015.200.100.200` Review use the picking workbench to allocated and generate picking lists results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use the Picking workbench to allocated and generate picking lists in Dynamics 365 Business Central (60.40.015.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

View all available lots/license plates, break if Setup allows, to assign to specific shipments

### Use Reservations to allocate inventory to specific orders in Dynamics 365 Supply Chain Management (60.40.015.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

In Dynamics 365, "Use Reservations" means allocating specific inventory items to fulfill particular sales orders, production orders, or other demand types. This process ensures that the needed inventory is readily available and not inadvertently used for other purposes. It's a way to manage inventory in a more deterministic manner, especially when dealing with limited stock items or high-demand products.

#### Use Reservations to allocate inventory to specific orders in Dynamics 365 Supply Chain Management (60.40.015.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Use Reservations to allocate inventory to specific orders in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.015.300.100.100` Perform use reservations to allocate inventory to specific orders — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.015.300.100.200` Review use reservations to allocate inventory to specific orders results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Reservations to allocate inventory to specific orders in Dynamics 365 Business Central (60.40.015.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Reservation option on SO, PO, Quotes, allows inventory to be reserved but still available for view to determine if needed elsewhere.

### Use marking to hard allocation specific inbound goods to specific outbound orders in Dynamics 365 Supply Chain Management (60.40.015.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Operations > Item management > Engineering

In Dynamics 365 (Dynamics 365), "Use marking" refers to the process of establishing a permanent link between a supply transaction and a demand transaction for the same item. This differs from pegging, which is a dynamic link generated by master planning during coverage. Marking is used to ensure accurate costing, particularly when using FIFO (First In, First Out) or LIFO (Last In, First Out) inventory costing methods. It also supports non-costing scenarios like tracing specific batches or serial numbers.

#### Use marking to hard allocation specific inbound goods to specific outbound orders in Dynamics 365 Supply Chain Management (60.40.015.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Picking workbench
- Menu item: WHSPickingWorkbench
- Functional area: Functional areas > Operations > Item management > Engineering

Use marking to hard allocation specific inbound goods to specific outbound orders in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.015.400.100.100` Perform use marking to hard allocation specific inbound goods to specific outbound orders — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.015.400.100.200` Review use marking to hard allocation specific inbound goods to specific outbound orders results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use marking to hard allocation specific inbound goods to specific outbound orders in Dynamics 365 Business Central (60.40.015.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

On PO, fill in details regarding customer and sales order allocate specific items

## Release goods for picking (60.40.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Releasing goods for picking in Dynamics 365 finance and operations apps moves orders to a status where pick tickets are generated, and warehouse staff are instructed to pick items.

### Manually release picking work to the warehouse in Dynamics 365 Supply Chain Management (60.40.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Release to warehouse > Automatic release of sales orders
- Menu item: WHSLoadReleaseToWarehouse
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

In Dynamics 365, manually releasing picking work means a user explicitly initiates the process of creating and assigning pick work for a sales order or other relevant document. This is in contrast to automatic release, where Dynamics 365 might automatically generate pick work based on pre-defined criteria or user settings.

#### Manually release picking work to the warehouse in Dynamics 365 Supply Chain Management (60.40.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Release to warehouse > Automatic release of sales orders
- Menu item: WHSLoadReleaseToWarehouse
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Manually release picking work to the warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.020.100.100.100` Perform manually release picking work to the warehouse — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.020.100.100.200` Review manually release picking work to the warehouse results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Releasing picking work to the warehouse in batch automatically in Dynamics 365 Supply Chain Management (60.40.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Release to warehouse > Automatic release of sales orders
- Menu item: WHSLoadReleaseToWarehouse
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

In Dynamics 365, manually releasing picking work means a user explicitly initiates the process of creating and assigning pick work for a sales order or other relevant document. This is in contrast to automatic release, where Dynamics 365 might automatically generate pick work based on pre-defined criteria or user settings.

#### Releasing picking work to the warehouse in batch automatically in Dynamics 365 Supply Chain Management (60.40.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Release to warehouse > Automatic release of sales orders
- Menu item: WHSLoadReleaseToWarehouse
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Releasing picking work to the warehouse in batch automatically in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.020.200.100.100` Perform releasing picking work to the warehouse in batch automatically — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.020.200.100.200` Review releasing picking work to the warehouse in batch automatically results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually release picking work to the warehouse in Dynamics 365 Business Central (60.40.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

This process consists of three main steps.  1. Define worker skills 2. Define skill requirements for projects 3. Perform a skill gap analysis

### Releasing picking work to the warehouse in batch automatically in Dynamics 365 Business Central (60.40.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Microsoft Project enables organizations to define project stakeholders, including internal team members, external partners, and key decision-makers. Stakeholder information can be captured in project plans, linked to tasks and deliverables, and integrated with communication and reporting tools. When integrated with Dynamics 365 finance and operations apps, stakeholder data supports project governance, communication planning, and compliance tracking.

## Process warehouse work and waves (60.40.025.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Inventory to deliver

Process warehouse work and waves is part of the Inventory to deliver business process (added per the 2026-07-10 L1-L3 structure review, A2).

### Process and complete warehouse work in Dynamics 365 Supply Chain Management (60.40.025.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Process and complete warehouse work.

#### Process and complete warehouse work in Dynamics 365 Supply Chain Management (60.40.025.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

On the All work page, review, process, and complete outbound warehouse work (picks and puts), or cancel work when needed. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.40.025.100.100.100` View and process warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.025.100.100.200` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure generally available products in Dynamics 365 Supply Chain Management (60.40.025.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Product filters > Generally available products
- Menu item: $mi=Display:WHSFilterGenerallyAvail
- Functional area: Functional areas > Operations > Item management

Define generally available product filters by start date or time, item group, and Code 1. Ask which products must remain generally available, when availability starts, and which item-group or code criteria control the policy; listen for policy exceptions and date-driven changes.

Test cases:

- `60.40.025.100.200.100` Create a generally available product filter — Create a generally available product filter using the captured grid fields.
- `60.40.025.100.200.200` Delete a generally available product filter — Invoke Delete for the selected generally available product filter.

#### Create and configure wave notification policies in Dynamics 365 Supply Chain Management (60.40.025.100.300)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Waves > Wave notification policies
- Menu item: $mi=Display:WhsWaveNotificationPolicy
- Functional area: Functional areas > Operations > Item management

A warehouse manager or configuration specialist defines a wave notification policy when the team needs a clear response to wave execution events. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Waves > Wave notification policies to maintain the policy identifier and description. On the General tab, review Send notification on, To wave creator, and To role against the agreed operating responsibility. For example, notifications about wave batch errors can be directed to the warehouse role responsible for investigating failures rather than to a broad administrator role. Assign the policy to the relevant wave template so that waves using that template use the intended notification setup. For batch execution notifications, also review the warehouse management parameters that enable wave processing in batch and control whether batch notifications are disabled. The documented notification flow uses business events and the Action center; saving a policy alone does not demonstrate that a message has been delivered. Keep policy maintenance separate from running waves or deliberately creating a processing error. Questions to ask include which wave events require a response, who covers that response when the wave creator is unavailable, and how the team confirms that an alert reached the responsible people. Listen for indicators such as unmonitored batch failures, notifications sent to overly broad roles, or policies that have not been assigned to the intended templates.

Test cases:

- `60.40.025.100.300.100` Create a wave notification policy — Create a wave notification policy using the captured fields.
- `60.40.025.100.300.200` Delete a wave notification policy — Invoke Delete for the selected policy.
- `60.40.025.100.300.300` Update events and recipients for an existing wave notification policy — Update events and recipients for an existing wave notification policy. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure Wave process methods in Dynamics 365 Supply Chain Management (60.40.025.100.400)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Waves > Wave process methods
- Menu item: &mi=Display:WHSPostMethod
- Functional area: Functional areas > Operations > Item management

A warehouse configuration specialist reviews wave process methods when preparing the actions that wave templates can use. In Dynamics 365 Supply Chain Management, open Warehouse management > Setup > Waves > Wave process methods to inspect Method name, Method position, Wave template type, and Make method repeatable. Wave methods define actions such as creating or distributing work, and the available methods depend on the wave template type. A developer can provide additional methods when the standard actions do not meet an agreed requirement. Reviewing the available methods on this page is distinct from selecting and arranging methods on an individual wave template. For example, replenishment or containerization can be included in the method sequence for a shipping template when the corresponding operation is required. Review the purpose and repeatability of a method before changing its setup, and coordinate changes with the owners of templates that use it. Treat Regenerate methods and Add new methods as separate maintenance actions whose effects must be understood before they are used. Questions to ask include which processing actions the warehouse needs, what justifies a repeated method in the sequence, and who governs changes to custom methods. Listen for indicators such as undocumented custom actions, confusion between method availability and template selection, or changes made without reviewing dependent templates.

Test cases:

- `60.40.025.100.400.100` Update wave process method — ### Update wave process method  Expected result: Only the approved fields change, the complete original identity remains unchanged, and the same-company reopened values match the supplied changes.  - 1. **Open the configured page.** In `@companyId`, navigate to `Warehouse management > Setup > Waves > Wave process methods` using `&mi=Display:WHSPostMethod`. Confirm `WHSPostMethod` and the company before changing anything. - 2. **Select the exact record.** Locate the row matching `Method name` = `@methodName` through `WHSPostMethod_PostMethodName`, `Wave template type` = `@waveTemplateType` through `WHSPostMethod_WaveTemplateType`, `Method position` = `@methodPosition` through `WHSPostMethod_PostMethodPos`. Require exactly one match in `@companyId`; report missing or ambiguous identity without mutation. Capture the displayed key and current values. - 3. **Set Make method repeatable.** set `WHSPostMethod_RepeatableStep` (Make method repeatable) to `@makeMethodRepeatable`; confirm the displayed Yes/No value exactly matches the supplied boolean. - 4. **Save once.** Click the observed `SystemDefinedSaveButton` (Save). Retain any validation error; do not substitute another value or retry the mutation automatically. - 5. **Read back independently.** Reopen the same menu in `@companyId` and locate the identical record using `Method name` = `@methodName`, `Wave template type` = `@waveTemplateType`, `Method position` = `@methodPosition`. Compare every supplied assignment: `Make method repeatable` against `@makeMethodRepeatable`. A visible value before Save or a Save invocation alone is not persistence verification.
- `60.40.025.100.400.200` Regenerate wave process methods — Use the captured Regenerate methods action on Wave process methods.
- `60.40.025.100.400.300` Add new wave process methods — Use the captured Add new methods action on Wave process methods.

#### Configure Wave step codes in Dynamics 365 Supply Chain Management (60.40.025.100.500)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Waves > Wave step codes
- Menu item: &mi=Display:WHSWaveStepCode
- Functional area: Functional areas > Operations > Item management

A warehouse configuration specialist maintains wave step codes when a wave method must refer to a particular replenishment, containerization, label printing, load building, or sorting template. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Waves > Wave step codes to maintain the Wave step code, Wave step description, and Wave step type. Define each code for the intended step type and use a unique code and associated identifier across the wave step types. A descriptive name helps users select the right code instead of relying on matching free text. After defining the code, coordinate its assignment on the target template and on the corresponding method in the wave template. For example, the replenishment method and the intended replenishment template use the same replenishment wave step code to establish the connection. Creating a code alone does not complete those assignments or demonstrate successful wave processing. Review affected template references before changing the code setup. Questions to ask include how teams distinguish templates serving different warehouse needs, who maintains matching references, and how changes are checked across the legal entities using the process. Listen for indicators such as free-text mismatches, similar template names, or wave methods that are not linked to the intended target template.

Test cases:

- `60.40.025.100.500.100` Create wave step code — Use the captured create action on Wave step codes.
- `60.40.025.100.500.200` Update wave step code — Use the captured update action on Wave step codes.
- `60.40.025.100.500.300` Delete wave step code — Use the captured delete action on Wave step codes.

#### Configure Outbound configuration wizard in Dynamics 365 Supply Chain Management (60.40.025.100.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Wizards > Outbound configuration wizard
- Menu item: &mi=Display:WHSWarehouseInitiationWizard
- Functional area: Functional areas > Operations > Item management

Configure the captured Warehouse management setup surface using only profile-confirmed actions and controls.

Test cases:

- `60.40.025.100.600.100` Start outbound configuration wizard — ### Start outbound configuration wizard  Expected result: One explicitly requested Next transition has its actual page/error retained in the same company; completion or generated setup is not asserted.  - 1. In the explicitly approved `@companyId`, navigate to the existing `Warehouse management > Setup > Wizards` menu and open Display menu `WHSWarehouseInitiationWizard`. Confirm actual form `WHSWarehouseInitiationWizard` and company; the historical USMF capture is not a default. - 2. Review the observed `Welcome` page and retain the company and initial page state. Do not enter warehouse policies, choose a sample warehouse or initialize shared base data implicitly. - 3. Choose the observed `Next` control once only when advancement is explicitly requested. Retain the actual resulting wizard page or validation error; do not infer completion from a tab caption. - 4. End this bounded advancement request at its returned surface. Do not advance again, select policy defaults, invoke a completion action or replay an uncertain effect. Generated warehouse records or initialized base data require their own exact approved procedure and independent persisted comparison.

#### Initialize warehouse management in Dynamics 365 Supply Chain Management (60.40.025.100.700)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Wizards > Warehouse management initiation wizard
- Menu item: &mi=Display:WHSManagementInitiationWizard
- Functional area: Functional areas > Operations > Item management

Use the cached wizard entry surface only for captured Next and Cancel actions; stop before uncaptured wizard-page controls.

Test cases:

- `60.40.025.100.700.100` Advance the warehouse management initiation wizard — Test type: Named action: Next. Execute only the cached-profile actions; stop at every stated uncaptured boundary.
- `60.40.025.100.700.200` Cancel the warehouse management initiation wizard — Test type: Named action: Cancel. Execute only the cached-profile actions; stop at every stated uncaptured boundary.

### Process and release outbound waves in Dynamics 365 Supply Chain Management (60.40.025.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound waves > Shipment waves > All waves
- Menu item: WHSWaveTableListPageOpen
- Functional area: Functional areas > Operations > Item management

Process and release outbound waves.

#### Configure wave load building templates in Dynamics 365 Supply Chain Management (60.40.025.200.040)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Load > Wave load building templates
- Menu item: &mi=Display:WHSLoadBuildTemplate
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/advanced-load-building-during-wave; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

A warehouse configuration owner maintains wave load building templates before enabling or changing advanced load assignment during outbound wave processing. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Load > Wave load building templates. The relevant wave template must include the buildLoads method, and its Wave step code links that method instance to the corresponding load building template. Review Sequence number and Load build template name to identify the template and its evaluation order, then coordinate Load template ID, Equipment and Load mix group ID with the intended capacity and item-combination rules. Load template ID is used for new loads and matching existing loads, while Equipment is matched on existing loads and carried to new loads. Use open loads governs consideration of existing loads, including the distinction between any qualifying open load and the load assigned to the wave; Create loads controls creation when no existing load matches. For example, a design can reuse a qualifying open load while keeping incompatible item groups on separate loads through the linked mix group. Validate volumetrics controls weight and volume checks as load lines are added. Allow load line split uses the load template's maximum quantity only, not its weight or volume limits, and is different from Allow load split during ship confirm on the load template. Coordinate selection and grouping requirements with the owners of the template query and Break by setup before operational validation, because those choices influence which lines share a load. Questions to ask include how shipments should share existing loads, which equipment or item combinations require separation, and how quantity limits differ from weight or volume constraints. Listen for indicators such as unexpected load proliferation, unintended reuse of an open load, or an assumption that quantity-based line splitting also resolves a weight or volume limit.

Test cases:

- `60.40.025.200.040.010` Create wave load building template — Create wave load building template for Configure wave load building templates in Dynamics 365 Supply Chain Management.
- `60.40.025.200.040.020` View wave load building template — View wave load building template for Configure wave load building templates in Dynamics 365 Supply Chain Management.
- `60.40.025.200.040.030` Delete wave load building template — Delete wave load building template for Configure wave load building templates in Dynamics 365 Supply Chain Management.
- `60.40.025.200.040.040` Edit query for wave load building template — Edit query for wave load building template for Configure wave load building templates in Dynamics 365 Supply Chain Management.
- `60.40.025.200.040.050` Attempt to create wave load building template without wave step code — Attempt to create wave load building template without wave step code for Configure wave load building templates in Dynamics 365 Supply Chain Management.

#### Configure shipment consolidation policies in Dynamics 365 Supply Chain Management (60.40.025.200.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Release to warehouse > Shipment consolidation policies
- Menu item: &mi=Display:WHSShipConsolidationPolicy
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/consolidate-shipments-automatic; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/consolidate-shipments-load-planning-workbench; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/consolidate-shipments-manual-form; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/consolidate-shipments-manual-workbench; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/consolidate-shipments-release-to-warehouse-override; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Configure and maintain Warehouse management > Setup > Release to warehouse > Shipment consolidation policies for the parent scenario.

Test cases:

- `60.40.025.200.050.010` Create shipment consolidation policy — Create shipment consolidation policy for Configure shipment consolidation policies in Dynamics 365 Supply Chain Management.
- `60.40.025.200.050.020` View shipment consolidation policy — View shipment consolidation policy for Configure shipment consolidation policies in Dynamics 365 Supply Chain Management.
- `60.40.025.200.050.030` Delete shipment consolidation policy — Delete shipment consolidation policy for Configure shipment consolidation policies in Dynamics 365 Supply Chain Management.
- `60.40.025.200.050.040` Copy shipment consolidation policy — Copy shipment consolidation policy for Configure shipment consolidation policies in Dynamics 365 Supply Chain Management.
- `60.40.025.200.050.050` Create default shipment consolidation setup — Create default shipment consolidation setup for Configure shipment consolidation policies in Dynamics 365 Supply Chain Management.
- `60.40.025.200.050.060` Edit query for shipment consolidation policy — Edit query for shipment consolidation policy for Configure shipment consolidation policies in Dynamics 365 Supply Chain Management.
- `60.40.025.200.050.070` Add consolidation field to shipment consolidation policy — Add consolidation field to shipment consolidation policy for Configure shipment consolidation policies in Dynamics 365 Supply Chain Management.

#### Configure shipment consolidation templates in Dynamics 365 Supply Chain Management (60.40.025.200.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Release to warehouse > Shipment consolidation templates
- Menu item: &mi=Display:WHSShipConsolidationTemplate
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Configure and maintain Warehouse management > Setup > Release to warehouse > Shipment consolidation templates for the parent scenario.

Test cases:

- `60.40.025.200.060.010` Create shipment consolidation template — Create shipment consolidation template for Configure shipment consolidation templates in Dynamics 365 Supply Chain Management.
- `60.40.025.200.060.020` View shipment consolidation template — View shipment consolidation template for Configure shipment consolidation templates in Dynamics 365 Supply Chain Management.
- `60.40.025.200.060.030` Delete shipment consolidation template — Delete shipment consolidation template for Configure shipment consolidation templates in Dynamics 365 Supply Chain Management.

#### Process and release outbound waves in Dynamics 365 Supply Chain Management (60.40.025.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound waves > Shipment waves > All waves
- Menu item: WHSWaveTableListPageOpen
- Functional area: Functional areas > Operations > Item management

On the Waves page, process and release outbound waves so warehouse work is generated for the shipments in the wave, and reverse or cancel waves when needed. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.40.025.200.100.100` Process a wave — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.025.200.100.200` View work, loads, and shipments for a wave — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.025.200.100.300` Reverse or cancel a wave — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure outbound workload capacity in Dynamics 365 Supply Chain Management (60.40.025.200.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Waves > Outbound workload capacity
- Menu item: $mi=Display:WHSOutboundWorkloadCapacity
- Functional area: Functional areas > Operations > Item management

A warehouse manager or implementation consultant maintains outbound workload capacity when establishing or revising the throughput assumptions for a warehouse. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Waves > Outbound workload capacity to review the warehouse and its Load lines per hour value. The grid also shows Name and Site so the user can check the warehouse context before making a change. Agree the throughput value with the team responsible for outbound operations rather than copying a value from another warehouse. Keep the unit of measure clear: this setup records load lines per hour, not a shipment count or a weight limit. Review the entry when the operating assumptions change and hand the agreed capacity information to the people responsible for outbound planning. Maintaining this setup is separate from processing a wave or releasing warehouse work. Questions to ask include how outbound throughput is measured, who approves a revised capacity assumption, and what operating changes require that assumption to be reviewed. Listen for indicators such as seasonal staffing changes, inconsistent measures of a load line, or capacity estimates that no longer reflect the warehouse operation.

Test cases:

- `60.40.025.200.200.100` Create outbound workload capacity — Create an outbound workload-capacity row using the captured fields.
- `60.40.025.200.200.200` Delete outbound workload capacity — Invoke Delete for the selected capacity row.

#### Configure wave template in Dynamics 365 Supply Chain Management (60.40.025.200.710)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Waves > Wave templates
- Menu item: WHSWaveTemplateTable
- Functional area: Functional areas > Operations > Item management

A warehouse configuration specialist maintains wave templates when defining how released demand is grouped and processed for a warehouse operation. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Waves > Wave templates to maintain the template name, description, type, and sequence. Choose the warehouse scope and query criteria for the shipping, production order, or kanban demand that the template is intended to handle. The system uses the first template whose criteria match the released line, so place specific criteria before broader criteria. For example, a template for a particular customer requirement should be evaluated before a general template that would also match that demand. Decide which wave creation, processing, and release activities remain manual and which are automated; threshold-based automatic processing applies to shipping templates. On the Methods tab, select the actions required by the operation and review their order, including any relevant replenishment or containerization methods. Coordinate wave attributes, notification policies, work templates, and location directives with the people responsible for downstream picking work. Use Edit query to maintain matching criteria and Validate template to check the setup before a separate operational test; saving the record alone does not establish that the intended work will be created. Questions to ask include how released demand should be grouped, what exceptions require a person to intervene before work is released, and who verifies the effect of changes to template sequence or automation. Listen for indicators such as unexpected template selection, overly broad query criteria, or automatic release settings that bypass an intended operational control.

Test cases:

- `60.40.025.200.710.100` Create wave template — ### Create wave template  Expected result: The supplied new identity reopens in the same company and every supplied field compares exactly; otherwise report the actual validation/read-back failure.  - 1. **Open the configured page.** In `@companyId`, navigate to `Warehouse management > Setup > Waves > Wave templates` using `WHSWaveTemplateTable`. Confirm `WHSWaveTemplateTable` and the company before changing anything. - 2. **Validate the proposed record.** Resolve the required typed inputs and references before New. Search the complete identity in `@companyId`: `Wave template name` = `@waveTemplateName`. If it already exists, report the collision without creating or changing it. - 3. **Create the record.** Click the observed `SystemDefinedNewButton` (New). Use the explicit new-record field-entry steps below; existing identity fields remain immutable. - 4. **Set Wave template name.** set `visible field: Wave template name` (Wave template name) to `@waveTemplateName`; confirm the displayed value matches the supplied input. - 5. **Set Wave template description.** set `visible field: Wave template description` (Wave template description) to `@waveTemplateDescription`; confirm the displayed value matches the supplied input. - 6. **Set Wave template sequence.** set `visible field: Wave template sequence` (Wave template sequence) to `@waveTemplateSequence`; confirm the displayed value matches the supplied input. - 7. **Save once.** Click the observed `SystemDefinedSaveButton` (Save). Retain any validation error; do not substitute another value or retry the mutation automatically. - 8. **Read back independently.** Reopen the same menu in `@companyId` and locate the identical record using `Wave template name` = `@waveTemplateName`. Compare every supplied assignment: `Wave template name` against `@waveTemplateName`, `Wave template description` against `@waveTemplateDescription`, `Wave template sequence` against `@waveTemplateSequence`. A visible value before Save or a Save invocation alone is not persistence verification.
- `60.40.025.200.710.200` Delete wave template — Prerequisite: open the committed Wave template surface in USMF and use the captured `Delete` control. Verify one concrete objective: The captured Delete control is invoked for a selected Wave template record; no uncaptured confirmation dialog or deletion outcome is asserted.
- `60.40.025.200.710.300` Update wave template — Prerequisite: open the committed Wave template surface in USMF and use the captured `Save` control. Verify one concrete objective: The captured Wave template fields are changed and the Save control is invoked; no uncaptured downstream outcome is asserted.
- `60.40.025.200.710.400` Update wave template warehouse scope automation and methods — Update wave template warehouse scope automation and methods. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

## Pick goods (60.40.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Picking in Dynamics 365 finance and operations apps involves warehouse staff retrieving items from storage locations, often using system-directed logic and scanning for confirmation.

### Configure warehouse mobile app processes in Dynamics 365 Supply Chain Management (60.40.030.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure the warehouse mobile app navigation and reusable process steps in Dynamics 365 Supply Chain Management, including mobile device menus, menu items, and flow steps used to guide warehouse work.

#### Configure mobile device menu in Dynamics 365 Supply Chain Management (60.40.030.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Mobile device menu
- Menu item: &mi=Display:WHSRFMenu
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-mobile-devices-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/install-configure-warehouse-management-app; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/item-consolidation-location-utilization; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-cycle-counting-microsoft-dynamics-365-finance-operations-enterprise-edition-july-2017; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-mobile-device-menu; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-mobile-device-menu-item-register-received-items; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-authenticate-user-based

Configure and maintain Warehouse management > Setup > Mobile device > Mobile device menu for the parent scenario.

Test cases:

- `60.40.030.010.010.010` Create mobile device menu — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Compatibility `@name` must equal `@nameName`, `@description` must equal `@descriptionDescription`, and existing-record `@mobileDeviceMenu` must identify that same Name when provided. Reject conflicting aliases rather than silently selecting one.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@nameName` | `Name` | Name | | `@descriptionDescription` | `Description` | Description |  `@nameName` is the explicit nonempty string menu identity and `@descriptionDescription` is an optional explicit string. Retained `@mobileDeviceMenu`, when supplied for selection, must identify this same Name. Creating a menu header does not silently assign menu items or change a worker's menu.  ### Create Mobile device menus  Expected result: The new exact-key setup row is read back with the reviewed input values; dependent business processing is not implied.  - 1. Open Display menu item `WHSRFMenu` from `Warehouse management > Setup > Mobile device > Mobile device menu`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Treat `@nameName` as the exact nonempty menu Name. Assign Description only when `@descriptionDescription` is explicitly supplied; preserve an explicitly allowed empty string and compare supplied Description after reopening the same Name. - 3. Check for an existing row where `Name` (Name) equal to `@nameName`. A collision or uncertain identity stops Create without editing an existing row. - 4. Select `SystemDefinedNewButton` (New) to start the source-described new row. - 5. Set `Name` (Name) to the explicitly supplied `@nameName`. - 6. If `@descriptionDescription` is explicitly supplied, set `Description` (Description) to the explicitly supplied `@descriptionDescription`. Otherwise leave this field unassigned. - 7. Select `SystemDefinedSaveButton` (Save) once. Retain any validation error without substituting values or replaying the write. - 8. Leave and reopen this same menu item without changing the legal entity. Locate exactly `Name` (Name) equal to `@nameName` and compare `Name` (Name) against `@nameName`, `Description` (Description) against `@descriptionDescription` to the reviewed inputs. Only the same-key matching read-back satisfies persistence; Save alone is not success. Report missing, ambiguous or mismatching rows without another write.
- `60.40.030.010.010.020` View mobile device menu — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Compatibility `@name` must equal `@nameName`, `@description` must equal `@descriptionDescription`, and existing-record `@mobileDeviceMenu` must identify that same Name when provided. Reject conflicting aliases rather than silently selecting one.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@nameName` | `Name` | Name | | `@descriptionDescription` | `Description` | Description |  `@nameName` is the explicit nonempty string menu identity and `@descriptionDescription` is an optional explicit string. Retained `@mobileDeviceMenu`, when supplied for selection, must identify this same Name. Creating a menu header does not silently assign menu items or change a worker's menu.  ### View Mobile device menus  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WHSRFMenu` from `Warehouse management > Setup > Mobile device > Mobile device menu`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `Name` (Name) equal to `@nameName`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Read `Name` (Name) against `@nameName`, `Description` (Description) against `@descriptionDescription` without editing the selected record. - 4. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `60.40.030.010.010.030` Delete mobile device menu — Delete mobile device menu for Configure mobile device menu in Dynamics 365 Supply Chain Management.
- `60.40.030.010.010.100` Update the membership and order of an existing mobile device menu — Update the membership and order of an existing mobile device menu. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure mobile device menu items in Dynamics 365 Supply Chain Management (60.40.030.010.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Mobile device menu items
- Menu item: &mi=Display:WHSRFMenuItem
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/landed-cost/in-transit-processing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/register-material-consumption-hand-held-device; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/anchoring; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-mobile-devices-warehouse; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/control-warehouse-location-directives; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/display-older-batches-within-warehouses; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/install-configure-warehouse-management-app; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/item-consolidation-location-utilization; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mixed-license-plate-receiving; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mobile-device-complete-mixed-lp-menu; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mobile-device-move-by-template-menu; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mobile-device-movement-menu; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/over-pick-materials-for-production-and-batch-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/over-picking-for-sales-and-transfer-orders; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-line-grouping; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/pick-oldest-batch; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/piece-picking-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/sales-returns-unannounced; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-group-on-open-work-list; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/create-mobile-device-license-plate-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/define-cycle-counting-microsoft-dynamics-365-finance-operations-enterprise-edition-july-2017; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-mobile-device-menu; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/set-up-mobile-device-menu-item-register-received-items; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/unit-measure-stocking-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-authenticate-user-based; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-pack-containers-scenario; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehousing-mobile-device-app-license-plate-receiving

Configure and maintain Warehouse management > Setup > Mobile device > Mobile device menu items for the parent scenario.

Test cases:

- `60.40.030.010.020.010` Create mobile device menu item — Create mobile device menu item for Configure mobile device menu items in Dynamics 365 Supply Chain Management.
- `60.40.030.010.020.020` View mobile device menu item — View mobile device menu item for Configure mobile device menu items in Dynamics 365 Supply Chain Management.
- `60.40.030.010.020.030` Delete mobile device menu item — Delete mobile device menu item for Configure mobile device menu items in Dynamics 365 Supply Chain Management.
- `60.40.030.010.020.040` Configure work confirmation setup for mobile device menu item — Configure work confirmation setup for mobile device menu item for Configure mobile device menu items in Dynamics 365 Supply Chain Management.
- `60.40.030.010.020.050` Attempt to create mobile device menu item without mode — Attempt to create mobile device menu item without mode for Configure mobile device menu items in Dynamics 365 Supply Chain Management.
- `60.40.030.010.020.100` Update an existing mobile device menu item for an Indirect activity — Update an existing mobile device menu item for an Indirect activity. Require explicit company, exact existing identity, complete reviewed inputs and fresh before-images; no defaults, unrelated changes or replay after uncertain effects.

#### Configure mobile device steps in Dynamics 365 Supply Chain Management (60.40.030.010.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Mobile device steps
- Menu item: &mi=Display:WHSMobileAppFlowStepListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/mobile-app-titles-instructions; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-data-inquiry; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-detours; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-pack-containers-scenario; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-promoted-fields

Configure and maintain Warehouse management > Setup > Mobile device > Mobile device steps for the parent scenario.

Test cases:

- `60.40.030.010.030.100` Add mobile device step configuration — Add a menu-specific override and its explicitly requested language titles/instructions for exact Step ID + existing Menu item. Preserve default setup and other overrides. Reuse existing navigation and the conditional Add step configuration command; one dialog continuation and independent exact-scope readback follow.
- `60.40.030.010.030.200` View mobile device steps — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.010.030.300` Delete mobile device step configuration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.010.030.400` Create default mobile device step setup — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.

### Use cluster or cart style picking in Dynamics 365 Supply Chain Management (60.40.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

In Microsoft Dynamics 365 Supply Chain Management, cluster picking is a warehouse process where workers pick items for multiple orders simultaneously. It involves grouping similar items together, often on a cart or tote, and then picking those items for different sales orders during a single travel to the picking locations. This method is particularly effective for small order picking or quantities less than case quantities.

#### Use cluster or cart style picking in Dynamics 365 Supply Chain Management (60.40.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Use cluster or cart style picking in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.100.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.100.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.100.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Consolidated picking in Dynamics 365 Supply Chain Management (60.40.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

In Microsoft Dynamics 365 , "Use Consolidated Picking" refers to a feature that allows warehouse workers to generate one picking list for multiple orders. This feature, also known as "Pick Line Grouping," optimizes the picking process by combining multiple matching pick lines into a single pick execution step, reducing worker travel distance and improving efficiency.

#### Use Consolidated picking in Dynamics 365 Supply Chain Management (60.40.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Use Consolidated picking in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.200.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.200.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.200.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use Consolidated picking in Dynamics 365 Business Central (60.40.030.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Allows user (forklift driver) to pick inventory for multiple orders on one shipment

### Use the Picking workbench to manage picking work in Dynamics 365 Supply Chain Management (60.40.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

In Dynamics 365, the Picking Workbench is a tool for generating picking lists and routes for warehouse operations, facilitating efficient material retrieval and movement. It helps to optimize the picking process by grouping orders, defining routes, and directing work to mobile devices.

#### Use the Picking workbench to manage picking work in Dynamics 365 Supply Chain Management (60.40.030.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Use the Picking workbench to manage picking work in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.300.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.300.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.300.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the Picking workbench to manage picking work in Dynamics 365 Business Central (60.40.030.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

On location card, select option that uses the Picking process to select lot(s) to be picked

### Pick items to the production floor for production in Dynamics 365 Supply Chain Management (60.40.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

In Dynamics 365 Supply Chain Management, picking items for production on the shop floor involves several steps, including generating picking lists, creating warehouse work, and using the production floor execution interface. This process ensures that materials are available at the production location when needed for manufacturing.

#### Pick items to the production floor for production in Dynamics 365 Supply Chain Management (60.40.030.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Pick items to the production floor for production in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.400.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.400.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.400.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Pick items to the production floor for production in Dynamics 365 Business Central (60.40.030.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Allows users to manually select items for production based on consumption requirements

### Pick items on a transfer order manually in Dynamics 365 Supply Chain Management (60.40.030.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

To manually pick items for a transfer order in Dynamics 365 Supply Chain Management, end users would locate the transfer order in Dynamics to pic items for, and manually print or conduct work to all the transfer order to process for shipment.

#### Pick items on a transfer order manually in Dynamics 365 Supply Chain Management (60.40.030.500.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-transfer-order-posting; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Pick items on a transfer order manually in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.500.010.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.500.010.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.500.010.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Manage LATAM information for transfer orders (60.40.030.500.100)

- Work item type: System process
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Engineering
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-transfer-order-posting">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-transfer-order-posting</a> </div>

When you post an inventory transfer order in an extended LATAM section, you can add the information that's required for Latin American countries/regions.

Test cases:

- `60.40.030.500.100.100` Add LATAM-specific information to a transfer order packing slip before posting — When you post an inventory transfer order in an extended LATAM section, you can add the information that's required for Latin American countries/regions.

### Pick items on a transfer order manually in Dynamics 365 Business Central (60.40.030.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Allows users to manually select LPs or lots to move based on requirements

### Pick items on a sales order manually in Dynamics 365 Supply Chain Management (60.40.030.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

To manually pick items for a sales order in Dynamics 365 Supply Chain Management, you can navigate to the "Pick sales line manually" periodic task within Warehouse management and then use the "Pick" functionality to manually create picking lines and confirm the pick.

#### Pick items on a sales order manually in Dynamics 365 Supply Chain Management (60.40.030.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Pick items on a sales order manually in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.600.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.600.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.600.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Pick items on a sales order manually in Dynamics 365 Business Central (60.40.030.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Users can manually select lots based on customer requirements

### Generate a picking registration manually on a sales order in Dynamics 365 Supply Chain Management (60.40.030.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Picking registration lines manually on a sales order involves navigating to the order in Dynamics and entering details about the item, it's quantity and dimensions on where it is being picked from.  Then, posting the picking document to update the inventory on-hand.  This bypass all Advanced warehouse management within dynamics, including shipments and loading.

#### Generate a picking registration manually on a sales order in Dynamics 365 Supply Chain Management (60.40.030.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Customer experience > Sales execution > Order entry
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Generate a picking registration manually on a sales order in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.700.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.700.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.700.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Generate a picking registration manually on a sales order in Dynamics 365 Business Central (60.40.030.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

On Location Card, select options that allow user to view all lots and select lot(s) to be picked

### Use the warehouse mobile device to automatically direct users for picking in Dynamics 365 Supply Chain Management (60.40.030.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Mobile device application for picking orders in Dynamics can be configured to allow the system to direct the end user to pick a specific item including it's dimensions such as batch, location, and license plate.

#### Configure cluster profiles in Dynamics 365 Supply Chain Management (60.40.030.800.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Mobile device > Cluster profiles
- Menu item: &mi=Display:WHSClusterProfile
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/cluster-position-full; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/system-directed-cluster-pick; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Configure and maintain Warehouse management > Setup > Mobile device > Cluster profiles for the parent scenario.

Test cases:

- `60.40.030.800.050.100` Create cluster profile — ## Scoped inputs  Create requires `@dataAreaId` and a nonempty string `@name` supplied for this header. `@clusterProfileID` is the required selection input for existing-record View/Update, not a required Create input or an editable key. Create returns the observed nonempty `@createdClusterProfileID` string from the saved row; do not generate or assume that value. Cluster sorting and work-template inputs remain separately scoped and are not silently assigned by header Create.  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@sequenceNumber` is an integer; `@fieldName` and `@sorting` are explicitly accepted selection tokens. `@workOrderType` is an enum token and `@workTemplate` an existing template identifier. Missing policy choices are required inputs, never a reason to pick the first option.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@clusterProfileID` | `Cluster profile ID` | Cluster profile ID | | `@name` | `Name` | Name |  Required existing `@clusterProfileID` and observed output `@createdClusterProfileID` are nonempty strings. `@name` is an explicit string, equal to canonical Update `@updatedName` if both are supplied. `@sequenceNumber` is an integer only for a requested sorting-line comparison; `@sorting` and `@workOrderType` are explicit accepted tokens, and `@workTemplate` is an existing identifier.  ### Create cluster profile  Expected result: The new cluster-profile header has the explicitly supplied Name. Its observed Cluster profile ID and Name are compared on the same row after reopening; this does not assert that cluster sorting, work-template assignments or mobile picking have been configured.  - 1. Open Display menu item `WHSClusterProfile` from `Warehouse management > Setup > Mobile device > Cluster profiles`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Validate that `@name` is an explicitly supplied nonempty string. Review the intended header and existing profile names for a possible duplicate. If a matching configuration already exists or identity is uncertain, report it without creating a duplicate or updating an arbitrary existing row. - 3. Select `SystemDefinedNewButton` (New) once to start a cluster profile, as described by the owning Create procedure. - 4. In the new header, enter `@name` in the observed field labelled **Name**. Preserve the application's Cluster profile ID behavior; do not invent an editable ID control, enter a generated key, assign sorting rules or choose a work template. - 5. Select `SystemDefinedSaveButton` (Save) once. A validation error is a failure: retain its exact message and do not substitute a different value or replay the write. - 6. On the resulting selected row, read the observed **Cluster profile ID** and **Name** columns. Retain the actual nonempty ID as output `@createdClusterProfileID` and compare Name with `@name`. If no unambiguous ID or matching row is available, retain the possibly changed state and report uncertain persistence without another write. - 7. Leave and reopen the same menu item in the same legal entity. Locate exactly the row whose **Cluster profile ID** equals the observed `@createdClusterProfileID`; compare both the ID and Name with the captured ID and supplied `@name`. Report missing, ambiguous or mismatching values without replay. Only a matching same-ID read-back satisfies header persistence; Save alone is not success.
- `60.40.030.800.050.200` View cluster profile — ## Scoped inputs  Create requires `@dataAreaId` and a nonempty string `@name` supplied for this header. `@clusterProfileID` is the required selection input for existing-record View/Update, not a required Create input or an editable key. Create returns the observed nonempty `@createdClusterProfileID` string from the saved row; do not generate or assume that value. Cluster sorting and work-template inputs remain separately scoped and are not silently assigned by header Create.  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@sequenceNumber` is an integer; `@fieldName` and `@sorting` are explicitly accepted selection tokens. `@workOrderType` is an enum token and `@workTemplate` an existing template identifier. Missing policy choices are required inputs, never a reason to pick the first option.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@clusterProfileID` | `Cluster profile ID` | Cluster profile ID | | `@name` | `Name` | Name |  Required existing `@clusterProfileID` and observed output `@createdClusterProfileID` are nonempty strings. `@name` is an explicit string, equal to canonical Update `@updatedName` if both are supplied. `@sequenceNumber` is an integer only for a requested sorting-line comparison; `@sorting` and `@workOrderType` are explicit accepted tokens, and `@workTemplate` is an existing identifier.  ### View Cluster profiles  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WHSClusterProfile` from `Warehouse management > Setup > Mobile device > Cluster profiles`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `Cluster profile ID` (Cluster profile ID) equal to `@clusterProfileID`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Expand General. If a sorting-line comparison was requested, expand Cluster sorting and select exactly Sequence number `@sequenceNumber` within this profile; compare Field name and Sorting with the explicitly supplied `@fieldName` and `@sorting`. For a requested work-template comparison, expand Cluster work template and locate the exact Work order type + Work template pair `@workOrderType` + `@workTemplate` within this profile. Return missing, duplicate or mismatching children without selecting a neighboring row. - 4. Read `Cluster profile ID` (Cluster profile ID) against `@clusterProfileID`, `Name` (Name) against `@name` without editing the selected record. - 5. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `60.40.030.800.050.300` Update cluster profile — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.800.050.400` Delete cluster profile — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.800.050.500` Attempt to create a cluster profile without a name — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Use the warehouse mobile device to automatically direct users for picking in Dynamics 365 Supply Chain Management (60.40.030.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Use the warehouse mobile device to automatically direct users for picking in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.800.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.800.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.800.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the warehouse mobile device to automatically direct users for picking in Dynamics 365 Business Central (60.40.030.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Set auto pick on hand-held - simplifies picking process for users

### Use the warehouse mobile device and allow user to direct their own picking path in Dynamics 365 Supply Chain Management (60.40.030.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

The mobile application for picking work against orders in Dynamics can be configured to allow end users to pick from the location they desire, rather than from the system direction.  This is typically used in very small warehouse scenarios, including where tracking of items or FEFO strategy for picking is not required.

#### Use the warehouse mobile device and allow user to direct their own picking path in Dynamics 365 Supply Chain Management (60.40.030.900.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Work > All work
- Menu item: WHSWorkTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/report-finished-non-license-plate-controlled-location-2016-11; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/configure-task-based-wave-label-printing; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/location-directive-inventory-picking-aging; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/manage-warehouse-workers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/work-blocking-reasons

Use the warehouse mobile device and allow user to direct their own picking path in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.030.900.100.100` View warehouse work — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.900.100.200` Process or complete warehouse work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.030.900.100.300` Cancel warehouse work — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use the warehouse mobile device and allow user to direct their own picking path in Dynamics 365 Business Central (60.40.030.901)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Allow manual picking, Setup hand held device - requires manual entry of lots picked

## Pack goods (60.40.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Packing in Dynamics 365 finance and operations apps involves consolidating picked items into containers, generating packing slips, and preparing goods for shipment.

### Configure packing operations in Dynamics 365 Supply Chain Management (60.40.040.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure packing operations in Dynamics 365 Supply Chain Management, including packing classes, packing profiles, packing stations, and outbound sorting templates used to prepare and sort packed goods for shipment.

#### Configure outbound sorting template in Dynamics 365 Supply Chain Management (60.40.040.010.010)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Packing > Outbound sorting template
- Menu item: &mi=Display:WHSOutboundSortTemplate
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-sorting; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

A warehouse configuration specialist maintains outbound sorting templates when packed containers should be grouped at sorting positions before the final shipping handoff. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Packing > Outbound sorting template to identify the template, define its type and warehouse applicability, and agree sort verification, position assignment, and work creation on position close. Automatic position assignment guides inventory to a position when the configured template breaks permit it; manual assignment asks the worker to choose the position. The Create work on position close choice determines whether movement work is created or inventory is immediately picked to the order when the position closes. Configure the query sorting and corresponding template breaks together so that the grouping rule matches the intended separation, such as carrier service. Coordinate the template with the sorting location setup, container packing policy, mobile menu, and relevant work/location rules rather than assuming that saving a template enables the entire flow. For example, containers for different carrier services can need separate pallet positions before loading. This setup task does not sort containers, close a position, or confirm a shipment. Questions to ask include what must stay together on a pallet, who verifies the destination position, and how the move from sorting to shipping should be recorded. Listen for indicators such as mixed-service pallets, unexpected position assignments, or closed positions with no clear movement handoff.

Test cases:

- `60.40.040.010.010.100` Create outbound sorting template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.010.200` View outbound sorting template — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.010.300` Update outbound sorting template — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.010.400` Delete outbound sorting template — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.010.500` Edit outbound sorting template query — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.010.600` Configure outbound sorting template breaks — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.

#### Configure packing classes in Dynamics 365 Supply Chain Management (60.40.040.010.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Packing > Packing classes
- Menu item: &mi=Display:WHSPackageClass
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Warehouse management > Setup > Packing > Packing classes for the parent scenario.

Test cases:

- `60.40.040.010.020.100` Create packing class — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.020.200` View packing class — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.020.300` Update packing class — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.020.400` Delete packing class — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure packing profiles in Dynamics 365 Supply Chain Management (60.40.040.010.030)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Packing > Packing profiles
- Menu item: &mi=Display:WHSPackProfile
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/print-container-labels; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/put-to-wall-put-to-store; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-pack-containers-scenario; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-packing-containers

A warehouse configuration specialist maintains packing profiles when workers need a consistent set of defaults for starting and continuing packing operations. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Packing > Packing profiles to maintain a profile ID and description, select the container packing policy, and define the container ID mode and default container type. Decide whether the next container should be created automatically when the current one closes and shipment lines remain, and whether a container label should be printed at creation. Automatic identification, container creation, and label printing are separate choices; coordinate numbering and label setup rather than treating a default profile as proof that a printer or carrier integration is ready. Profiles can be selected when a packing operation starts or assigned as worker defaults. When a worker's selected packing profile already specifies a container packing policy, that policy cannot be independently changed in the worker setup. For example, two packing teams can need different default package types while sharing an approved closing and release policy. Review dependent workers before changing an existing profile so their next packing session receives the intended defaults. Questions to ask include how workers identify containers, when another container should be offered, and which team owns label and package defaults. Listen for indicators such as repeated manual selections, unwanted empty containers, or workers starting with the wrong packing policy.

Test cases:

- `60.40.040.010.030.100` Create packing profile — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.030.200` View packing profile — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.030.300` Update packing profile — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.030.400` Delete packing profile — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure packing station setup in Dynamics 365 Supply Chain Management (60.40.040.010.040)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Packing > Packing station setup
- Menu item: &mi=Display:WHSPackingWorkLocationSetup
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-work

A warehouse configuration specialist maintains packing station setup when a specific warehouse packing location should create and track packing work. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Packing > Packing station setup to identify the warehouse and packing location, then decide whether Create packing work applies. Coordinate the location with a location profile whose location type matches the company's configured packing location type. When enabled for the location, packing work is created as items are delivered there and includes links to the related load lines, supporting packing and shipment of partial loads when the wider shipping setup permits it. The system maintains that work through container close and reopen activities; setting up the station is not the same as performing those activities. Before enabling Create packing work, make sure the station is empty, with no items present. Plan that change with the packing supervisor instead of changing an active station during an uncontrolled handoff. For example, a station handling part of a load can need work visibility distinct from the original picking work. Questions to ask include which locations are genuine packing stations, how partially packed loads are tracked, and when the team can safely enable the behavior. Listen for indicators such as packed and unpacked quantities being confused, inventory arriving at an unrecognized packing location, or setup changes made while items are still at the station.

Test cases:

- `60.40.040.010.040.100` Create packing station setup — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.040.200` View packing station setup — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.040.300` Update packing station setup — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.010.040.400` Delete packing station setup — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage customer sets in Dynamics 365 Finance (60.40.040.020)

- Work item type: Scenario
- Status: 40 - Published
- Module: Accounts receivable
- Products: Supply Chain Management
- Menu item: &mi=LTMCustAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.

#### Configure customer sets (60.40.040.020.100)

- Work item type: System process
- Status: 30 - Updated
- Module: Accounts receivable
- Products: Supply Chain Management
- Menu path: Accounts receivable > Setup > LATAM >  Customers set
- Menu item: &mi=LTMCustAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set</a> </div>

Test cases:

- `60.40.040.020.100.100` Create a customer set — You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.
- `60.40.040.020.100.110` Typed Read: Read the exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-customer-sets version: 2.0-pilot description: Use to inspect the source-only typed definition for LTMAccountTypeGroups; not a verified UI or execution route. metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c132737v0 microsoftId: d6689987c132737v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance; Supply Chain Management entryVerified: false acceptedDescription: 'Customer sets group customers that must follow a common document-class policy in Accounts receivable. A finance or localization administrator maintains a set when transactions for the assigned customers should permit only approved document classes and should default a particular document class for defined transaction types. The setup is reached through Accounts receivable > Setup > LATAM > Customers set, and it should be coordinated with the document classes already used by invoicing and other localized receivables processes.  Create a clear set identity, assign only the authorized document classes, and define defaults where the business requires consistent document handling. Test a representative customer and transaction for each intended rule, including a document class that should be rejected, and review existing assignments before removing or changing a value. Questions to ask include how document eligibility differs among customer populations, which transaction types need a default, and who approves exceptions or policy changes. Listen for indicators such as users selecting document classes inconsistently, rejected localized documents, defaults maintained outside the system, customer groups with different statutory treatment, or frequent manual correction after transaction entry.' configurationKeys: '' countryRegionCodes: '' featureManagementKeys: '' ---  # Accounts receivable > Setup > Customer sets  ## Description  Customer sets group customers that must follow a common document-class policy in Accounts receivable. A finance or localization administrator maintains a set when transactions for the assigned customers should permit only approved document classes and should default a particular document class for defined transaction types. The setup is reached through Accounts receivable > Setup > LATAM > Customers set, and it should be coordinated with the document classes already used by invoicing and other localized receivables processes.  Create a clear set identity, assign only the authorized document classes, and define defaults where the business requires consistent document handling. Test a representative customer and transaction for each intended rule, including a document class that should be rejected, and review existing assignments before removing or changing a value. Questions to ask include how document eligibility differs among customer populations, which transaction types need a default, and who approves exceptions or policy changes. Listen for indicators such as users selecting document classes inconsistently, rejected localized documents, defaults maintained outside the system, customer groups with different statutory treatment, or frequent manual correction after transaction entry.  ## Execution contract  Menu path: `Accounts receivable > Setup > Customer sets` Menu item: `&mi=LTMCustAccountTypeGroup`  ## Typed SOURCE scope  This grounded typed SOURCE draft is nonexecutable, entryVerified=false, not an enabled Create or verified UI/transport route. The verbatim accepted Description above remains business context, not proof of executable operations. Preserve exact accepted untyped menu `&mi=LTMCustAccountTypeGroup` WITHOUT inserting Display or normalizing the token. Configuration ``, country `` and feature `` remain original declarations, not enablement proof. No country/default gate is injected.  Literal Name `LTMAccountTypeGroup`, AOT `LTMAccountTypeGroupEntity`, discovered entity set `LTMAccountTypeGroups`.  Full primary key in declared order: `dataAreaId`, `AccountTypeGroupId`, `CustVendEntity`.  | Exact field | Declared LIVE constraints | |---|---| | `dataAreaId` | {"Type": "String", "Label": "Company", "MaxLength": 4} | | `AccountTypeGroupId` | {"Type": "String", "Label": "Customers/Vendors Set", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 20} | | `CustVendEntity` | {"Type": "Enum", "Label": "Customer/Vendor", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "LTMCustVendEntity", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `AccountTypeGroupDescription` | {"Type": "String", "Label": "Description", "IsRequired": true, "MaxLength": 60} |  Exact returned enum domains:  - `LTMCustVendEntity`: `{"Customer": 1, "Vendor": 2, "None": 0}`  ## Customer-branch typed contract  COMPANY-specific FULL THREE-part key is dataAreaId String4, AccountTypeGroupId REQUIRED String20 and CustVendEntity REQUIRED enum. Both non-company key fields are readonly-existing AND explicitly editable-on-create. REQUIRED AccountTypeGroupDescription String60 is a RECORD definition input, NOT permission to replace or populate the catalog/Skill Description.  LTMCustVendEntity exact domain None0/Customer1/Vendor2 is preserved. The accepted CUSTOMER SET scope is explicitly Customer1 with caller confirmation, not a silent default and not a global ban on valid None0/Vendor2 outside this accepted branch. The Customers/Vendors Set key label and Customer1 corroborate only a typed customer branch, NOT a UI alias or proven document-class/customer membership route.  ### Read the exact typed definition  Operation key: `source:d6689987c132737v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete key and bounded declared projection, or explicitly report missing, ambiguous or denied access. No record query or public read transport was executed or proved by this source authoring.  - 1. Require caller @customerSetIdentity with explicit company dataAreaId max4, AccountTypeGroupId max20 and CustVendEntity. Require explicit caller confirmation that the requested accepted scope is CUSTOMER SET and explicit CustVendEntity=1; do not silently select1. If scope/value is missing or differs, report the accepted-branch mismatch without declaring None0/Vendor2 globally invalid. - 2. Check explicit presence of every key component, not truthiness; omission is not blank, null, default or wildcard. Preserve strings, intentional blanks and zero separately without inventing null/type acceptance or nonblank rules absent from metadata. - 3. Bind ONLY independently supported `LTMAccountTypeGroups` / `LTMAccountTypeGroupEntity` read transport under separate authority. Select ONLY dataAreaId, AccountTypeGroupId, CustVendEntity and AccountTypeGroupDescription max60 using all THREE exact key components. - 4. Match every returned key exactly. Zero matches is missing, more than one ambiguous, denied access explicit; do not select a substitute or claim exhaustive absence from a page. Report literal scalar/DateTime values and explicit expected-value mismatches without inferring unreturned business state. - 5. Empty Relationships are not reference/member/channel resolution proof. No customer/account enumeration, member associations, permitted/default document-class assignments, tax/ledger effects, group creation or modification, country/feature activation, alias/owner resolution or persistence claim.  ### Prepare omission-aware typed header inputs  Operation key: `source:d6689987c132737v0:prepare-typed-inputs`  Expected result: Retain only explicitly supplied scoped typed SOURCE values and report unresolved/out-of-scope requests. Omission remains distinct from blank, null, false and zero. This is not an enabled Create, public transport, UI setter or business operation.  - 1. Require caller @customerSetInputs to explicitly supply AccountTypeGroupId String max20, CustVendEntity and AccountTypeGroupDescription String max60, the three fields marked IsRequired. Require explicit customer-scope confirmation and CustVendEntity=1 for this accepted branch. Keep company explicit for a complete Read identity; never invent a reusable company from the captured sample. Record AccountTypeGroupDescription is distinct from the verbatim accepted catalog Description and must not overwrite it. - 2. Validate supplied string lengths and field-specific exact enum domains above. Keep all omitted values omitted; do not generate IDs, infer defaults or copy captured company/sample values. Reject invalid/unknown inputs explicitly, not by silent removal or coercion. - 3. Preserve returned readonly-existing AND editable-on-create key constraints, without enabling ordinary key Update. Absence of a flag is not a write authorization, requiredness policy or Create ban. - 4. Retain the full candidate plus explicit holds for independent exact route/reference/owner/transport/persistence review. No Save/Create/Update/Delete, action invocation, business-record query or settings change is dispatched. - 5. No customer/account enumeration, member associations, permitted/default document-class assignments, tax/ledger effects, group creation or modification, country/feature activation, alias/owner resolution or persistence claim.  Use the fresh exact identity/key/company/projection contract and field validation in case 60.40.040.020.100.120 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `60.40.040.020.100.120` Prepare: Prepare omission-aware typed header inputs — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-customer-sets version: 2.0-pilot description: Use to inspect the source-only typed definition for LTMAccountTypeGroups; not a verified UI or execution route. metadata: kind: deliverable-skill schemaVersion: 2.0-pilot effectiveId: d6689987c132737v0 microsoftId: d6689987c132737v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance; Supply Chain Management entryVerified: false acceptedDescription: 'Customer sets group customers that must follow a common document-class policy in Accounts receivable. A finance or localization administrator maintains a set when transactions for the assigned customers should permit only approved document classes and should default a particular document class for defined transaction types. The setup is reached through Accounts receivable > Setup > LATAM > Customers set, and it should be coordinated with the document classes already used by invoicing and other localized receivables processes.  Create a clear set identity, assign only the authorized document classes, and define defaults where the business requires consistent document handling. Test a representative customer and transaction for each intended rule, including a document class that should be rejected, and review existing assignments before removing or changing a value. Questions to ask include how document eligibility differs among customer populations, which transaction types need a default, and who approves exceptions or policy changes. Listen for indicators such as users selecting document classes inconsistently, rejected localized documents, defaults maintained outside the system, customer groups with different statutory treatment, or frequent manual correction after transaction entry.' configurationKeys: '' countryRegionCodes: '' featureManagementKeys: '' ---  # Accounts receivable > Setup > Customer sets  ## Description  Customer sets group customers that must follow a common document-class policy in Accounts receivable. A finance or localization administrator maintains a set when transactions for the assigned customers should permit only approved document classes and should default a particular document class for defined transaction types. The setup is reached through Accounts receivable > Setup > LATAM > Customers set, and it should be coordinated with the document classes already used by invoicing and other localized receivables processes.  Create a clear set identity, assign only the authorized document classes, and define defaults where the business requires consistent document handling. Test a representative customer and transaction for each intended rule, including a document class that should be rejected, and review existing assignments before removing or changing a value. Questions to ask include how document eligibility differs among customer populations, which transaction types need a default, and who approves exceptions or policy changes. Listen for indicators such as users selecting document classes inconsistently, rejected localized documents, defaults maintained outside the system, customer groups with different statutory treatment, or frequent manual correction after transaction entry.  ## Execution contract  Menu path: `Accounts receivable > Setup > Customer sets` Menu item: `&mi=LTMCustAccountTypeGroup`  ## Typed SOURCE scope  This grounded typed SOURCE draft is nonexecutable, entryVerified=false, not an enabled Create or verified UI/transport route. The verbatim accepted Description above remains business context, not proof of executable operations. Preserve exact accepted untyped menu `&mi=LTMCustAccountTypeGroup` WITHOUT inserting Display or normalizing the token. Configuration ``, country `` and feature `` remain original declarations, not enablement proof. No country/default gate is injected.  Literal Name `LTMAccountTypeGroup`, AOT `LTMAccountTypeGroupEntity`, discovered entity set `LTMAccountTypeGroups`.  Full primary key in declared order: `dataAreaId`, `AccountTypeGroupId`, `CustVendEntity`.  | Exact field | Declared LIVE constraints | |---|---| | `dataAreaId` | {"Type": "String", "Label": "Company", "MaxLength": 4} | | `AccountTypeGroupId` | {"Type": "String", "Label": "Customers/Vendors Set", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 20} | | `CustVendEntity` | {"Type": "Enum", "Label": "Customer/Vendor", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "LTMCustVendEntity", "EnumNamespace": "Microsoft.Dynamics.DataEntities"} | | `AccountTypeGroupDescription` | {"Type": "String", "Label": "Description", "IsRequired": true, "MaxLength": 60} |  Exact returned enum domains:  - `LTMCustVendEntity`: `{"Customer": 1, "Vendor": 2, "None": 0}`  ## Customer-branch typed contract  COMPANY-specific FULL THREE-part key is dataAreaId String4, AccountTypeGroupId REQUIRED String20 and CustVendEntity REQUIRED enum. Both non-company key fields are readonly-existing AND explicitly editable-on-create. REQUIRED AccountTypeGroupDescription String60 is a RECORD definition input, NOT permission to replace or populate the catalog/Skill Description.  LTMCustVendEntity exact domain None0/Customer1/Vendor2 is preserved. The accepted CUSTOMER SET scope is explicitly Customer1 with caller confirmation, not a silent default and not a global ban on valid None0/Vendor2 outside this accepted branch. The Customers/Vendors Set key label and Customer1 corroborate only a typed customer branch, NOT a UI alias or proven document-class/customer membership route.  ### Read the exact typed definition  Operation key: `source:d6689987c132737v0:read-typed-definition`  Expected result: Under a separately verified authorized read transport, return at most one exact complete key and bounded declared projection, or explicitly report missing, ambiguous or denied access. No record query or public read transport was executed or proved by this source authoring.  - 1. Require caller @customerSetIdentity with explicit company dataAreaId max4, AccountTypeGroupId max20 and CustVendEntity. Require explicit caller confirmation that the requested accepted scope is CUSTOMER SET and explicit CustVendEntity=1; do not silently select1. If scope/value is missing or differs, report the accepted-branch mismatch without declaring None0/Vendor2 globally invalid. - 2. Check explicit presence of every key component, not truthiness; omission is not blank, null, default or wildcard. Preserve strings, intentional blanks and zero separately without inventing null/type acceptance or nonblank rules absent from metadata. - 3. Bind ONLY independently supported `LTMAccountTypeGroups` / `LTMAccountTypeGroupEntity` read transport under separate authority. Select ONLY dataAreaId, AccountTypeGroupId, CustVendEntity and AccountTypeGroupDescription max60 using all THREE exact key components. - 4. Match every returned key exactly. Zero matches is missing, more than one ambiguous, denied access explicit; do not select a substitute or claim exhaustive absence from a page. Report literal scalar/DateTime values and explicit expected-value mismatches without inferring unreturned business state. - 5. Empty Relationships are not reference/member/channel resolution proof. No customer/account enumeration, member associations, permitted/default document-class assignments, tax/ledger effects, group creation or modification, country/feature activation, alias/owner resolution or persistence claim.  ### Prepare omission-aware typed header inputs  Operation key: `source:d6689987c132737v0:prepare-typed-inputs`  Expected result: Retain only explicitly supplied scoped typed SOURCE values and report unresolved/out-of-scope requests. Omission remains distinct from blank, null, false and zero. This is not an enabled Create, public transport, UI setter or business operation.  - 1. Require caller @customerSetInputs to explicitly supply AccountTypeGroupId String max20, CustVendEntity and AccountTypeGroupDescription String max60, the three fields marked IsRequired. Require explicit customer-scope confirmation and CustVendEntity=1 for this accepted branch. Keep company explicit for a complete Read identity; never invent a reusable company from the captured sample. Record AccountTypeGroupDescription is distinct from the verbatim accepted catalog Description and must not overwrite it. - 2. Validate supplied string lengths and field-specific exact enum domains above. Keep all omitted values omitted; do not generate IDs, infer defaults or copy captured company/sample values. Reject invalid/unknown inputs explicitly, not by silent removal or coercion. - 3. Preserve returned readonly-existing AND editable-on-create key constraints, without enabling ordinary key Update. Absence of a flag is not a write authorization, requiredness policy or Create ban. - 4. Retain the full candidate plus explicit holds for independent exact route/reference/owner/transport/persistence review. No Save/Create/Update/Delete, action invocation, business-record query or settings change is dispatched. - 5. No customer/account enumeration, member associations, permitted/default document-class assignments, tax/ledger effects, group creation or modification, country/feature activation, alias/owner resolution or persistence claim.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "LTMAccountTypeGroups", "entityName": "LTMAccountTypeGroup", "aotName": "LTMAccountTypeGroupEntity", "rootTableIsGlobal": false, "rootTableIdIsNotBusinessIdentity": 26502, "observedCompany": "CCUS", "requiredFields": [ "AccountTypeGroupId", "CustVendEntity", "AccountTypeGroupDescription" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "dataAreaId", "AccountTypeGroupId", "CustVendEntity" ], "keyTypes": { "dataAreaId": { "Type": "String", "Label": "Company", "MaxLength": 4 }, "AccountTypeGroupId": { "Type": "String", "Label": "Customers/Vendors Set", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 20 }, "CustVendEntity": { "Type": "Enum", "Label": "Customer/Vendor", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "EnumType": "LTMCustVendEntity", "EnumNamespace": "Microsoft.Dynamics.DataEntities" } }, "exactIdentityBindings": { "companyIdParameterFromInput": "dataAreaId", "nonCompanyPredicates": [ { "field": "AccountTypeGroupId", "input": "@AccountTypeGroupId", "constraintSource": "fieldContract.fields.AccountTypeGroupId.observed" }, { "field": "CustVendEntity", "input": "@CustVendEntity", "constraintSource": "fieldContract.fields.CustVendEntity.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "dataAreaId", "AccountTypeGroupId", "CustVendEntity", "AccountTypeGroupDescription" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.AccountTypeGroupId AS [AccountTypeGroupId], e.CustVendEntity AS [CustVendEntity], e.AccountTypeGroupDescription AS [AccountTypeGroupDescription] FROM LTMAccountTypeGroups e WHERE e.AccountTypeGroupId = @AccountTypeGroupId AND e.CustVendEntity = @CustVendEntity", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Explicit approved companyId must match dataAreaId key; CCUS is observed, never a default.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit dataAreaId and AccountTypeGroupId; exact customer branch CustVendEntity=Customer (observed numeric 1), not Vendor/None.", "Required AccountTypeGroupDescription; approved customer header intent.", "Reviewed header binding/current public-write transport and customer-owner authority; member/range details remain separate." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "AccountTypeGroupId", "CustVendEntity", "AccountTypeGroupDescription" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "dataAreaId", "AccountTypeGroupId", "CustVendEntity" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }
- `60.40.040.020.100.200` Edit a customer set — You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.
- `60.40.040.020.100.300` Delete a customer set — You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.

#### Configure customer sets authorized document classes (60.40.040.020.200)

- Work item type: System process
- Status: 30 - Updated
- Module: Accounts receivable
- Products: Supply Chain Management
- Menu path: Accounts receivable > Setup > LATAM >  Customers set
- Menu item: &mi=LTMCustAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set</a> </div>

Test cases:

- `60.40.040.020.200.100` Add an authorized document class in a customer set — You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.
- `60.40.040.020.200.200` Remove an authorized document class in a customer set — You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.

#### Configure customer sets default document classes (60.40.040.020.300)

- Work item type: System process
- Status: 30 - Updated
- Module: Accounts receivable
- Products: Supply Chain Management
- Menu path: Accounts receivable > Setup > LATAM >  Customers set
- Menu item: &mi=LTMCustAccountTypeGroup
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-customers-set</a> </div>

Test cases:

- `60.40.040.020.300.100` Add a document class as default for specific transactions — You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.
- `60.40.040.020.300.200` Edit a document class as default for specific transactions — You can define which document classes are allowed in transactions for customers assigned to this customer set. Additionally, you can predefine default document classes for each transaction type.

### Use containerization to process packing in Dynamics 365 Supply Chain Management (60.40.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Packing > Pack
- Menu item: WHSContainerPack
- Functional area: Functional areas > Operations > Item management

Containerization for packing processes in Dynamics is used when items for specific orders have already been picked, and end users will place them into containers such as totes or boxes (parcel shipments), and have system guide on volume and weight requirements.

#### Use containerization to process packing in Dynamics 365 Supply Chain Management (60.40.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Packing > Pack
- Menu item: WHSContainerPack
- Functional area: Functional areas > Operations > Item management

Use containerization to process packing in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.040.100.100.100` Perform use containerization to process packing — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.100.200` Review use containerization to process packing results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure allowed container type groups in Dynamics 365 Supply Chain Management (60.40.040.100.140)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Allowed container type groups
- Menu item: &mi=Display:WHSAllowedContainerTypeGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-containerization

Configure and maintain Warehouse management > Setup > Containers > Allowed container type groups for the parent scenario.

Test cases:

- `60.40.040.100.140.100` Create allowed container type group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.140.200` View allowed container type group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.140.300` Update allowed container type group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.140.400` Delete allowed container type group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure container attributes in Dynamics 365 Supply Chain Management (60.40.040.100.150)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Container attributes
- Menu item: &mi=Display:WHSContainerAttributes
- Functional area: Functional areas > Operations > Item management

A warehouse configuration specialist maintains container attributes when a packaging decision needs a custom value that is not already represented by the standard container information. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Containers > Container attributes to maintain the attribute value, its explicit predefined Attribute name slot, and a description that explains the intended distinction. Container types can reference these custom attribute values in their Attributes section. The values support filtering or sorting for the agreed containerization design; creating an attribute by itself does not establish a packing restriction. For example, an organization can define a customer-related attribute where its approved setup needs to distinguish packaging for that customer. Agree the meaning and naming convention with the team that owns the consuming container types and query rules, rather than creating duplicate values for the same business concept. Coordinate changes to existing values with those consumers before they are used in a warehouse test. Maintaining this reference data is separate from changing a shipment, selecting a container for an order, or running a wave. Questions to ask include which packaging distinction standard fields cannot express, where the value will actually be consumed, and who keeps the values consistent as packaging requirements change. Listen for indicators such as duplicate attribute names, unexplained customer-specific codes, or expected restrictions that have no corresponding filter or packing rule.

On this surface, Attribute value (AttributeNum) is a string value within a predefined Attribute name slot (AttributeTitle: Attribute1=0, Attribute2=1, Attribute3=2, Attribute4=3). Select the caller's slot explicitly for safe identity even though the captured combobox is optional. This procedure maintains values; it does not define or rename the four slots, claim an API key, or assign a value to a container type.

Test cases:

- `60.40.040.100.150.100` Create container attribute — Test type: Create. Starts from the Dynamics 365 home page. Create one approved string attribute value in an explicitly selected existing Attribute name slot. Before New require explicit company, slot, string value and scoped collision evidence; optional Description is assigned/read back only when supplied. UI optional slot requiredness is not changed by this caller identity rule. One Save; exact same tuple readback, not dynamic slot definition.
- `60.40.040.100.150.200` View container attribute — Test type: Read. Starts from the Dynamics 365 home page. Read only the exact caller company, captured Attribute name slot and string Attribute value. Zero/multiple tuple matches are discrepancies; no first-row choice or broadening. Compare Description only when requested. A nullable/optional slot is not a caller default.
- `60.40.040.100.150.300` Update container attribute — Test type: Update. Starts from the Dynamics 365 home page. Maintain Description only for the exact existing company+Attribute name slot+string Attribute value tuple. Preserve both slot and value identity, retain before-images and update only explicit approved Description; no slot-definition or identity editing. One Save and same-tuple readback.
- `60.40.040.100.150.400` Delete container attribute — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.150.500` Attempt to create a container attribute without an attribute value — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure container build templates in Dynamics 365 Supply Chain Management (60.40.040.100.160)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Container build templates
- Menu item: &mi=Display:WHSContainerizationTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/container-packing-strategy-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-containerization

A warehouse configuration specialist maintains container build templates when outbound wave processing should plan how allocated inventory is divided into containers. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Containers > Container build templates to identify the template, order it in the processing sequence, and define its base query type, container group, wave step code, and applicable packing strategy. The system uses the first template whose query matches an allocation line, so review specific criteria before broader criteria. The container group supplies the container types available for the design, and the required wave step code connects the template to the containerization method in the wave setup. Use Edit query to refine selection and sorting; changing Base query types resets the query and removes its previous ranges and sorting. Container mixing constraints can separate lines when an agreed criterion changes, such as a customer account, and the query sort should be aligned with those criteria. Coordinate the choice to pack by directive unit with the rest of the design, because it cannot be combined with a container group or packing strategy. Maintaining this setup does not process a wave or prove that particular inventory will fit. Questions to ask include which allocation lines need different packaging, how competing templates are ordered, and which business distinctions must prevent mixing. Listen for indicators such as a broad template capturing the wrong orders, lost query filters after a type change, or containers split unexpectedly because grouping and sorting disagree.

Test cases:

- `60.40.040.100.160.100` Create container build template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.160.200` View container build template — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.160.300` Update container build template — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.160.400` Delete container build template — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.160.500` Edit container build template query — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.160.600` Configure container mixing constraints — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.160.700` Reset container build template sequence — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.160.800` Attempt to create a container build template without a wave step code — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Configure container groups in Dynamics 365 Supply Chain Management (60.40.040.100.170)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Container groups
- Menu item: &mi=Display:WHSContainerGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/container-packing-strategy-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-containerization

A warehouse configuration specialist maintains container groups when an automated containerization design must choose among an approved set of package sizes. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Containers > Container groups to maintain the group ID and description, then add its container types, sequence numbers, and container utilization percentages on the Details tab. A container build template can create containers only from the types in the group that it references. Review the sequence and permitted utilization with the packaging team so that the design reflects the actual boxes, totes, or pallets available to the operation. For the standard open-container packing strategies, Microsoft recommends ordering multiple container types from largest to smallest. A utilization percentage limits how much of a container the system is allowed to use; it does not replace accurate type dimensions or maximum net weight. For example, a group can offer a controlled range of carton sizes instead of allowing every package type defined in the company. Keep these containerization groups distinct from allowed container type groups used by location profiles for putaway. Questions to ask include which package sizes belong in the same selection set, why a particular sequence or utilization allowance is needed, and which build templates depend on the group. Listen for indicators such as unavailable carton sizes being selected, avoidable empty space, or confusion between packaging selection and location restrictions.

Test cases:

- `60.40.040.100.170.100` Create container group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.170.200` View container group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.170.300` Update container group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.170.400` Delete container group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure container packing policies in Dynamics 365 Supply Chain Management (60.40.040.100.180)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Container packing policies
- Menu item: &mi=Display:WHSCloseContainerProfile
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers

A warehouse configuration specialist maintains container packing policies when deciding what should happen as workers close and release packed containers. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Containers > Container packing policies to identify the policy and agree its weight unit, closing policy, release policy, and warehouse applicability. The closing policy distinguishes automatic release, delayed release, and a worker's optional release decision. The release policy then determines whether the container is made available at a final shipping location, work is created to move it from the packing station, or it is assigned to outbound sorting. When movement work is required, coordinate the related Packed container picking work template and destination rules. Review container, container-group, and shipment manifest requirements with the shipping team rather than assuming that a visible manifest or label option provides a working carrier integration. For example, a multi-container shipment can need a deliberate release handoff after all its containers are ready, unlike a single parcel that can leave the station immediately. Packing profiles reference the policy, so assess dependent profiles and warehouse scope before changing existing behavior. Questions to ask include who releases containers, what evidence is required before release, and how the warehouse records the physical move away from packing. Listen for indicators such as containers released too early, missing movement work, repeated manual manifest entry, or packing stations waiting for an unclear shipping decision.

Test cases:

- `60.40.040.100.180.100` Create container packing policy — From the Dynamics 365 home page, create the approved unused container packing policy using the actual new-row key and Description Inputs, not the list Filter columns. Select approved closing/release options. If release option Create work to move container from packing station is chosen, select the approved existing work template through its actual lookup. Select approved Weight unit through UnitOfMeasureLookup, using the symbol rather than an assumed description or kg default. Save, Refresh and select the exact policy before individual comparisons. This operation creates no units, work templates, work, manifests, labels or warehouse assignments.
- `60.40.040.100.180.200` View container packing policy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.180.300` Update container packing policy — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.180.400` Delete container packing policy — Delete only the caller-authorized existing container packing policy in the explicit legal entity. Start from the Dynamics 365 home page and use Container packing policies. Resolve the exact key, reconcile the complete marked-record set, and select only the authorized runtime row. The observed confirmation applies to all marked records and does not echo the key or company. Confirm Yes only after the target set and actual dialog agree; stop and retain an unknown dialog, ambiguity, scope mismatch or dependency refusal without clearing dependencies or retrying Delete. After Yes, refresh and reapply the same exact key filter to verify absence, then close the form.

#### Configure container types in Dynamics 365 Supply Chain Management (60.40.040.100.190)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Containers > Container types
- Menu item: &mi=Display:WHSContainerType
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/container-packing-strategy-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-putaway-by-container-type; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/wave-containerization

A warehouse configuration specialist maintains container types when the business needs a reusable definition of the cartons, totes, bins, or pallets used by warehouse processes. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Containers > Container types to maintain the type code and description together with the agreed physical and capacity information. Distinguish the outside container dimensions from the maximum dimensions and volume available for contents, and distinguish the empty container's tare weight from the maximum net weight of its contents. Automated containerization uses the capacity information when deciding whether allocated inventory fits; manual packing uses the maximum net weight and the volume in the Maximums section, rather than every dimensional field as a universal packing check. Container types can also support inbound license-plate and location controls, so coordinate shared definitions with both receiving and outbound packaging owners. Review the container groups, packing profiles, and other consumers that reference a type before changing its measurements. For example, two cartons with similar outside dimensions can offer different usable capacity because of protective packaging. Maintaining a type does not itself assign it to a shipment or authorize a handling method. Questions to ask include who verifies measurements, which process consumes each value, and how package changes are communicated. Listen for indicators such as packing failures despite available space, inconsistent weight assumptions, or a shared type changed for one team without reviewing the others.

Test cases:

- `60.40.040.100.190.100` Create container type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.190.200` View container type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.190.300` Update container type — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.190.400` Delete container type — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure mobile device container packing policies in Dynamics 365 Supply Chain Management (60.40.040.100.200)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Packing > Mobile device container packing policies
- Menu item: &mi=Display:WHSMobileDeviceContainerPackingPolicy
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-pack-containers-scenario; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/warehouse-app-packing-containers

A warehouse configuration specialist maintains mobile device container packing policies when workers will pack inventory through the Warehouse Management mobile app. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Packing > Mobile device container packing policies to identify the policy and define how the Pack inventory into containers flow starts, captures tracking dimensions, and selects items. Starting with a shipment ID lets workers pack from multiple license plates; starting with a license plate limits the items to that plate and can require a shipment choice when it holds multiple shipments. Decide whether workers scan each item or pack all remaining items, and coordinate that decision with tracking requirements. Pack all remaining cannot be combined with captured tracking dimensions. Skipping normal tracking capture does not remove a serial-number prompt when the tracking dimension group requires capture at packing. Assign the policy to the appropriate Indirect mobile device menu item with the Pack inventory into containers activity code; maintaining the policy alone does not activate the flow for workers. For example, a controlled single-license-plate process can need different prompts from a packing station combining a shipment across plates. Questions to ask include which identifier workers have first, when batch or serial information must be confirmed, and how item selection prevents packing the wrong stock. Listen for indicators such as repeated shipment prompts, unworkable scanning sequences, or a bulk-packing choice that conflicts with traceability.

Test cases:

- `60.40.040.100.200.100` Create mobile device container packing policy — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.200.200` View mobile device container packing policy — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.200.300` Update mobile device container packing policy — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.200.400` Delete mobile device container packing policy — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure pack size categories in Dynamics 365 Supply Chain Management (60.40.040.100.210)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse > Pack size categories
- Menu item: &mi=Display:WHSPackSizeCategory
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/configure-locations-wms-enabled-warehouse

Configure and maintain Warehouse management > Setup > Warehouse > Pack size categories for the parent scenario.

Test cases:

- `60.40.040.100.210.100` Create pack size category — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.210.200` View pack size category — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.210.300` Update pack size category — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.100.210.400` Delete pack size category — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use containerization to process packing in Dynamics 365 Business Central (60.40.040.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Allows users to group inventory items together for shipment, to streamline shipping process.

### Manually generate packing slips in Dynamics 365 Supply Chain Management (60.40.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Packing > Pack
- Menu item: WHSContainerPack
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Manually generated packing slips are possible in Dynamics, where end users are required to print packing slips to a network printer for processing paperwork for the order.  They can navigate to the order in question, or through a navigation to print the packing slip report forms.

#### Manually generate packing slips in Dynamics 365 Supply Chain Management (60.40.040.200.010)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Packing > Pack
- Menu item: WHSContainerPack
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-packing-slip-posting

Manually generate packing slips in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.040.200.010.100` Perform manually generate packing slips — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.200.010.200` Review manually generate packing slips results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure packing slip posting parameters in Dynamics 365 Supply Chain Management (60.40.040.200.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Packing slip posting parameters
- Menu item: &mi=Display:WHSPackingSlipPostingParameters
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/packing-containers

Configure and maintain Warehouse management > Setup > Inventory > Packing slip posting parameters for the parent scenario.

Test cases:

- `60.40.040.200.020.100` Create packing slip posting parameter — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.200.020.200` View packing slip posting parameter — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@packingSlipPostingParametersId` | `Packing slip posting parameters Id` | Packing slip posting parameters Id |  `@packingSlipPostingParametersId` is an explicit nonempty string for the displayed Packing slip posting parameters Id. The Create operation below covers this identifier only and makes no implicit parameter, printer or posting assignments.  ### View Packing slip posting parameters  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WHSPackingSlipPostingParameters` from `Warehouse management > Setup > Inventory > Packing slip posting parameters`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `Packing slip posting parameters Id` (Packing slip posting parameters Id) equal to `@packingSlipPostingParametersId`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Expand Parameters for this exact selected row; this review reads only the captured identifier and makes no assignment to unbound parameter fields. - 4. Read `Packing slip posting parameters Id` (Packing slip posting parameters Id) against `@packingSlipPostingParametersId` without editing the selected record. - 5. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `60.40.040.200.020.300` Update packing slip posting parameter — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.200.020.400` Delete packing slip posting parameter — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.200.020.500` Open printer setup for packing slip posting parameters — Test type: Setup action. Starts from the Dynamics 365 home page; each step is one click.

#### Manage LATAM information for packing slips (60.40.040.200.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts receivable
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Inventory valuation
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-packing-slip-posting">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-core-packing-slip-posting</a> </div>

You can add the information that's required for Latin American countries/regions when you post a packing slip in an extended LATAM section.

Test cases:

- `60.40.040.200.100.100` Add LATAM-specific information to a packing slip before posting — You can add the information that's required for Latin American countries/regions when you post a packing slip in an extended LATAM section.

### Manually generate packing slips in Dynamics 365 Business Central (60.40.040.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Set inventory and item options to allow for lot/license plate breaking and selection

### Generate customer-specific Certificate of Analysis (COA) in Dynamics 365 Supply Chain Management (60.40.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Packing > Pack
- Menu item: WHSContainerPack
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Can be configured to print this report from the sales order packing slip posting process.

#### Generate customer-specific Certificate of Analysis (COA) in Dynamics 365 Supply Chain Management (60.40.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Packing > Pack
- Menu item: WHSContainerPack
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Generate customer-specific Certificate of Analysis (COA) in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.040.300.100.100` Perform generate customer-specific certificate of analysis (coa) — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.040.300.100.200` Review generate customer-specific certificate of analysis (coa) results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Produce outbound shipping documents (60.40.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Inventory to deliver

Produce outbound shipping documents is part of the Inventory to deliver business process (added per the 2026-07-10 L1-L3 structure review, V6).

### Print a packing slip in Dynamics 365 Supply Chain Management (60.40.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > All shipments
- Menu item: WHSShipPlanningListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/commercial-invoice; https://learn.microsoft.com/dynamics365/supply-chain/transportation/usmca-certification-of-origin; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling

Print a packing slip.

#### Print a packing slip in Dynamics 365 Supply Chain Management (60.40.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > All shipments
- Menu item: WHSShipPlanningListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/commercial-invoice; https://learn.microsoft.com/dynamics365/supply-chain/transportation/usmca-certification-of-origin; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling

On the All shipments page, generate and print the packing list/packing slip for a shipment as part of basic outbound fulfillment. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.40.050.100.100.100` Print the packing list for a shipment — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.050.100.100.200` Print the pick list for a shipment — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Print a shipping label in Dynamics 365 Supply Chain Management (60.40.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > All shipments
- Menu item: WHSShipPlanningListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/commercial-invoice; https://learn.microsoft.com/dynamics365/supply-chain/transportation/usmca-certification-of-origin; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling

Print a shipping label.

#### Print a shipping label in Dynamics 365 Supply Chain Management (60.40.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > All shipments
- Menu item: WHSShipPlanningListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/commercial-invoice; https://learn.microsoft.com/dynamics365/supply-chain/transportation/usmca-certification-of-origin; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling

On the All shipments page, generate and print the shipping label for a shipment or container during outbound fulfillment. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.40.050.200.100.100` Print a shipping label — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

## Load goods for shipping (60.40.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Loading in Dynamics 365 finance and operations apps involves moving packed goods to the dock, assigning them to shipments, and updating shipment status.

### Load goods for shipping in a warehouse in Dynamics 365 Supply Chain Management (60.40.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Loads > All loads
- Menu item: WHSLoadTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Dynamics loads are representative of a vessel, such as a truck, where once goods are moved from the staging area from picking, are then placed into the truck. Once complete with the process (loading work), the load is considered "Loaded" and ready for the next step which includes completing truck paperwork such as BOL's and manifests, the confirming the truck and it's shipment(s) are outbound and dispatched.

#### Configure item load mapping in Dynamics 365 Supply Chain Management (60.40.060.100.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Load > Item load mapping
- Menu item: &mi=Display:WHSItemGroupLoadTemplate
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/production-control/cross-docking-opportunities

Configure and maintain Warehouse management > Setup > Load > Item load mapping for the parent scenario.

Test cases:

- `60.40.060.100.060.100` Create item load mapping — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.060.200` View item load mapping — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.060.300` Update item load mapping — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.060.400` Delete item load mapping — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure load mix groups in Dynamics 365 Supply Chain Management (60.40.060.100.070)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Load > Load mix groups
- Menu item: &mi=Display:WHSLoadMixGroup
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/advanced-load-building-during-wave

A warehouse or transport configuration owner maintains load mix groups before introducing or changing advanced load building during wave processing. In Dynamics 365 Supply Chain Management, use Warehouse management > Setup > Load > Load mix groups to describe which types of items may be combined on a single load. Review Load mix group ID and Description so that planners can identify the intended combination rule. The criteria identify the item groups considered for the mix, while the related constraints define combinations that should not travel together on that load. For example, two item groups can require separate loads even when capacity would otherwise allow their shipments to share one. Agree those business restrictions with the people responsible for loading and transport rather than assuming that any available capacity permits a combination. At least one load mix group is a prerequisite for advanced wave load building, and the relevant Wave load building template selects the Load mix group ID that its load assignment will use. Coordinate the mix group with that template's equipment, load-capacity reference and volumetric choices before handing the design to operational validation. A mix rule and a capacity limit address different decisions, so neither should be treated as a general guarantee of safe or compliant loading. Questions to ask include which item combinations need separation, how exceptions are reviewed, and who owns shared restrictions across transport equipment. Listen for indicators such as unexplained extra loads, conflicting combination rules, or capacity-based consolidation that ignores an agreed item-group restriction.

Test cases:

- `60.40.060.100.070.100` Create load mix group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.070.200` View load mix group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.070.300` Update load mix group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.070.400` Delete load mix group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure load templates in Dynamics 365 Supply Chain Management (60.40.060.100.080)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Load > Load templates
- Menu item: &mi=Display:WHSLoadTemplate
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-freight-transportation-routes-multiple-stops; https://learn.microsoft.com/dynamics365/supply-chain/transportation/tasks/load-template; https://learn.microsoft.com/dynamics365/supply-chain/transportation/transportation-management-overview; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/confirm-and-transfer

A warehouse or transport configuration owner maintains load templates when agreeing the equipment and capacity reference to use for shipping loads. In Dynamics 365 Supply Chain Management, the Load templates page is available at Warehouse management > Setup > Load > Load templates; the Transportation management load-template setup refers to the same equipment and capacity reference. Review Load template ID, Equipment, Load height, Load width and Load depth against the transport equipment the business plans to use. The template also records maximum load volume, load weight, gross weight and freight-piece limits; gross weight includes tare weight as well as loading weight. Stack load on floor represents a floor-loading arrangement in which boxes are stacked within the container rather than a general instruction that every product can be stacked. For example, loads planned for different equipment can use different dimensions and capacity references instead of re-entering the same measures for every new load. Planning teams can select the appropriate Load template ID when creating a load, and advanced wave load building can refer to a load template when matching or creating loads. Allow load split during ship confirm and the associated shipment confirmation policy address separate shipment-confirmation behavior, not quantity-based line splitting during wave load building; their use depends on the applicable version, setup and load conditions. Review those exception policies with the shipping owner without assuming that a template alone permits every partial-load confirmation. Questions to ask include how equipment capacities are maintained, which measures constrain planning, and who reviews departures from the planned loading arrangement. Listen for indicators such as stale dimensions, confusion between gross and loading weight, or an expectation that ship-confirm splitting and wave line splitting are the same control.

Test cases:

- `60.40.060.100.080.100` View load template — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure reasons for late shipping in Dynamics 365 Supply Chain Management (60.40.060.100.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup >  Load > Reasons for late shipping
- Menu item: &mi=Display:TMSLateShipReason
- Functional area: Functional areas > Operations > Item management

Configure and maintain Warehouse management > Setup > Load > Reasons for late shipping for the parent scenario.

Test cases:

- `60.40.060.100.090.100` Create reason for late shipping — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.090.200` View reason for late shipping — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.090.300` Update reason for late shipping — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.090.400` Delete reason for late shipping — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Load goods for shipping in a warehouse in Dynamics 365 Supply Chain Management (60.40.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Loads > All loads
- Menu item: WHSLoadTable
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Load goods for shipping in a warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.060.100.100.100` Perform load goods for shipping in a warehouse — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.100.100.200` Review load goods for shipping in a warehouse results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Configure load posting methods in Dynamics 365 Supply Chain Management (60.40.060.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Load posting methods
- Menu item: &mi=Display:WHSLoadPostMethod
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking

Configure and maintain Warehouse management > Setup > Load posting methods for the parent scenario.

Test cases:

- `60.40.060.100.110.100` View load posting method — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@methodPosition` is a required integer expected position and `@methodName` a required string expected method; neither is an editable value in this review procedure.  Each named action requires `@expectedMethods` as a nonempty array of objects `{methodName: nonempty string, methodPosition: integer}` with unique names/positions validated against the owner's approved complete post-action inventory. This required customer/code-release inventory is an input, not a missing operation contract. Do not invent method names, positions or a default inventory.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@methodName` | `WHSPostMethod_PostMethodName` | Method name | | `@methodPosition` | `WHSPostMethod_PostMethodPos` | Method position |  `@methodName` is the nonempty string record selector; `@methodPosition` is an integer expected value, not a second filter. `@expectedMethods` is the complete reviewed array of explicit method-name/string and method-position/integer pairs, not a list inferred from the current application display.  ### View Load posting methods  Expected result: The exact requested record and displayed values are returned for explicit comparison, or a missing/ambiguous/mismatching result is reported without mutation.  - 1. Open Display menu item `WHSLoadPostMethod` from `Warehouse management > Setup > Load posting methods`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Locate exactly `WHSPostMethod_PostMethodName` (Method name) equal to `@methodName`. Stop on no match, duplicate match or unauthorized access; never choose a nearby row. - 3. Read `WHSPostMethod_PostMethodName` (Method name) against `@methodName`, `WHSPostMethod_PostMethodPos` (Method position) against `@methodPosition` without editing the selected record. - 4. Return the exact record scope, displayed values and comparison with every explicitly supplied expected value. A visible column or an empty list is not proof of the requested record.
- `60.40.060.100.110.200` Regenerate load posting methods — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@methodPosition` is a required integer expected position and `@methodName` a required string expected method; neither is an editable value in this review procedure.  Each named action requires `@expectedMethods` as a nonempty array of objects `{methodName: nonempty string, methodPosition: integer}` with unique names/positions validated against the owner's approved complete post-action inventory. This required customer/code-release inventory is an input, not a missing operation contract. Do not invent method names, positions or a default inventory.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@methodName` | `WHSPostMethod_PostMethodName` | Method name | | `@methodPosition` | `WHSPostMethod_PostMethodPos` | Method position |  `@methodName` is the nonempty string record selector; `@methodPosition` is an integer expected value, not a second filter. `@expectedMethods` is the complete reviewed array of explicit method-name/string and method-position/integer pairs, not a list inferred from the current application display.  ### Regenerate load posting methods  Expected result: The named action's source-described method list is returned and matches the explicit reviewed expected inventory after reopening, or the exact mismatch/error is reported without replay.  - 1. Open Display menu item `WHSLoadPostMethod` from `Warehouse management > Setup > Load posting methods`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Capture the complete existing Method name/Method position list as a before-image. Review the exact shared-setting scope and the owner-supplied `@expectedMethods` inventory for this named action before proceeding; code deployment or custom method registration is outside this setup. - 3. Select the observed `Regenerate` command once. Do not select an unreviewed confirmation or supply an invented dialog value; any unexpected prompt or validation error is a failure, not permission to improvise or replay. - 4. Leave and reopen Load posting methods. Read every `WHSPostMethod_PostMethodName` and `WHSPostMethod_PostMethodPos` pair. Compare the complete inventory with `@expectedMethods`, including preserved pre-existing methods where required by the reviewed action plan. Report exact missing, extra or incorrectly positioned entries.
- `60.40.060.100.110.300` Add new load posting methods — ## Scoped inputs  Business identity strings are required and nonempty. Every other value assigned by an operation must be explicitly supplied in that operation's reviewed payload; descriptions are explicit strings (including an explicitly permitted empty value), references must already exist, and enum choices must be accepted by the exact target control. Read-only expected values are optional comparisons except the required record-selection key.  `@methodPosition` is a required integer expected position and `@methodName` a required string expected method; neither is an editable value in this review procedure.  Each named action requires `@expectedMethods` as a nonempty array of objects `{methodName: nonempty string, methodPosition: integer}` with unique names/positions validated against the owner's approved complete post-action inventory. This required customer/code-release inventory is an input, not a missing operation contract. Do not invent method names, positions or a default inventory.  Exact field bindings for the operations above:  | Variable | Observed control or scoped visible label | Field | |---|---|---| | `@methodName` | `WHSPostMethod_PostMethodName` | Method name | | `@methodPosition` | `WHSPostMethod_PostMethodPos` | Method position |  `@methodName` is the nonempty string record selector; `@methodPosition` is an integer expected value, not a second filter. `@expectedMethods` is the complete reviewed array of explicit method-name/string and method-position/integer pairs, not a list inferred from the current application display.  ### Add new load posting methods  Expected result: The named action's source-described method list is returned and matches the explicit reviewed expected inventory after reopening, or the exact mismatch/error is reported without replay.  - 1. Open Display menu item `WHSLoadPostMethod` from `Warehouse management > Setup > Load posting methods`. Confirm the explicitly supplied legal entity `@dataAreaId`; the capture company is not a default. - 2. Capture the complete existing Method name/Method position list as a before-image. Review the exact shared-setting scope and the owner-supplied `@expectedMethods` inventory for this named action before proceeding; code deployment or custom method registration is outside this setup. - 3. Select the observed `Add_New` command once. Do not select an unreviewed confirmation or supply an invented dialog value; any unexpected prompt or validation error is a failure, not permission to improvise or replay. - 4. Compare the complete name/position pair inventory as a set, reporting duplicate names or duplicate pairs separately. For Add new methods, retain every pre-existing pair from the before-image and report any removal or changed position; do not treat an unchanged count as success. - 5. Leave and reopen Load posting methods. Read every `WHSPostMethod_PostMethodName` and `WHSPostMethod_PostMethodPos` pair. Compare the complete inventory with `@expectedMethods`, including preserved pre-existing methods where required by the reviewed action plan. Report exact missing, extra or incorrectly positioned entries.

### Load goods for shipping in a warehouse in Dynamics 365 Business Central (60.40.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Choosing complete/post picking will confirm loading of items for shipping.

### Generate bill of ladings for loaded goods in Dynamics 365 Supply Chain Management (60.40.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Loads > All loads
- Menu item: WHSLoadTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

In Dynamics 365, a bill of lading (BOL) is primarily used to document and manage the shipment of goods, serving as a contract between the shipper and carrier, a receipt for the goods, and a document of title. It provides a record of the shipment details, including the shipper, consignee, and a description of the goods, and is used for both inbound and outbound shipments. Bill of lading does not include a list of the item numbers, and exact quantity of each item.  It only contains the NMFC or National motor freight codes that are nationally accepted to describe the contents of the container or truck.  For further details of each item, dimensions, batch lot numbers, other forms are available to print alongside the BOL.

#### Generate bill of ladings for loaded goods in Dynamics 365 Supply Chain Management (60.40.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound > Loads > All loads
- Menu item: WHSLoadTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Generate bill of ladings for loaded goods in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.060.200.100.100` Perform generate bill of ladings for loaded goods — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.060.200.100.200` Review generate bill of ladings for loaded goods results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Generate bill of ladings for loaded goods in Dynamics 365 Business Central (60.40.060.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

On Location Card, select options that allow items to be picked for shipping to control picking process

## Cross-dock produced goods to outbound orders (60.40.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Cross-docking in Dynamics 365 finance and operations apps allows produced goods to be directly allocated to outbound orders, bypassing storage.

### Use cross docking to fulfill outbound orders without putting inbound inventory away in Dynamics 365 Supply Chain Management (60.40.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Cross-docking is a logistics strategy used to streamline warehouse operations by minimizing storage time and expediting product movement. It involves directly transferring incoming goods from receiving docks to outbound shipping docks, ideally for items with high turnover or short shelf lives. This process helps reduce inventory holding costs, improve efficiency, and enhance customer satisfaction through faster order fulfillment.

#### Use cross docking to fulfill outbound orders without putting inbound inventory away in Dynamics 365 Supply Chain Management (60.40.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Use cross docking to fulfill outbound orders without putting inbound inventory away in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.070.100.100.100` Perform use cross docking to fulfill outbound orders without putting inbound inventory away — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.070.100.100.200` Review use cross docking to fulfill outbound orders without putting inbound inventory away results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use cross docking to fulfill outbound orders without putting inbound inventory away in Dynamics 365 Business Central (60.40.070.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Cross docking allows for shipping without requiring pick or put away process, while still accounting for inventory in/out.

### Use cross docking to move inbound inventory to a storage facility in Dynamics 365 Supply Chain Management (60.40.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

In Dynamics 365, cross-docking is a logistics strategy used to streamline warehouse operations by minimizing storage time and expediting product movement. It involves directly transferring incoming goods from receiving docks to outbound shipping docks, ideally for items with high turnover or short shelf lives. This process helps reduce inventory holding costs, improve efficiency, and enhance customer satisfaction through faster order fulfillment. In this scenario, the storage facility may be off-site and would require a Transfer Order for the items to be shipped to this off-site warehouse.  Cross-Docking can be setup to allow this crossing process scenario.

#### Use cross docking to move inbound inventory to a storage facility in Dynamics 365 Supply Chain Management (60.40.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Cross docking > Cross-docking templates
- Menu item: WHSCrossDockingTemplate
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/warehousing/auto-release-shipment-for-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/planned-cross-docking; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/user-configurable-queries-in-warehouse-management

Use cross docking to move inbound inventory to a storage facility in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.070.200.100.100` Perform use cross docking to move inbound inventory to a storage facility — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.070.200.100.200` Review use cross docking to move inbound inventory to a storage facility results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use cross docking to move inbound inventory to a storage facility in Dynamics 365 Business Central (60.40.070.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Cross docking allows for receiving without requiring movement or put away process, while still accounting for inventory in/out.

## Ship returned goods to vendor (60.40.080.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.4.4.1 Plan, transport, and deliver outbound product
- Functional area: Business process catalog > Inventory to deliver

Returning goods to vendor in Dynamics 365 finance and operations apps involves creating return orders, processing shipments back to vendors, and updating inventory and financial records.

### Manually return goods to a vendor in Dynamics 365 Supply Chain Management (60.40.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-ap-system-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-match-against-received-quantity; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/audit-invoices-key-data-ap-system; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00002-specify-lading-address-intra-community; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-depreciation-of-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00004-manage-vendor-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00007-self-billed-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/purchase-order-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/purchase-order-codes-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-variant-products-purchase-order-variant-weights; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-impact-analysis-simulation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-faq; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-approval-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-creation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-one-time-supplier; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-repeat-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-check-price-discrepancies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-parameters; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-purchase-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/register-items-basic-warehousing

Manually returning goods can be processed in Dynamics, by creating a credit and return memo against the current purchase order that has been fully received. This involves indicating the inbound lines received, it's quantity and any tracking information such as batch or serial numbers.  Once setup and posted for the return, end users can manually setup pickup for the goods, or ship via a parcel carrier outside of dynamics if needed.

#### Manually return goods to a vendor in Dynamics 365 Supply Chain Management (60.40.080.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-ap-system-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-match-against-received-quantity; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/audit-invoices-key-data-ap-system; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00002-specify-lading-address-intra-community; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-depreciation-of-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00004-manage-vendor-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00007-self-billed-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/purchase-order-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/purchase-order-codes-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-variant-products-purchase-order-variant-weights; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-impact-analysis-simulation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-faq; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-approval-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-creation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-one-time-supplier; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-repeat-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-check-price-discrepancies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-parameters; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-purchase-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/register-items-basic-warehousing

Manually return goods to a vendor in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.080.100.100.100` Perform manually return goods to a vendor — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.080.100.100.200` Review manually return goods to a vendor results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually return goods to a vendor in Dynamics 365 Business Central (60.40.080.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

When PO is not available to use for producing a return order, user can, manually create the return.  Information from specific lot can still be traced if desired, or the return can be captured as a new item adjustment without tying back to original order.

### Use a product receipt on the purchase order to return goods to the vendor in Dynamics 365 Supply Chain Management (60.40.080.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-ap-system-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-match-against-received-quantity; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/audit-invoices-key-data-ap-system; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00002-specify-lading-address-intra-community; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-depreciation-of-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00004-manage-vendor-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00007-self-billed-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/purchase-order-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/purchase-order-codes-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-variant-products-purchase-order-variant-weights; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-impact-analysis-simulation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-faq; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-approval-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-creation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-one-time-supplier; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-repeat-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-check-price-discrepancies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-parameters; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-purchase-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/register-items-basic-warehousing

To return goods to a vendor using a product receipt in Dynamics 365 Supply Chain Management, you first create a purchase order with a negative quantity for the items being returned. Then, you record a product receipt against this return order, which essentially registers the return shipment with the vendor.

#### Use a product receipt on the purchase order to return goods to the vendor in Dynamics 365 Supply Chain Management (60.40.080.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-ap-system-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-match-against-received-quantity; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/audit-invoices-key-data-ap-system; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00002-specify-lading-address-intra-community; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-depreciation-of-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00004-manage-vendor-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00007-self-billed-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/purchase-order-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/purchase-order-codes-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-variant-products-purchase-order-variant-weights; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-impact-analysis-simulation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-faq; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-approval-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-creation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-one-time-supplier; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-repeat-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-check-price-discrepancies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-parameters; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-purchase-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/register-items-basic-warehousing

Use a product receipt on the purchase order to return goods to the vendor in Dynamics 365 Supply Chain Management. Questions to ask include how this warehouse activity is triggered and confirmed and who performs it, and which exceptions occur most. Listen for indicators such as mobile-device execution, batch or serial tracking, cross-docking, and consignment ownership.

Test cases:

- `60.40.080.200.100.100` Perform use a product receipt on the purchase order to return goods to the vendor — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.080.200.100.200` Review use a product receipt on the purchase order to return goods to the vendor results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use a product receipt on the purchase order to return goods to the vendor in Dynamics 365 Business Central (60.40.080.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement

Copy from PO directly into a return order, to reduce manual transactions and increase inventory accuracy within the system.  Also provides a way of measuring vendor performance and non-conformance.

### Ship returned fleet equipment to suppliers in NAXT365 (60.40.080.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Ship fleet equipment returns using NAXT Equipment Operations Mobile App in NAXT365 (60.40.080.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Handover returned fleet equipment for supplier pickup in NAXT365 (60.40.080.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Handover supplier returns using NAXT Equipment Operations Mobile App in NAXT365 (60.40.080.703)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

## Confirm shipment and delivery (60.40.090.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Inventory to deliver

Confirm shipment and delivery is part of the Inventory to deliver business process (added per the 2026-07-10 L1-L3 structure review, A1).

### Confirm a shipment in Dynamics 365 Supply Chain Management (60.40.090.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > All shipments
- Menu item: WHSShipPlanningListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/commercial-invoice; https://learn.microsoft.com/dynamics365/supply-chain/transportation/usmca-certification-of-origin; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling

Confirm a shipment.

#### Confirm a shipment in Dynamics 365 Supply Chain Management (60.40.090.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Outbound shipments > All shipments
- Menu item: WHSShipPlanningListPage
- Functional area: Functional areas > Operations > Item management
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/commercial-invoice; https://learn.microsoft.com/dynamics365/supply-chain/transportation/usmca-certification-of-origin; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/about-shipment-consolidation-policies; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling

On the All shipments page, confirm the shipment after loading so inventory is issued, the bill of lading posts, and the shipment status advances. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.40.090.100.100.100` Confirm a shipment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.090.100.100.200` Generate the bill of lading — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record proof of delivery in Dynamics 365 Supply Chain Management (60.40.090.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Loads > All loads
- Menu item: WHSLoadPlanningListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

Record proof of delivery.

#### Record proof of delivery in Dynamics 365 Supply Chain Management (60.40.090.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Loads > All loads
- Menu item: WHSLoadPlanningListPage
- Functional area: Functional areas > Operations > Service operations > Service delivery
- References: https://learn.microsoft.com/dynamics365/supply-chain/transportation/plan-loads-hub-consolidation; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/inbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/load-receive-complete; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/outbound-load-handling; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/use-load-planning-workbench-plan-loads-shipments

On the All loads page, record the load shipped confirmation and delivery details / proof of delivery to close out the outbound process. Questions to ask include how this activity is triggered, sequenced, and confirmed and who performs it. Listen for indicators such as wave processing, mobile-device execution, replenishment triggers, and carrier document requirements.

Test cases:

- `60.40.090.200.100.100` Record load shipped confirmation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.40.090.200.100.200` Review load and shipment summary — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Confirm shipment of fleet equipment sales in NAXT365 (60.40.090.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Confirm fleet sales shipments using NAXT Equipment Operations Mobile App in NAXT365 (60.40.090.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Handover sold fleet equipment for customer pickup in NAXT365 (60.40.090.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Handover fleet sales pickups using NAXT Equipment Operations Mobile App in NAXT365 (60.40.090.703)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Outbound inventory
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/
