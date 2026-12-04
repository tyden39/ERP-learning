# Analyze production operations (70.70.000.000)

End-to-end process: **Plan to produce** (70.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- APQC: 4.3 Produce/Assemble/Test product
- Functional area: Business process catalog > Plan to produce

Activity is part of the broader effort to optimize and monitor manufacturing performance.


## Analyze production costs (70.70.010.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.2.5 Monitor and optimize production process
- Functional area: Business process catalog > Plan to produce

Systematically reviewing and evaluating all expenses associated with manufacturing or fabricating products, including raw materials, labor, overhead, and any variable costs. This process typically includes comparing actual costs incurred during production to standard or estimated costs, identifying variances, and understanding the reasons behind cost fluctuations. The analysis may use production reports, financial statements, and spreadsheets to track cost trends over time, assess profitability, and inform pricing strategies. It also helps organizations ensure that their cost structures remain competitive and sustainable, and supports decision-making for future production planning and resource allocation.

### Analyze production cost trends in Dynamics 365 Supply Chain Management (70.70.010.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Inquiries and reports > Production cost analysis
- Menu item: $mi=ProdCostAnalysis
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

This scenario involves reviewing historical production cost data to identify patterns or trends over time.

#### Analyze production cost trends in Dynamics 365 Supply Chain Management (70.70.010.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Inquiries and reports > Production cost analysis
- Menu item: $mi=ProdCostAnalysis
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Open the production cost analysis inquiry and review historical production cost data across periods to spot patterns and trends that inform pricing, sourcing, and process decisions. Questions to ask include which cost decisions this trend view is expected to inform and which cost components matter most to the plant. Listen for indicators such as rising material or overhead rates, seasonal cost swings, or a focus on a single product family that shapes how the analysis is filtered.

Test cases:

- `70.70.010.100.100.100` Open the production cost trend analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.010.100.100.200` Filter the cost trend to a period and item — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure imported statistical measure in Dynamics 365 Finance (70.70.010.100.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Imported data > Data entity > Imported statistical measures
- Menu item: CAMImportedStatisticalMeasure
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Use the captured Imported statistical measures surface to create and configure imported statistical measure in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `70.70.010.100.610.100` View imported statistical measure — Prerequisite: open the cached Imported statistical measures page and perform one profile-supported objective: View imported statistical measure. Do not infer continuation beyond captured controls.

### Analyze WIP  in Dynamics 365 Supply Chain Management (70.70.010.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Inquiries and reports > Work in process statement
- Menu item: $mi=CostWIPStatement
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

#### Analyze work in process for production in Dynamics 365 Supply Chain Management (70.70.010.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Inquiries and reports > Work in process statement
- Menu item: $mi=CostWIPStatement
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Open the work-in-process statement to review the value of production still in progress so finance and operations can understand unfinished production value at a point in time. Questions to ask include which decisions the WIP figure supports and how often it is reviewed. Listen for indicators such as month-end close pressures, large or aging WIP balances, or a need to reconcile WIP to the general ledger.

Test cases:

- `70.70.010.200.100.100` Open the work in process statement — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.010.200.100.200` Filter the WIP statement to a date and site — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Cost variance analysis in Dynamics 365 Supply Chain Management (70.70.010.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Inquiries and reports > Production variance analysis
- Menu item: $mi=ProdCostVariance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

This scenario involves comparing actual production costs to standard or expected costs to identify variances. It is in scope, as they meeting discusses reviewing production reports and analyzing cost variances, though this is done manually and not through Dynamics 365’s automated variance analysis tools.

#### Analyze production cost variances in Dynamics 365 Supply Chain Management (70.70.010.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Inquiries and reports > Production variance analysis
- Menu item: $mi=ProdCostVariance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Open the production cost variance inquiry and compare actual production costs to standard or expected costs to surface variances for review. Questions to ask include which variances trigger action and how large a variance is considered significant. Listen for indicators such as recurring material price variances, quantity or yield variances, or lot-size variances that point to costing or process issues.

Test cases:

- `70.70.010.300.100.100` Open the production cost variance analysis — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.010.300.100.200` Drill into a production order variance — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Review specific costs of a production order in Dynamics 365 Supply Chain Management (70.70.010.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

The process of examining the detailed breakdown of all costs attributed to a particular production order within the Dynamics 365 system. This includes direct material costs, labor, overhead, and any additional expenses captured during the lifecycle of the order. The review typically involves accessing the production order record in Dynamics 365, where users can see actual versus planned costs, analyze variances, and trace cost components back to their sources. This enables organizations to ensure accurate cost allocation, validate profitability, and identify any anomalies or inefficiencies in the production process. The system’s reporting capabilities support both summary and granular views, allowing for targeted investigation into cost drivers and supporting informed decision-making for future orders and process improvements. This topic is in scope for the meeting, as participants discussed their current approach to reviewing production costs and the desire for more automation and visibility in cost tracking. The scope reviewed includes the use of production reports to analyze material, labor, and overhead costs for each shop order, with a focus on comparing actual costs to estimates and identifying significant variances. While the current process relies on spreadsheets and manual review, the team expressed interest in leveraging system capabilities—such as those in Dynamics 365—to streamline cost analysis, improve accuracy, and facilitate more timely decision-making. The discussion highlighted the importance of having detailed cost information available at the production order level to support both operational and financial objectives.

#### Review the specific costs of a production order in Dynamics 365 Supply Chain Management (70.70.010.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

From the All production orders list, open a production order and review its detailed cost breakdown — direct material, labor, overhead, and other applied costs — to understand what a specific order actually cost. Questions to ask include which orders get cost-reviewed and what a reviewer looks for in the breakdown. Listen for indicators such as unexpected material or subcontract costs, orders that ran over estimate, or a need to explain a specific order's margin.

Test cases:

- `70.70.010.400.100.100` Open a production order to review its costs — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.010.400.100.200` Review the cost breakdown for the production order — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### View costing sheet for a production order in Dynamics 365 Supply Chain Management (70.70.010.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production > Costing sheet
- Menu item: $mi=ProdCostingSheet
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Accessing a detailed, system-generated document within Dynamics 365 that itemizes all cost components associated with a specific production order. The costing sheet provides a comprehensive breakdown of direct materials, labor, overhead, and any indirect costs, showing both planned and actual values. It enables users to trace how each cost element contributes to the total production cost, analyze variances, and validate the accuracy of cost allocations. This functionality supports transparency in cost management, facilitates root-cause analysis for discrepancies, and helps ensure that financial reporting and inventory valuation reflect true production economics. The costing sheet is a critical tool for both operational managers and finance teams to monitor efficiency, control expenses, and inform pricing or process improvement decisions. Current practices for reviewing production costs and expressed interest in enhanced system-based visibility and automation. Desire to move from manual, spreadsheet-based cost tracking to more robust, integrated reporting—such as that provided by a costing sheet in Dynamics 365. The team emphasized the need for detailed, order-level cost breakdowns to support variance analysis, profitability tracking, and timely decision-making. While the current process does not yet fully utilize costing sheets within Dynamics 365, the group identified this capability as a valuable enhancement for improving cost control and operational transparency.

#### View the costing sheet for a production order in Dynamics 365 Supply Chain Management (70.70.010.500.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production > Costing sheet
- Menu item: $mi=ProdCostingSheet
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

Open the costing sheet for a production order to review the system-generated, itemized breakdown of cost components and how overhead surcharges are applied. Questions to ask include how overhead is structured and which cost groups the business reports on. Listen for indicators such as multi-level overhead surcharges, cost-group-based reporting, or a need to explain applied indirect costs on an order.

Test cases:

- `70.70.010.500.100.100` Open the costing sheet for a production order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.010.500.100.200` Review overhead surcharges on the costing sheet — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

## Analyze production quality results (70.70.020.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.2.5 Monitor and optimize production process
- Functional area: Business process catalog > Plan to produce

### Identify material trends in Dynamics 365 Supply Chain Management (70.70.020.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production reports > Material consumption
- Menu item: $mi=ProdMaterialTrends
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Identify material consumption trends in Dynamics 365 Supply Chain Management (70.70.020.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production reports > Material consumption
- Menu item: $mi=ProdMaterialTrends
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Open the material consumption inquiry/report and review how material usage trends over time so planners can spot changes in consumption or yield. Questions to ask include which materials the business watches most closely and what a concerning trend looks like. Listen for indicators such as rising scrap, drifting yields, or substitution of components that shift consumption patterns.

Test cases:

- `70.70.020.100.100.100` Open the material consumption trend report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.020.100.100.200` Filter the material trend to a period and item — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Identify operation trends in Dynamics 365 Supply Chain Management (70.70.020.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production reports > Operations
- Menu item: $mi=ProdOperationTrends
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Identify production operation trends in Dynamics 365 Supply Chain Management (70.70.020.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production reports > Operations
- Menu item: $mi=ProdOperationTrends
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Open the operations inquiry/report and review how operation times and throughput trend over time so the plant can find operations that are drifting. Questions to ask include which operations are watched for performance and how efficiency is judged. Listen for indicators such as growing run times, recurring setup overruns, or a bottleneck operation that consistently underperforms.

Test cases:

- `70.70.020.200.100.100` Open the operation trend report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.020.200.100.200` Filter the operation trend to a period and resource — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Review batch production record inquiry and report in Dynamics 365 Supply Chain Management (70.70.020.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Batch production records
- Menu item: $mi=QMSBatchProdRecord
- Functional area: Functional areas > Operations > Production > Manufacturing quality

#### Review the batch production record inquiry and report in Dynamics 365 Supply Chain Management (70.70.020.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Batch production records
- Menu item: $mi=QMSBatchProdRecord
- Functional area: Functional areas > Operations > Production > Manufacturing quality

Open the batch production record inquiry to review the compiled record for a completed batch order — steps, consumption, and results — and generate the report for review or archival. Questions to ask include which batches require a formal record and who reviews or approves it. Listen for indicators such as regulated or GMP processes, electronic batch record needs, or audit requirements that drive how the record is reviewed.

Test cases:

- `70.70.020.300.100.100` Open the batch production record inquiry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.020.300.100.200` Review the batch production record for a batch order — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

## Trace manufactured goods (70.70.030.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.2.5 Monitor and optimize production process
- Functional area: Business process catalog > Plan to produce

### Perform a backward trace in Dynamics 365 Supply Chain Management (70.70.030.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Perform a backward trace of production materials in Dynamics 365 Supply Chain Management (70.70.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Item tracing page (caption "Item tracing"), select New trace and set the direction to backward (where-used) from a finished batch to render a genealogy tree of the source materials and lots that went into it; the Trace tab shows the tree while the On-hand inventory, Batch, and Production tabs detail each node. Questions to ask include what triggers a backward trace and how far upstream it must reach. Listen for indicators such as supplier recalls, quality investigations, or the need to identify affected raw-material lots.

Test cases:

- `70.70.030.100.100.100` Start a backward item trace — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.030.100.100.200` Trace a finished batch upstream — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Perform a forward trace in Dynamics 365 Supply Chain Management (70.70.030.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Perform a forward trace of production materials in Dynamics 365 Supply Chain Management (70.70.030.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Item tracing page, select New trace and set the direction to forward (where-consumed) from a raw-material lot to render a genealogy tree of every finished batch and shipment it reached; the Trace tab shows the tree while the Production and On-hand inventory tabs detail where the input ended up. Questions to ask include what prompts a forward trace and which downstream outputs matter. Listen for indicators such as an incoming-material quality issue, containment or recall scoping, or customer-shipment exposure that must be identified quickly.

Test cases:

- `70.70.030.200.100.100` Start a forward item trace — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.030.200.100.200` Trace a material lot downstream — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Trace a specific batch or serial number in Dynamics 365 Supply Chain Management (70.70.030.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Trace a specific batch or serial number in Dynamics 365 Supply Chain Management (70.70.030.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Item tracing page, select New trace and start from a specific batch or serial number to render its full genealogy in both directions; the Batch tab identifies the batch/serial node and the Trace tab shows the tree. Questions to ask include which identifiers the business traces by and how complete the genealogy needs to be. Listen for indicators such as serial-controlled finished goods, batch-controlled ingredients, or mixed control that determines how a trace is initiated.

Test cases:

- `70.70.030.300.100.100` Start a batch or serial trace — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.030.300.100.200` Review the genealogy in both directions — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Trace items through production and sales in Dynamics 365 Supply Chain Management (70.70.030.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Trace items through production and sales in Dynamics 365 Supply Chain Management (70.70.030.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Item tracing page, select New trace and follow an item from raw material through production and out to sales so the business can follow a lot end to end; the Production tab shows the production nodes in the genealogy tree while the trace extends downstream to shipments. Questions to ask include how far the trace must extend and which stages matter to the investigation. Listen for indicators such as customer-facing recalls, warranty or complaint investigations, or a need to prove chain of custody from receipt to sale.

Test cases:

- `70.70.030.400.100.100` Start an end-to-end item trace — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.030.400.100.200` Trace the item across production and sales — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Trace on hand inventory from production in Dynamics 365 Supply Chain Management (70.70.030.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Trace on-hand inventory originating from production in Dynamics 365 Supply Chain Management (70.70.030.500.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Inventory management
- Products: Supply Chain Management
- Menu path: Inventory management > Inquiries and reports > Tracing > Item tracing
- Menu item: $mi=InventTrackingDimTracing
- Functional area: Functional areas > Operations > Production > Manufacturing

On the Item tracing page, select New trace and use the On-hand inventory tab of the genealogy tree to see the current on-hand inventory that originated from production and which lots or batches it belongs to. Questions to ask include why on-hand origin matters and how the result is used. Listen for indicators such as quarantine or hold decisions, quality containment of specific lots, or a need to locate remaining stock from a suspect batch.

Test cases:

- `70.70.030.500.100.100` Start a trace to review on-hand origin — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.030.500.100.200` Review on-hand inventory for the batch — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

## Identify continuous improvement opportunities (70.70.040.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 4.3.2.5 Monitor and optimize production process
- Functional area: Business process catalog > Plan to produce

The ongoing process of evaluating current production strategies, workflows, and resource utilization to uncover areas where efficiency, cost control, quality, or productivity can be enhanced. This involves analyzing existing operations, soliciting feedback from stakeholders, reviewing production reports, and benchmarking against best practices to pinpoint inefficiencies, bottlenecks, or outdated procedures. The goal is to implement changes that drive measurable improvements in operational performance, reduce manual data entry, increase automation, and ensure the organization does not regress in its capabilities.

### Use the Production performance report to analyze and improve production in Dynamics 365 Supply Chain Management (70.70.040.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production performance
- Menu item: $mi=ProductionPerformancePowerBI
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Use the Production performance report to analyze and improve production in Dynamics 365 Supply Chain Management (70.70.040.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Production performance
- Menu item: $mi=ProductionPerformancePowerBI
- Functional area: Functional areas > Operations > Production > Manufacturing

Open the Production performance Power BI report and review KPIs such as throughput, cycle time, and yield to find opportunities to improve production. Questions to ask include which KPIs leadership tracks and what target ranges define good performance. Listen for indicators such as declining yield, cycle-time drift, or throughput below target that focus where improvement effort goes.

Test cases:

- `70.70.040.100.100.100` Open the Production performance report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.040.100.100.200` Filter the performance report to a site and period — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

### Analyze production floor execution data to improve production in Dynamics 365 Supply Chain Management (70.70.040.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production floor execution
- Menu item: $mi=ProdFloorExecution
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Analyze production floor execution data to improve production in Dynamics 365 Supply Chain Management (70.70.040.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Production control
- Products: Supply Chain Management
- Menu path: Production control > Inquiries and reports > Production floor execution
- Menu item: $mi=ProdFloorExecution
- Functional area: Functional areas > Operations > Production > Manufacturing

Open the production floor execution analytics and review captured shop-floor execution data — registrations, downtime, and throughput — to identify improvement opportunities. Questions to ask include what the floor data is expected to reveal and which execution metrics drive action. Listen for indicators such as frequent downtime on a line, gaps between reported and actual output, or delays between operations that point to floor-level improvements.

Test cases:

- `70.70.040.200.100.100` Open the production floor execution analytics — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.040.200.100.200` Filter floor execution data to a resource and period — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.

## Report on production sustainability metrics (70.70.050.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft Cloud for Sustainability
- APQC: 4.3.2.6 Assess production performance
- Functional area: Business process catalog > Plan to produce

### Report on production sustainability measures using Microsoft Cloud for Sustainability (70.70.050.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Sustainability management
- Products: Microsoft Cloud for Sustainability
- Menu path: Sustainability management > Analytics > Production sustainability measures
- Menu item: $mi=SustainabilityMetrics
- Functional area: Functional areas > Operations > Production > Manufacturing

#### Report on production sustainability measures using Microsoft Cloud for Sustainability (70.70.050.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sustainability management
- Products: Supply Chain Management
- Menu path: Sustainability management > Analytics > Production sustainability measures
- Menu item: $mi=SustainabilityMetrics
- Functional area: Functional areas > Operations > Production > Manufacturing

Open the sustainability reporting analytics and review production-related sustainability measures — such as emissions or energy intensity by production activity — to support environmental reporting. Questions to ask include which sustainability measures the organization is required to report and how production activity maps to them. Listen for indicators such as emissions-reporting obligations, energy-intensity targets, or a need to attribute impact to specific production processes.

Test cases:

- `70.70.050.100.100.100` Open the production sustainability report — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `70.70.050.100.100.200` Filter the sustainability report to a site and period — Test type: Read/Filter. Starts from the Dynamics 365 home page; each step is one click.
