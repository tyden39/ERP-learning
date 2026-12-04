# Manage inventory quality (60.50.000.000)

End-to-end process: **Inventory to deliver** (60.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3 Produce/Assemble/Test product
- Functional area: Business process catalog > Inventory to deliver

Managing inventory quality in Dynamics 365 finance and operations apps includes quality order creation, inspection, quarantine, batch/serial tracking, expiration management, and handling returns. It supports automated quality checks, batch disposition, and integration with vendor scorecards and compliance reporting.


## Define quality procedures and tools (60.50.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Inventory to deliver

Set up the foundational quality management data used across inspections: test groups, test variables and their outcomes, test instruments and calibration, item sampling, acceptance sampling charts, and non-conformance procedures. These records define how quality is measured and controlled before any quality order is created.

### Create test groups in Dynamics 365 Supply Chain Management (60.50.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test groups
- Menu item: InventTestGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-groups

Create test groups in Dynamics 365 Supply Chain Management to define reusable collections of quality tests that can be associated with items and quality processes.

#### Create test groups in Dynamics 365 Supply Chain Management (60.50.010.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test groups
- Menu item: InventTestGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-groups

On the Test groups page, define the test groups that bundle the quality tests applied to items during inspection. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.100.100.100` Create a test group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.100.100.200` View a test group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.100.100.300` Update a test group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.100.100.400` Delete a test group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure problem types in Dynamics 365 Supply Chain Management (60.50.010.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Problem types
- Menu item: &mi=Display:InventProblemType
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Create and configure problem types using only the captured Problem types setup surface. During discovery, ask how Description and Problem type should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.50.010.100.200.100` Start a problem type setup record — Use only the captured New control; stop at every uncaptured continuation.

### Create test instruments in Dynamics 365 Supply Chain Management (60.50.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test instruments
- Menu item: InventTestInstrument
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-instruments

Create test instruments in Dynamics 365 Supply Chain Management to represent the measuring equipment used during quality inspections, supporting consistent and calibrated measurement.

#### Create test instruments in Dynamics 365 Supply Chain Management (60.50.010.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test instruments
- Menu item: InventTestInstrument
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-instruments

Set up and use test instruments used to record quality measurements in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.200.100.100` Create a test instrument — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.200.100.200` View a test instrument — Read one exact approved existing test instrument in @company. Confirm the full identity before named native field checks; requested expectations and omissions remain distinct. Do not create a fixture, resolve/assign new references, change Units precision or execute quality/calibration.
- `60.50.010.200.100.300` Update a test instrument — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.200.100.400` Delete a test instrument — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create calibration procedures and calibration groups in Dynamics 365 Supply Chain Management (60.50.010.220)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Calibration
- Menu item: InventTestInstrumentCalibration
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Define calibration procedures and calibration groups in Dynamics 365 Supply Chain Management to govern how test instruments are calibrated and grouped for scheduling and compliance.

#### Create calibration procedures and calibration groups in Dynamics 365 Supply Chain Management (60.50.010.220.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Calibration
- Menu item: InventTestInstrumentCalibration
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use calibration procedures and groups for test instruments in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.220.100.100` Create a calibration procedure or group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.220.100.200` View a calibration procedure or group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.220.100.300` Update a calibration procedure or group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.220.100.400` Delete a calibration procedure or group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a calibration group in Dynamics 365 Supply Chain Management (60.50.010.220.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Calibration groups
- Menu item: &mi=Display:QMSInventCalibrationGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured New, Calibration group, Description, and Save controls to enter a bounded calibration group setup. Discovery guidance: Ask which measuring devices share calibration requirements, who owns each group, and how group names align to calibration procedures. Listen for overlapping groups, missing ownership, inconsistent descriptions, and audit-traceability needs. During discovery, ask how Description and Calibration group should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.50.010.220.200.100` Create a calibration group — Use New to enter only the caller-supplied calibration group values and invoke Save. Stop without asserting persistence or downstream effects.

### Create calibration label layouts in Dynamics 365 Supply Chain Management (60.50.010.240)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Calibration label layouts
- Menu item: InventTestCalibrationLabel
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Configure calibration label layouts in Dynamics 365 Supply Chain Management so that calibration status labels can be printed and applied to test instruments.

#### Create calibration label layouts in Dynamics 365 Supply Chain Management (60.50.010.240.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Calibration label layouts
- Menu item: InventTestCalibrationLabel
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use calibration label layouts in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.240.100.100` Create a calibration label layout — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.240.100.200` View a calibration label layout — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.240.100.300` Update a calibration label layout — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.240.100.400` Delete a calibration label layout — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create test instrument tags in Dynamics 365 Supply Chain Management (60.50.010.260)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test instrument tags
- Menu item: InventTestInstrumentTag
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Create test instrument tags in Dynamics 365 Supply Chain Management to identify and track individual instruments used in quality inspections and calibration.

#### Create test instrument tags in Dynamics 365 Supply Chain Management (60.50.010.260.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test instrument tags
- Menu item: InventTestInstrumentTag
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use test instrument tags for calibration tracking in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.260.100.100` Create a test instrument tag — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.260.100.200` View a test instrument tag — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.260.100.300` Update a test instrument tag — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.260.100.400` Delete a test instrument tag — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create non conformance and correction procedures in Dynamics 365 Supply Chain Management (60.50.010.280)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Non conformance
- Menu item: InventNonConformanceProcedure
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Define non-conformance and correction procedures in Dynamics 365 Supply Chain Management that standardize how quality issues are documented and corrected.

#### Create non conformance and correction procedures in Dynamics 365 Supply Chain Management (60.50.010.280.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Non conformance
- Menu item: InventNonConformanceProcedure
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use non conformance and correction procedures in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.280.100.100` Create a non conformance procedure — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.280.100.200` View a non conformance procedure — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.280.100.300` Update a non conformance procedure — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.280.100.400` Delete a non conformance procedure — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create test variables in Dynamics 365 Supply Chain Management (60.50.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test variables
- Menu item: InventTestVariable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management

Create test variables in Dynamics 365 Supply Chain Management to define the qualitative outcomes and options that a quality test can record.

#### Create test variables in Dynamics 365 Supply Chain Management (60.50.010.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test variables
- Menu item: InventTestVariable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management

On the Test variables page, define the qualitative variables (with outcomes) used by quality tests. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.300.100.100` Create a test variable — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.300.100.200` View a test variable — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.300.100.300` Update a test variable — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.300.100.400` Delete a test variable — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.300.100.500` Define outcomes for a test variable — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

### Create item samplings in Dynamics 365 Supply Chain Management (60.50.010.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Item sampling
- Menu item: InventItemSampling
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-item-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes

Create item sampling definitions in Dynamics 365 Supply Chain Management to control how much of a quantity is sampled when a quality order is generated.

#### Create item samplings in Dynamics 365 Supply Chain Management (60.50.010.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Item sampling
- Menu item: InventItemSampling
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-item-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes

On the Item samplings page, define how much inventory is sampled for inspection - by percent, fixed quantity, full license plate, or acceptance sampling - and the sampling scope. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.400.100.100` Create a item sampling — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.400.100.200` View a item sampling — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.400.100.300` Update a item sampling — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.400.100.400` Delete a item sampling — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.400.100.500` Configure acceptance sampling on an item sampling — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Create acceptance sampling charts in Dynamics 365 Supply Chain Management (60.50.010.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Acceptance sampling charts
- Menu item: QMSAQLChart
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling

Create acceptance sampling charts in Dynamics 365 Supply Chain Management to determine sample sizes and accept or reject criteria based on lot size and target quality levels.

#### Create acceptance sampling charts in Dynamics 365 Supply Chain Management (60.50.010.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Acceptance sampling charts
- Menu item: QMSAQLChart
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling

Define the acceptance quality limit (AQL) charts and inspection levels used by acceptance sampling. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.010.500.100.100` Create a acceptance sampling chart — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.500.100.200` View a acceptance sampling chart — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.500.100.300` Update a acceptance sampling chart — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.010.500.100.400` Delete a acceptance sampling chart — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure an inspection level in Dynamics 365 Supply Chain Management (60.50.010.500.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Acceptance sampling > Inspection levels
- Menu item: &mi=Display:QMSAQLInspectionLevel
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured New, Inspection level, Inspection level type, Description, and Save controls to enter a bounded inspection level setup. Discovery guidance: Ask how inspection levels differ, who approves them, and how they align to acceptance-sampling policy. Listen for duplicate levels, unclear level types, supplier-risk exceptions, and inconsistent naming. During discovery, ask how Description, Inspection level, and Inspection level type should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.50.010.500.200.100` Create an inspection level — Use New to enter only the caller-supplied inspection level values and invoke Save. Stop without asserting persistence or downstream effects.

### Define CAPA policies in Dynamics 365 Supply Chain Management (60.50.010.550)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Human resources

Define CAPA policies in Dynamics 365 Supply Chain Management groups setup activities for this policy area.

#### Create and configure cAPA category in Dynamics 365 Supply Chain Management (60.50.010.550.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA categories
- Menu item: QMSCAPACategory
- Functional area: Functional areas > Human resources > Human resources

Use the captured CAPA categories setup surface to configure setup data for Define CAPA policies in Dynamics 365 Supply Chain Management.

Test cases:

- `60.50.010.550.310.100` View cAPA category — Validate view capa category using the profiled setup surface.
- `60.50.010.550.310.200` Open in Microsoft Office — Validate open in microsoft office using the profiled setup surface.

#### Create and configure cAPA worker group in Dynamics 365 Supply Chain Management (60.50.010.550.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > CAPA management > CAPA worker groups
- Menu item: QMSCAPAWorkerGroup
- Functional area: Functional areas > Human resources > Human resources

Use the captured CAPA worker groups setup surface to configure setup data for Define CAPA policies in Dynamics 365 Supply Chain Management.

Test cases:

- `60.50.010.550.320.100` View cAPA worker group — Validate view capa worker group using the profiled setup surface.
- `60.50.010.550.320.200` Open in Microsoft Office — Validate open in microsoft office using the profiled setup surface.

## Build quality plans (60.50.020.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Inventory to deliver

Define how and when quality orders are generated by configuring quality associations, test groups, quality tests, item test groups, and flexible sampling plans. Quality plans connect items and processes such as purchase, sales, production, and quarantine to the tests that must be performed.

### Configure quality order prioritization in Dynamics 365 Supply Chain Management (60.50.020.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Configure quality order priorities in Dynamics 365 Supply Chain Management so quality teams can consistently sequence and manage quality control work.

#### Configure quality order priority in Dynamics 365 Supply Chain Management (60.50.020.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Quality order priority
- Menu item: &mi=Display:QMSInventQualityOrderPriority
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Configure and maintain Inventory management > Setup > Quality control > Quality order priority for the parent scenario.

Test cases:

- `60.50.020.010.010.100` Create quality order priority — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.010.010.200` View quality order priority — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.010.010.300` Update quality order priority — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.010.010.400` Delete quality order priority — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Configure quality testing organization in Dynamics 365 Supply Chain Management (60.50.020.020)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Configure the organizational reference data for quality testing in Dynamics 365 Supply Chain Management, including the departments and locations responsible for performing quality tests.

#### Configure test departments in Dynamics 365 Supply Chain Management (60.50.020.020.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Test departments
- Menu item: &mi=Display:QMSInventTestDepartment
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration

Configure and maintain Inventory management > Setup > Quality control > Test departments for the parent scenario.

Test cases:

- `60.50.020.020.010.100` Create test department — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.020.010.200` View test department — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.020.010.300` Update test department — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.020.010.400` Delete test department — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure test locations in Dynamics 365 Supply Chain Management (60.50.020.020.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Test locations
- Menu item: &mi=Display:QMSInventTestLocation
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration

Configure and maintain Inventory management > Setup > Quality control > Test locations for the parent scenario.

Test cases:

- `60.50.020.020.020.100` Create test location — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.020.020.200` View test location — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.020.020.300` Update test location — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.020.020.400` Delete test location — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create quality associations in Dynamics 365 Supply Chain Management (60.50.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Quality associations
- Menu item: InventTestAssociationTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-associations; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes

Used to generate quality oders automatically based on triggers. (Note: test cases should highlight all of the different references such as purchasing, production, transfer order, sales returns, etc)

#### Create quality associations in Dynamics 365 Supply Chain Management (60.50.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Quality associations
- Menu item: InventTestAssociationTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-associations; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes

On the Quality associations page, define the rules that automatically generate quality orders for a reference type (purchase, sales, production, quarantine, and more), item scope, test group, and sampling. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.020.100.100.100` Create a quality association — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.100.100.200` View a quality association — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.100.100.300` Update a quality association — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.100.100.400` Delete a quality association — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.100.100.500` Set the reference type and item scope for a quality association — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Create quality test groups in Dynamics 365 Supply Chain Management (60.50.020.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test groups
- Menu item: InventTestGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-groups

Create quality test groups in Dynamics 365 Supply Chain Management that combine the specific tests, test variables, and acceptable results to run against an item during inspection.

#### Configure diagnostic groups in Dynamics 365 Supply Chain Management (60.50.020.200.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Diagnostic groups
- Menu item: &mi=Display:QMSInventTestDiagnosticGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-diagnostic-types

Configure and maintain Inventory management > Setup > Quality management > Diagnostic groups for the parent scenario.

Test cases:

- `60.50.020.200.020.100` Create diagnostic group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.200.020.200` View diagnostic group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.200.020.300` Update diagnostic group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.200.020.400` Delete diagnostic group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create quality test groups in Dynamics 365 Supply Chain Management (60.50.020.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Test groups
- Menu item: InventTestGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-groups

On the Test groups page, build the quality test groups (bundles of tests, variables, and sampling) that are applied by quality associations. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.020.200.100.100` Create a quality test group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.200.100.200` View a quality test group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.200.100.300` Update a quality test group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.200.100.400` Delete a quality test group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create quality test item groups in Dynamics 365 Supply Chain Management (60.50.020.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Item test groups
- Menu item: InventItemTestGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Create quality test item groups in Dynamics 365 Supply Chain Management to group items that share the same quality testing requirements.

#### Create quality test item groups in Dynamics 365 Supply Chain Management (60.50.020.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Item test groups
- Menu item: InventItemTestGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Define item test groups that link items to their applicable quality tests. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.020.300.100.100` Create a item test group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.300.100.200` View a item test group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.300.100.300` Update a item test group — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.300.100.400` Delete a item test group — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a quality group in Dynamics 365 Supply Chain Management (60.50.020.300.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Quality groups
- Menu item: InventTestQualityGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Maintain quality-group definitions that identify groups of items sharing quality requirements. The supported View checks the exact group and Description; header creation and Add-items membership require their separately qualified input/commit paths.

Test cases:

- `60.50.020.300.200.100` View quality group definition — Read the approved existing quality group definition in its exact company/context without New, lookup assignment, query criteria, OK, Save, worker/quality-order or inventory execution.

#### Maintain item quality group assignments in Dynamics 365 Supply Chain Management (60.50.020.300.300)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality control > Item quality groups
- Menu item: InventTestItemQualityGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Maintain the association between an item and its quality group using the exact two-reference identity. The supported View checks existing assignments; reference binding, insertion and Save remain separately qualified.

Test cases:

- `60.50.020.300.300.100` View item quality group assignment — Read the approved existing item quality group assignment in its exact company/context without New, lookup assignment, query criteria, OK, Save, worker/quality-order or inventory execution.

### Create quality tests in Dynamics 365 Supply Chain Management (60.50.020.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Tests
- Menu item: InventTestTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-responsible-workers; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-variables; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-tests

To create quality tests in Dynamics 365 Supply Chain Management, navigate to Inventory management module to add a test. Define the test by specifying a unique ID, a descriptive name, the test type (e.g., fraction, integer, or option), and the test instrument to be used.

#### Create quality tests in Dynamics 365 Supply Chain Management (60.50.020.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Tests
- Menu item: InventTestTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-responsible-workers; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-test-variables; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-tests

Define the individual quality tests (with test variables, instruments, and units) used inside test groups. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.020.400.100.100` Create a quality test — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.400.100.200` View a quality test — Read one exact approved existing quality test in @company. Confirm the full identity before named native field checks; requested expectations and omissions remain distinct. Do not create a fixture, resolve/assign new references, change Units precision or execute quality/calibration.
- `60.50.020.400.100.300` Update a quality test — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.400.100.400` Delete a quality test — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create flexible sampling plans in Dynamics 365 Supply Chain Management (60.50.020.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Flexible sampling plans
- Menu item: QMSInventFlexSamplingPlan
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-flexible-sampling-plans

Create flexible sampling plans in Dynamics 365 Supply Chain Management to vary inspection frequency and sample size dynamically based on prior quality results.

#### Create flexible sampling plans in Dynamics 365 Supply Chain Management (60.50.020.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Flexible sampling plans
- Menu item: QMSInventFlexSamplingPlan
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-flexible-sampling-plans

On the Flexible sampling plans page, define tightened/normal/reduced sampling levels with pass and fail actions that adjust inspection intensity over time. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.020.500.100.100` Create a flexible sampling plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.500.100.200` View a flexible sampling plan — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.500.100.300` Update a flexible sampling plan — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.500.100.400` Delete a flexible sampling plan — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.020.500.100.500` Add sampling levels to a flexible sampling plan — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

## Maintain quality certifications (60.50.030.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Inventory to deliver

Manage the certifications, calibration records, audit logs, and electronic-signature controls that keep quality processes compliant and auditable, including maintaining third-party certifications and the security permissions that govern quality controls.

### Create and process test instrument tag calibration records in Dynamics 365 Supply Chain Management (60.50.030.020)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Calibration records
- Menu item: InventTestInstrumentCalibrationRecord
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Create and process calibration records for test instrument tags in Dynamics 365 Supply Chain Management to keep measuring equipment certified and audit-ready.

#### Create and process test instrument tag calibration records in Dynamics 365 Supply Chain Management (60.50.030.020.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Calibration records
- Menu item: InventTestInstrumentCalibrationRecord
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use test instrument tag calibration records in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.030.020.100.100` Create a calibration record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.020.100.200` View a calibration record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.020.100.300` Update a calibration record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.020.100.400` Delete a calibration record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Monitor flexible sampling activities and adjust as needed in Dynamics 365 Supply Chain Management (60.50.030.040)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Flexible sampling
- Menu item: QMSFlexSamplingMonitor
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Monitor flexible sampling activity in Dynamics 365 Supply Chain Management and adjust sampling parameters as quality performance changes.

#### Monitor flexible sampling activities and adjust as needed in Dynamics 365 Supply Chain Management (60.50.030.040.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Flexible sampling
- Menu item: QMSFlexSamplingMonitor
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use flexible sampling activity monitoring in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.030.040.100.100` Create a flexible sampling monitor — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.040.100.200` View a flexible sampling monitor — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.040.100.300` Update a flexible sampling monitor — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.040.100.400` Delete a flexible sampling monitor — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use audit logs to maintain third-party certifications in Dynamics 365 Supply Chain Management (60.50.030.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: System administration > Inquiries > Database > Database log
- Menu item: SysDatabaseLog
- Functional area: Functional areas > Information technology > Applications > System administration

Use audit logs in Dynamics 365 Supply Chain Management to evidence and maintain third-party quality certifications.

#### Use audit logs to maintain third-party certifications in Dynamics 365 Supply Chain Management (60.50.030.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: System administration > Inquiries > Database > Database log
- Menu item: SysDatabaseLog
- Functional area: Functional areas > Information technology > Applications > System administration

Set up and use audit logging for quality certifications in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.030.100.100.100` Create a audit log entry — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.100.100.200` View a audit log entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.100.100.300` Update a audit log entry — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.100.100.400` Delete a audit log entry — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use electronic signatures for quality certifications in Dynamics 365 Supply Chain Management (60.50.030.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Electronic signature > Electronic signature requirements
- Menu item: SysSignatureRequirementTable
- Functional area: Functional areas > Operations > Item management > Product information management

Apply electronic signatures in Dynamics 365 Supply Chain Management to quality certification steps so that critical quality approvals are authenticated and traceable.

#### Use electronic signatures for quality certifications in Dynamics 365 Supply Chain Management (60.50.030.200.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Electronic signature > Electronic signature requirements
- Menu item: SysSignatureRequirementTable
- Functional area: Functional areas > Operations > Item management > Product information management

Set up and use electronic signature requirements for quality in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.030.200.100.100` Create a electronic signature requirement — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.200.100.200` View a electronic signature requirement — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.200.100.300` Update a electronic signature requirement — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.200.100.400` Delete a electronic signature requirement — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define security permissions for quality audit logging and controls in Dynamics 365 Supply Chain Management (60.50.030.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: System administration > Security > Security configuration
- Menu item: SysSecurityConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Configure security permissions in Dynamics 365 Supply Chain Management that govern who can change quality controls and what activity is captured in audit logs.

#### Define security permissions for quality audit logging and controls in Dynamics 365 Supply Chain Management (60.50.030.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: System administration > Security > Security configuration
- Menu item: SysSecurityConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Set up and use security permissions for quality audit and controls in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.030.300.100.100` Create a security role permission — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.300.100.200` View a security role permission — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.300.100.300` Update a security role permission — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.030.300.100.400` Delete a security role permission — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Inspect inventory (60.50.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Inventory to deliver

Create and process quality orders to inspect inventory against the applicable test group, record results, and validate pass or fail outcomes. Inspections can be routine, ad hoc, destructive, acceptance-sampling based, or triggered by expiration, and results can be captured through quick result entry.

### Create quality orders in Dynamics 365 Supply Chain Management (60.50.040.050)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Can be done manually or automatically through a quality association.

#### Create quality orders in Dynamics 365 Supply Chain Management (60.50.040.050.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

On the Quality orders page, create and process quality orders to inspect inventory against a test group and record results. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.050.100.100` Create a quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.050.100.200` Record quality order results — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.050.100.300` Validate a quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Perform destructive quality tests in Dynamics 365 Supply Chain Management (60.50.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Perform destructive quality tests in Dynamics 365 Supply Chain Management, recording that inspected samples are consumed or destroyed during testing and adjusting inventory accordingly.

#### Perform destructive quality tests in Dynamics 365 Supply Chain Management (60.50.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use destructive testing where the test quantity is consumed in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.100.100.100` Create a destructive test quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.100.100.200` View a destructive test quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.100.100.300` Update a destructive test quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.100.100.400` Delete a destructive test quality order — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Execute an ad hoc inspection in Dynamics 365 Supply Chain Management (60.50.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Create and process an ad hoc quality order in Dynamics 365 Supply Chain Management to inspect inventory outside the standard automatically generated quality checks.

#### Execute an ad hoc inspection in Dynamics 365 Supply Chain Management (60.50.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use ad hoc (manually created) quality inspections in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.200.100.100` Create a ad hoc quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.200.100.200` View a ad hoc quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.200.100.300` Update a ad hoc quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.200.100.400` Delete a ad hoc quality order — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Inspect expired inventory in Dynamics 365 Supply Chain Management (60.50.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Generate and process quality orders for expired inventory in Dynamics 365 Supply Chain Management to determine whether expired stock can be released, reworked, or scrapped.

#### Inspect expired inventory in Dynamics 365 Supply Chain Management (60.50.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use inspection of expired batches in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.300.100.100` Create a expired inventory quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.300.100.200` View a expired inventory quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.300.100.300` Update a expired inventory quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.300.100.400` Delete a expired inventory quality order — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Perform a routine inspection in Dynamics 365 Supply Chain Management (60.50.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Inspecting different types of quality orders based on different references such as purchasing, production, sales returns, transfer orders, etc.

#### Perform a routine inspection in Dynamics 365 Supply Chain Management (60.50.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use routine inspections triggered by quality associations in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.400.100.100` Create a routine quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.400.100.200` View a routine quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.400.100.300` Update a routine quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.400.100.400` Delete a routine quality order — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Perform a routine inspection using acceptance sampling in Dynamics 365 Supply Chain Management (60.50.040.420)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Process a routine quality order using acceptance sampling in Dynamics 365 Supply Chain Management, applying acceptance sampling charts to decide accept or reject outcomes.

#### Perform a routine inspection using acceptance sampling in Dynamics 365 Supply Chain Management (60.50.040.420.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use routine inspection using acceptance sampling in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.420.100.100` Create a acceptance sampling quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.420.100.200` View a acceptance sampling quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.420.100.300` Update a acceptance sampling quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.420.100.400` Delete a acceptance sampling quality order — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Update customer-specific Certificate of Analysis (COA) requirements on Quality order in Dynamics 365 Supply Chain Management (60.50.040.440)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Update customer-specific Certificate of Analysis requirements on a quality order in Dynamics 365 Supply Chain Management so that inspection results meet each customer's documentation needs.

#### Update customer-specific Certificate of Analysis (COA) requirements on Quality order in Dynamics 365 Supply Chain Management (60.50.040.440.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use customer-specific Certificate of Analysis requirements in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.440.100.100` Create a COA requirement — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.440.100.200` View a COA requirement — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.440.100.300` Update a COA requirement — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.440.100.400` Delete a COA requirement — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure certificate of analysis customer group in Dynamics 365 Supply Chain Management (60.50.040.440.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Certificate of analysis > Certificate of analysis customer groups
- Menu item: QMSInventTestCertOfAnalysisCustGroup
- Functional area: Functional areas > Operations > Item management > Engineering

Use the cached Certificate of analysis customer groups form profile to create and configure certificate of analysis customer group in Dynamics 365 Supply Chain Management. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `60.50.040.440.710.100` Create certificate of analysis customer group — Prerequisite: open the cached Certificate of analysis customer groups page and perform one profile-supported objective: Create certificate of analysis customer group. Do not infer continuation beyond captured controls.
- `60.50.040.440.710.200` View certificate of analysis customer group — Prerequisite: open the cached Certificate of analysis customer groups page and perform one profile-supported objective: View certificate of analysis customer group. Do not infer continuation beyond captured controls.
- `60.50.040.440.710.300` Delete certificate of analysis customer group — Prerequisite: open the cached Certificate of analysis customer groups page and perform one profile-supported objective: Delete certificate of analysis customer group. Do not infer continuation beyond captured controls.

### Utilize quick result entry to record quality test results for regular quality orders in Dynamics 365 Supply Chain Management (60.50.040.460)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quick result entry
- Menu item: InventQualityOrderQuickResult
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use quick result entry in Dynamics 365 Supply Chain Management to rapidly capture test results across multiple lines of a regular quality order.

#### Utilize quick result entry to record quality test results for regular quality orders in Dynamics 365 Supply Chain Management (60.50.040.460.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quick result entry
- Menu item: InventQualityOrderQuickResult
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use quick result entry for regular quality orders in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.460.100.100` Create a quick result entry — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.460.100.200` View a quick result entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.460.100.300` Update a quick result entry — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.460.100.400` Delete a quick result entry — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Utilize quick result entry to record quality test results for acceptance sampling quality orders in Dynamics 365 Supply Chain Management (60.50.040.470)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quick result entry
- Menu item: InventQualityOrderQuickResult
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use quick result entry in Dynamics 365 Supply Chain Management to rapidly capture test results for acceptance sampling quality orders.

#### Utilize quick result entry to record quality test results for acceptance sampling quality orders in Dynamics 365 Supply Chain Management (60.50.040.470.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quick result entry
- Menu item: InventQualityOrderQuickResult
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use quick result entry for acceptance sampling quality orders in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.470.100.100` Create a quick result entry (acceptance sampling) — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.470.100.200` View a quick result entry (acceptance sampling) — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.470.100.300` Update a quick result entry (acceptance sampling) — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.470.100.400` Delete a quick result entry (acceptance sampling) — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Record batch attributes from a quality inspection in Dynamics 365 Supply Chain Management (60.50.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Record batch attributes captured during a quality inspection in Dynamics 365 Supply Chain Management so that measured values update the batch record for downstream use.

#### Record batch attributes from a quality inspection in Dynamics 365 Supply Chain Management (60.50.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use recording batch attributes from quality results in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.500.100.100` Create a batch attribute result — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.500.100.200` View a batch attribute result — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.500.100.300` Update a batch attribute result — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.500.100.400` Delete a batch attribute result — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Ship finished samples to external testing in Dynamics 365 Supply Chain Management (60.50.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Ship finished samples to an external laboratory for testing in Dynamics 365 Supply Chain Management and track the samples until results are returned.

#### Ship finished samples to external testing in Dynamics 365 Supply Chain Management (60.50.040.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use shipping samples to external labs in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.600.100.100` Create a external sample shipment — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.600.100.200` View a external sample shipment — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.600.100.300` Update a external sample shipment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.600.100.400` Delete a external sample shipment — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Subcontract quality testing via quality order in Dynamics 365 Supply Chain Management (60.50.040.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Subcontract quality testing to a third party using a quality order in Dynamics 365 Supply Chain Management, coordinating external inspection within the quality process.

#### Subcontract quality testing via quality order in Dynamics 365 Supply Chain Management (60.50.040.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quality orders
- Menu item: InventQualityOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-customer-specific-coa; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-instrument-calibration; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-orders; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-quick-results-entry; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/inspect-quality-goods

Set up and use subcontracting quality testing via quality order in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.700.100.100` Create a subcontracted quality order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.700.100.200` View a subcontracted quality order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.700.100.300` Update a subcontracted quality order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.700.100.400` Delete a subcontracted quality order — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Subcontract quality testing via service item in Dynamics 365 Supply Chain Management (60.50.040.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-ap-system-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-match-against-received-quantity; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/audit-invoices-key-data-ap-system; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00002-specify-lading-address-intra-community; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-depreciation-of-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00004-manage-vendor-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00007-self-billed-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/purchase-order-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/purchase-order-codes-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-variant-products-purchase-order-variant-weights; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-impact-analysis-simulation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-faq; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-approval-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-creation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-one-time-supplier; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-repeat-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-check-price-discrepancies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-parameters; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-purchase-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/register-items-basic-warehousing

Subcontract quality testing using a service item in Dynamics 365 Supply Chain Management to procure external testing as a purchased service.

#### Subcontract quality testing via service item in Dynamics 365 Supply Chain Management (60.50.040.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > All purchase orders
- Menu item: PurchTableListPage
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-ap-system-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-match-against-received-quantity; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/audit-invoices-key-data-ap-system; https://learn.microsoft.com/dynamics365/finance/localizations/europe/advance-payment-employee; https://learn.microsoft.com/dynamics365/finance/localizations/europe/eur-00002-specify-lading-address-intra-community; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-commitments-public-sector; https://learn.microsoft.com/dynamics365/finance/localizations/italy/emea-ita-depreciation-of-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/japan/vendor-master-po; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00004-manage-vendor-debit-note-credit-note-gst; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00007-self-billed-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/purchase-order-reverse-charge-vat; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/procurement-sourcing-public-sector; https://learn.microsoft.com/dynamics365/finance/public-sector/purchase-order-codes-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/dynamics365/supply-chain/pim/search-products-product-variants; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/add-variant-products-purchase-order-variant-weights; https://learn.microsoft.com/dynamics365/supply-chain/procurement/financial-tags-procurement; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-agent-impact-analysis-simulation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-faq; https://learn.microsoft.com/dynamics365/supply-chain/procurement/procurement-sourcing-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-approval-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-confirmation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-creation; https://learn.microsoft.com/dynamics365/supply-chain/procurement/purchase-order-overview; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-external-catalog-for-punchout; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-project-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-delivery-schedule; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-order-one-time-supplier; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-repeat-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts; https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-check-price-discrepancies; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-parameters; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/intercompany-purchase-order-for-internal-use; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-purchase-order-sales-order; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/ship-orders-direct-deliveries; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/register-items-basic-warehousing

Set up and use subcontracting quality testing via a service item on a purchase order in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.040.800.100.100` Create a service item subcontract — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.800.100.200` View a service item subcontract — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.800.100.300` Update a service item subcontract — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.040.800.100.400` Delete a service item subcontract — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Report quality non-conformance (60.50.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Inventory to deliver

Record and communicate quality non-conformances, including printing non-conformance tags, recording non-conformance order details, and generating non-conformance reports so that quality issues are documented and actionable.

### Print non conformance tags in Dynamics 365 Supply Chain Management (60.50.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Print non-conformance tags in Dynamics 365 Supply Chain Management to physically identify inventory that has failed quality checks.

#### Print non conformance tags in Dynamics 365 Supply Chain Management (60.50.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Set up and use printing non conformance tags in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.050.100.100.100` Create a non conformance tag — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.100.100.200` View a non conformance tag — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.100.100.300` Update a non conformance tag — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.100.100.400` Delete a non conformance tag — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Print non conformance tags in Dynamics 365 Business Central (60.50.050.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Run reporting tool to create labels, tags and reports for quality and non conformance analysis

### Record the non conformance details in a non conformance order in Dynamics 365 Supply Chain Management (60.50.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Record non-conformance details on a non-conformance order in Dynamics 365 Supply Chain Management to document the quality issue, its source, and its severity.

#### Record the non conformance details in a non conformance order in Dynamics 365 Supply Chain Management (60.50.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Set up and use recording non conformance order details in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.050.200.100.100` Create a non conformance — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.200.100.200` View a non conformance — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.200.100.300` Update a non conformance — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.200.100.400` Delete a non conformance — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Record the non conformance details in a non conformance order in Dynamics 365 Business Central (60.50.050.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

Complete Non-Conformance Setup with types of conformance tracking and reporting options

### Print non conformance report in Dynamics 365 Supply Chain Management (60.50.050.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Print a non-conformance report in Dynamics 365 Supply Chain Management to communicate documented quality issues to stakeholders.

#### Print non conformance report in Dynamics 365 Supply Chain Management (60.50.050.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Set up and use printing the non conformance report in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.050.300.100.100` Create a non conformance report — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.300.100.200` View a non conformance report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.300.100.300` Update a non conformance report — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.050.300.100.400` Delete a non conformance report — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Define non-conformance policies in Dynamics 365 Supply Chain Management (60.50.050.350)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Define non-conformance policies in Dynamics 365 Supply Chain Management groups setup activities for this policy area.

#### Create and configure non conformance operation group in Dynamics 365 Supply Chain Management (60.50.050.350.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Non conformance operation groups
- Menu item: QMSInventTestOperationGroup
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the captured Non conformance operation groups setup surface to configure setup data for Define non-conformance policies in Dynamics 365 Supply Chain Management.

Test cases:

- `60.50.050.350.310.100` Create non conformance operation group — Validate create non conformance operation group using the profiled setup surface.
- `60.50.050.350.310.200` View non conformance operation group — Validate view non conformance operation group using the profiled setup surface.
- `60.50.050.350.310.300` Delete non conformance operation group — Validate delete non conformance operation group using the profiled setup surface.

## Disposition quarantined inventory (60.50.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Inventory to deliver

Decide and execute the disposition of quarantined inventory using batch disposition codes, inventory blocking, inventory statuses, isolation moves, or quarantine orders, so that held stock is released, scrapped, returned, or reworked based on quality outcomes.

### Use batch disposition codes to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Batch attributes > Batch disposition master
- Menu item: PdsBatchDispositionMaster
- Functional area: Functional areas > Operations > Item management > Product information management

Use batch disposition codes in Dynamics 365 Supply Chain Management to control whether quarantined or tested batches can be used, sold, or must be blocked.

#### Use batch disposition codes to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Batch attributes > Batch disposition master
- Menu item: PdsBatchDispositionMaster
- Functional area: Functional areas > Operations > Item management > Product information management

Set up and use batch disposition codes for quarantined inventory in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.060.100.100.100` Create a batch disposition code — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.100.100.200` View a batch disposition code — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.100.100.300` Update a batch disposition code — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.100.100.400` Delete a batch disposition code — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use inventory blocking to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

Use inventory blocking in Dynamics 365 Supply Chain Management to prevent quarantined inventory from being reserved or issued until it is released.

#### Use inventory blocking to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Inventory blocking
- Menu item: InventBlocking
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-blocking; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-maintain-inventory-blocking

On the Inventory blocking page, block a quantity of an item (for example pending a quality order) so it cannot be reserved or shipped. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.060.200.100.100` Create an inventory blocking — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.200.100.200` Unblock inventory — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.200.100.300` View blocked transactions — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use inventory statuses to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Inventory statuses
- Menu item: WHSInventStatus
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-statuses

Use inventory statuses in Dynamics 365 Supply Chain Management to flag quarantined stock as unavailable and control its movement and consumption.

#### Use inventory statuses to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Inventory > Inventory statuses
- Menu item: WHSInventStatus
- Functional area: Functional areas > Operations > Logistics > Inbound inventory
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/inventory-statuses

On the Inventory statuses page, define statuses (for example Available and Blocking) that control whether inventory can be reserved, and use a blocking status to quarantine goods. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.060.300.100.100` Create inventory status — Test type: Create. Execute only the cached-profile actions; stop at every stated uncaptured boundary.
- `60.50.060.300.100.200` View a inventory status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.300.100.300` Update a inventory status — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.300.100.400` Delete a inventory status — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.300.100.500` Create a blocking inventory status — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.300.100.600` Delete inventory status — Test type: Delete. Execute only the cached-profile actions; stop at every stated uncaptured boundary.

### Isolate inventory by moving to another location in Dynamics 365 Supply Chain Management (60.50.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Isolate quarantined inventory in Dynamics 365 Supply Chain Management by moving it to a dedicated quarantine or hold location to keep it separate from available stock.

#### Isolate inventory by moving to another location in Dynamics 365 Supply Chain Management (60.50.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Journal entries > Items > Movement
- Menu item: InventJournalTableMovement
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

Set up and use isolating inventory by moving it to a quarantine location in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.060.400.100.100` Create a inventory movement to isolation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.400.100.200` View a inventory movement to isolation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.400.100.300` Update a inventory movement to isolation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.400.100.400` Delete a inventory movement to isolation — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use a quarantine order to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quarantine orders
- Menu item: InventQuarantineOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use a quarantine order in Dynamics 365 Supply Chain Management to formally place inventory in quarantine and manage its release, scrapping, or return.

#### Use a quarantine order to handle quarantined inventory in Dynamics 365 Supply Chain Management (60.50.060.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Quarantine orders
- Menu item: InventQuarantineOrderTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use quarantine orders that move goods to a quarantine warehouse in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.060.500.100.100` Create a quarantine order — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.500.100.200` View a quarantine order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.500.100.300` Update a quarantine order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.060.500.100.400` Delete a quarantine order — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure quarantine zones in Dynamics 365 Supply Chain Management (60.50.060.500.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Quality management > Quarantine zones
- Menu item: &mi=Display:InventQuarantineZone
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Create and configure quarantine zones using only the captured Quarantine zones setup surface. During discovery, ask how Description and Quarantine zone should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `60.50.060.500.200.100` Start a quarantine zone setup record — Use only the captured New control; stop at every uncaptured continuation.

## Perform corrective and preventative actions (60.50.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Functional area: Business process catalog > Inventory to deliver

Record and manage corrective and preventative actions that arise from quality non-conformances using case management or the CAPA module, apply non-conformance fees, integrate with third-party CAPA systems, and produce corrective-action and CAPA reports.

### Use case management to record details about corrective and preventative actions in Dynamics 365 Supply Chain Management (60.50.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Organization administration > Common > Cases > All cases
- Menu item: smmCaseTableListPage
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Use case management in Dynamics 365 Supply Chain Management to record and track corrective and preventative actions that arise from quality non-conformances.

#### Use case management to record details about corrective and preventative actions in Dynamics 365 Supply Chain Management (60.50.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: Organization administration > Common > Cases > All cases
- Menu item: smmCaseTableListPage
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Set up and use case management for corrective and preventative actions in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.100.100.100` Create a quality case — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.100.100.200` View a quality case — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.100.100.300` Update a quality case — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.100.100.400` Delete a quality case — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use corrective and preventative (CAPA) management module to enter and record details about CAPA cases in Dynamics 365 Supply Chain Management (60.50.070.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Corrective and preventive actions
- Menu item: InventCAPACase
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Use the corrective and preventative action management module in Dynamics 365 Supply Chain Management to enter, investigate, and record CAPA cases.

#### Use corrective and preventative (CAPA) management module to enter and record details about CAPA cases in Dynamics 365 Supply Chain Management (60.50.070.150.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Corrective and preventive actions
- Menu item: InventCAPACase
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use the CAPA management module in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.150.100.100` Create a CAPA case — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.150.100.200` View a CAPA case — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.150.100.300` Update a CAPA case — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.150.100.400` Delete a CAPA case — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Generate non conformance documentation in Dynamics 365 Supply Chain Management (60.50.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Generate non-conformance documentation in Dynamics 365 Supply Chain Management to support corrective and preventative action follow-up.

#### Generate non conformance documentation in Dynamics 365 Supply Chain Management (60.50.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Set up and use generating non conformance documentation in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.200.100.100` Create a non conformance document — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.200.100.200` View a non conformance document — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.200.100.300` Update a non conformance document — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.200.100.400` Delete a non conformance document — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Implement fees for non conformance in Dynamics 365 Supply Chain Management (60.50.070.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceCharge
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Apply fees for non-conformance in Dynamics 365 Supply Chain Management to charge back the cost of quality failures where applicable.

#### Implement fees for non conformance in Dynamics 365 Supply Chain Management (60.50.070.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceCharge
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use applying fees/charges for non conformance in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.300.100.100` Create a non conformance fee — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.300.100.200` View a non conformance fee — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.300.100.300` Update a non conformance fee — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.300.100.400` Delete a non conformance fee — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Integrate to third party to manage corrective and preventative actions in Dynamics 365 Supply Chain Management (60.50.070.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: System administration > Setup > Data management
- Menu item: DataManagementWorkspace
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-enable; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/configure-financial-cross-company-data-sharing; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/prospects-in-prospect-to-cash-enable; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-import-golden-tax-data-entity; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/inventory-value-report-storage; https://learn.microsoft.com/dynamics365/supply-chain/inventory/warehouse-template; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management

Integrate Dynamics 365 Supply Chain Management with a third-party system to manage corrective and preventative actions outside the core application.

#### Integrate to third party to manage corrective and preventative actions in Dynamics 365 Supply Chain Management (60.50.070.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Menu path: System administration > Setup > Data management
- Menu item: DataManagementWorkspace
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-enable; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/configure-financial-cross-company-data-sharing; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/prospects-in-prospect-to-cash-enable; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/configure-filter-workspaces; https://learn.microsoft.com/dynamics365/finance/localizations/china/apac-chn-import-golden-tax-data-entity; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/inventory-value-report-storage; https://learn.microsoft.com/dynamics365/supply-chain/inventory/warehouse-template; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/trade-agreement-export-posted-lines; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/data-entity-support-for-user-configurable-queries-in-warehouse-management

Set up and use integration to third-party CAPA systems in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.400.100.100` Create a third-party CAPA integration — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.400.100.200` View a third-party CAPA integration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.400.100.300` Update a third-party CAPA integration — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.400.100.400` Delete a third-party CAPA integration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Use non conformance corrective actions in Dynamics 365 Supply Chain Management (60.50.070.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Record and process non-conformance corrective actions in Dynamics 365 Supply Chain Management to resolve identified quality issues.

#### Use non conformance corrective actions in Dynamics 365 Supply Chain Management (60.50.070.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Set up and use corrective actions on a non conformance in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.500.100.100` Create a non conformance corrective action — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.500.100.200` View a non conformance corrective action — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.500.100.300` Update a non conformance corrective action — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.500.100.400` Delete a non conformance corrective action — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Print non conformance correction report in Dynamics 365 Supply Chain Management (60.50.070.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Print a non-conformance correction report in Dynamics 365 Supply Chain Management to document the corrective actions taken.

#### Print non conformance correction report in Dynamics 365 Supply Chain Management (60.50.070.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Non conformances
- Menu item: InventNonConformanceTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-processes; https://learn.microsoft.com/dynamics365/supply-chain/inventory/tasks/create-process-non-conformance

Set up and use printing the non conformance correction report in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.600.100.100` Create a non conformance correction report — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.600.100.200` View a non conformance correction report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.600.100.300` Update a non conformance correction report — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.600.100.400` Delete a non conformance correction report — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Print corrective and preventative (CAPA) management report in Dynamics 365 Supply Chain Management (60.50.070.700)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Corrective and preventive actions
- Menu item: InventCAPAReport
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Print a corrective and preventative action management report in Dynamics 365 Supply Chain Management to summarize CAPA case activity and outcomes.

#### Print corrective and preventative (CAPA) management report in Dynamics 365 Supply Chain Management (60.50.070.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Periodic tasks > Quality management > Corrective and preventive actions
- Menu item: InventCAPAReport
- Functional area: Functional areas > Operations > Logistics > Inventory quality

Set up and use printing the CAPA management report in Dynamics 365 Supply Chain Management. Questions to ask include how quality requirements vary by item, process, and customer, and who owns quality dispositions. Listen for indicators such as regulated products, customer-specific certificates, destructive testing, and sampling versus 100 percent inspection.

Test cases:

- `60.50.070.700.100.100` Create a CAPA report — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.700.100.200` View a CAPA report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.700.100.300` Update a CAPA report — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `60.50.070.700.100.400` Delete a CAPA report — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Scrap defective inventory (60.50.090.000)

- Work item type: Process
- Status: 65 - Deprecated (final)
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 4.3.3 Perform quality testing
- Alt. sequence: 60.20.070.000
- Functional area: Business process catalog > Inventory to deliver

In base Dynamics 365 Finance & Operations, scrapping defective inventory is performed using an inventory adjustment journal. Warehouse staff identify items that are damaged, expired, or otherwise unfit for use. They create an inventory journal entry, select the relevant items and quantities, and specify a reason code (such as "scrap" or "defective"). Posting the journal reduces on-hand inventory and updates financial records, ensuring accurate stock and cost accounting. The process may include capturing supporting notes, attaching documentation, and, if configured, triggering workflow approvals for audit purposes.

### Scrap expired inventory using journals in Dynamics 365 Supply Chain Management (60.50.090.100)

- Work item type: Scenario
- Status: 65 - Deprecated (final)
- Products: Supply Chain Management
- Alt. sequence: 60.20.070.100
- Functional area: Functional areas > Operations > Logistics > Inbound inventory

In base Dynamics 365 finance and operations apps, scrapping expired inventory is handled through inventory adjustment journals. Warehouse or inventory managers periodically review stock for expiration, identify expired items, and create an inventory adjustment journal. They select the expired items, enter the quantities to be scrapped, and use a reason code such as "expired." Posting the journal reduces the on-hand inventory and updates financial records accordingly. This process is straightforward, does not require quality orders, and can be supported by standard reporting and optional workflow approvals.

### Scrap expired inventory using journals in Dynamics 365 Business Central (60.50.090.101)

- Work item type: Scenario
- Status: 65 - Deprecated (final)
- Products: Business Central
- Alt. sequence: 60.20.070.101
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Post scrap entries through QA journal to reconcile inventory.  This provides a true measure of inventory consumption and usage, which aids in cost accounting and inventory yields analysis.

### Scrap inventory that failed a quality test from a quality order in Dynamics 365 Supply Chain Management (60.50.090.200)

- Work item type: Scenario
- Status: 65 - Deprecated (final)
- Products: Supply Chain Management
- Alt. sequence: 60.20.070.200
- Functional area: Functional areas > Operations > Logistics > Inventory quality

In base Dynamics 365 finance and operations apps, when inventory fails a quality test, the process typically starts with a quality order. Items are placed in a quality inspection status, and if they fail, the system can trigger a scrap action directly from the quality order. This may involve moving the failed items to a quarantine or scrap location and posting an inventory adjustment to remove them from available stock. The process can be automated with workflows, and quality order results are tracked for compliance and reporting.

### Scrap inventory that failed a quality test from a quality order in Dynamics 365 Business Central (60.50.090.201)

- Work item type: Scenario
- Status: 65 - Deprecated (final)
- Products: Business Central
- Alt. sequence: 60.20.070.201
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

On Quality Setup, choose option to 'scrap' for failed testing, to account for lack of consumption
