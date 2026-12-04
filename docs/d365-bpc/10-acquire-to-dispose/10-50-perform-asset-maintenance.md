# Perform asset maintenance (10.50.000.000)

End-to-end process: **Acquire to dispose** (10.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.3 Maintain assets
- Functional area: Business process catalog > Acquire to dispose
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/acquire-to-dispose-maintain-repair-internal-asset

In many organizations, the terms maintenance and repair are used interchangeably. However, they might refer to different areas in the asset management process. Maintenance includes activities that can be scheduled and/or performed at a specific time to help prevent assets from breaking down and increase their life. Repairs help restore the functionality of assets when they are damaged or inoperable from a process standpoint.

There are three main types of maintenance tasks:

- Reactive: Reactive maintenance involves repairing an asset that has broken down or experienced a failure, typically one that isn't critical for business. If the maintenance strategy isn't effectively planned for the appropriate assets, reactive maintenance can lead to unexpected downtime and higher costs.
- Preventive: Preventive maintenance involves performing periodic planned tasks to review the state of an asset and apply corrective procedures to help prevent it from failing. These tasks can help extend the life of the asset and can also help the organization avoid unplanned repair and restoration costs.

- Predictive: Predictive maintenance involves using signals from machines and equipment on the production floor to sense deviations or irregularities in day-to-day operations. By using sensor intelligence mechanisms and/or smart technology, the organization can predict failures or outages before they occur. This proactive approach helps ensure that maintenance can be performed in a timely manner to mitigate potential delays.

If parts are beyond repair, it might be better to replace the asset than repair it. In this way, the daily operations continue to run at maximum efficiency.

Most tangible assets, such as vehicles, machines, and production equipment, go through a maintenance and repair journey. However, intangible assets, such as software, brands, intellectual property (IP), patents, and so on, might also require maintenance and repair. Investment in intangible assets is expensed instead of capitalized.

The owner of an asset can lease it to another party for money or another factor. Maintenance and repair of leased assets might depend on the agreement between the lessor and the lessee, based on whether the lease is a capital lease or an operating lease.


## Budget asset maintenance (10.50.010.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- APQC: 10.3.1 Plan asset maintenance
- Functional area: Business process catalog > Acquire to dispose

### Budget assets in the asset management module in Dynamics 365 Supply Chain Management (10.50.010.010)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Projects > Work order project setup
- Menu item: $mi=EntAssetWorkOrderProjectSetup
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

This process enables organizations to plan and allocate budgets for asset maintenance directly within the Asset Management module of Dynamics 365 Supply Chain Management. Users can define budget amounts for individual assets or asset types, link budgets to maintenance plans, and monitor actual versus planned expenditures. The module supports integration with maintenance forecasting, work order planning, and cost tracking, providing visibility into maintenance spending and supporting proactive asset lifecycle management.

#### Budget asset maintenance costs through a work order project in Dynamics 365 Supply Chain Management (10.50.010.010.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Projects > Work order project setup
- Menu item: $mi=EntAssetWorkOrderProjectSetup
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the Work order project setup page, link a work order type (optionally scoped to a functional location, asset type, or asset) to a Project ID so that maintenance work orders post costs to that project. Project forecasts on the linked project then provide the budget for maintenance labour, expenses, and items.

Test cases:

- `10.50.010.010.100.100` Link a work order type to a budget project — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.010.010.100.200` View a work order project budget mapping — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain work order project setup in Dynamics 365 Supply Chain Management (10.50.010.010.510)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Project setup
- Menu item: EntAssetWorkOrderProjectSetup
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Create, review, update, or remove work order project setup setup using the captured Work order project setup page. Work order project setup defines how Asset management work order jobs are associated with projects for cost tracking and, where applicable, customer billing. It supports internal maintenance, service-management, and investment work by ensuring that every work order job can resolve to an appropriate project relationship.

Before configuration, establish the required projects and project categories, determine which combinations of work order attributes should select each project, and agree the precedence from specific to general setup. Coordinate the design with Project management and accounting, maintenance operations, and finance so project stages, posting behavior, funding purpose, and billing expectations are aligned.

The setup is consumed when work order jobs are created and processed, allowing labor, items, expenses, and other maintenance costs to be tracked on the selected project and supporting customer billing for chargeable maintenance where configured. Validate with representative internal, service, and investment work orders and confirm that each job resolves to the intended project and posts costs correctly. Review the rules when project structures, work order types, asset organization, billing models, or accounting policies change.

Test cases:

- `10.50.010.010.510.100` Update work order project setup — Perform the profile-supported operation **Update work order project setup** on the cached Work order project setup page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.010.010.510.200` View work order project setup — Perform the profile-supported operation **View work order project setup** on the cached Work order project setup page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.010.010.510.300` Add — Perform the profile-supported operation **Add** on the cached Work order project setup page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.010.010.510.400` Remove — Perform the profile-supported operation **Remove** on the cached Work order project setup page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.010.010.510.500` Edit — Perform the profile-supported operation **Edit** on the cached Work order project setup page. Stay within captured controls and stop at uninspected dialog boundaries.

### Use budget register entries to budget asset maintenance in Dynamics 365 Finance (10.50.010.020)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Budget register entries in Dynamics 365 Finance allow users to record, adjust, and track budgeted amounts for asset maintenance at various organizational levels. Users can allocate budgets to cost centers, departments, or projects, and monitor budget consumption through integration with actual maintenance expenses. The system supports workflow approvals, budget control, and reporting, ensuring compliance with financial policies and enabling effective cost management.

### Use Business Performance Planning to budget asset maintenance in Dynamics 365 Finance (10.50.010.030)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

Business Performance Planning in Dynamics 365 Finance provides advanced budgeting, forecasting, and analysis tools for asset maintenance. Users can develop multi-year maintenance budgets, perform scenario analysis, and align maintenance spending with organizational goals. The platform supports collaboration across departments, integrates with operational and financial data, and delivers insights through dashboards and analytics.

## Forecast maintenance (10.50.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- APQC: 10.3.1 Plan asset maintenance
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps enables users to forecast maintenance needs based on asset usage, historical data, and predictive analytics. Maintenance forecasts help plan resource allocation, budget for repairs, and optimize asset uptime, leveraging system-generated insights and historical trends.

### Create Maintenance request in Dynamics 365 Supply Chain Management (10.50.020.001)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Maintenance requests > All maintenance requests
- Menu item: $mi=EntAssetWorkRequestListPage
- Functional area: Functional areas > Operations > Production > Maintenance

End users will create maintenance requests for repair of maintained assets due to repair needed, safety concerns, or equipment issues such as a machine that is down and not operating.  It will give the operators or the entry user the ability to describe the issue occurring, select the asset, and give it a level of importance when submitting a request.  These maintenance requests will then be reviewed by asset maintenance team and distributed to maintenance workers for repair.

#### Create a maintenance request for a maintained asset in Dynamics 365 Supply Chain Management (10.50.020.001.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Maintenance requests > All maintenance requests
- Menu item: $mi=EntAssetWorkRequestListPage
- Functional area: Functional areas > Operations > Production > Maintenance

On the All maintenance requests page, create a maintenance request that records a repair, safety, or condition concern raised against a maintained asset. Each request carries a required maintenance request type (the classifier configured on the Maintenance request types page) plus the functional location or asset.

Test cases:

- `10.50.020.001.100.100` Create a maintenance request — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.001.100.200` View a maintenance request — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain maintenance request type in Dynamics 365 Supply Chain Management (10.50.020.001.510)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance requests > Maintenance request types
- Menu item: EntAssetRequestType
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove maintenance request type setup using the captured Maintenance request types page. Maintenance request types classify incoming maintenance needs and determine the lifecycle model used to manage them. They help organizations distinguish categories such as preventive, corrective, or repair requests and can connect a request category with the work order type used when the request becomes planned maintenance work.

Create a clear request type and name, select the appropriate maintenance request lifecycle model, and define the related work order type where the implementation uses conversion. Maintenance intake, planning, and operations owners should agree category boundaries, status flow, and conversion behavior. Avoid overlapping request types that users cannot distinguish, and establish the lifecycle models and work order types before finalizing the design.

Request types are selected when maintenance requests are created and influence how those requests progress and how resulting work is categorized. Validate the setup by creating representative requests for each type, moving them through their lifecycle, and converting applicable requests to work orders to confirm the expected work order type. Review the configuration when service channels, triage policies, maintenance strategies, or work-order classifications change; changes can affect active request handling and operational reporting.

Test cases:

- `10.50.020.001.510.100` Create maintenance request type — Perform the profile-supported operation **Create maintenance request type** on the cached Maintenance request types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.001.510.200` Update maintenance request type — Perform the profile-supported operation **Update maintenance request type** on the cached Maintenance request types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.001.510.300` View maintenance request type — Perform the profile-supported operation **View maintenance request type** on the cached Maintenance request types page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.001.510.400` Delete maintenance request type — Perform the profile-supported operation **Delete maintenance request type** on the cached Maintenance request types page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and configure maintenance request lifecycle state in Dynamics 365 Finance (10.50.020.001.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance requests > Lifecycle states
- Menu item: EntAssetRequestLifecycleState
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Maintenance request lifecycle states surface to create and configure maintenance request lifecycle state in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.50.020.001.810.100` Create maintenance request lifecycle state — Prerequisite: open the cached Maintenance request lifecycle states page and perform one profile-supported objective: Create maintenance request lifecycle state. Do not infer continuation beyond captured controls.
- `10.50.020.001.810.200` View maintenance request lifecycle state — Prerequisite: open the cached Maintenance request lifecycle states page and perform one profile-supported objective: View maintenance request lifecycle state. Do not infer continuation beyond captured controls.
- `10.50.020.001.810.300` Delete maintenance request lifecycle state — Prerequisite: open the cached Maintenance request lifecycle states page and perform one profile-supported objective: Delete maintenance request lifecycle state. Do not infer continuation beyond captured controls.

### Define a preventative maintenance plan in Dynamics 365 Supply Chain Management (10.50.020.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance plan > Maintenance plans
- Menu item: $mi=EntAssetMaintenancePlan
- Functional area: Functional areas > Operations > Production > Maintenance

A maintenance plan defines when a pre-planned preventive maintenance job is to be carried out on an asset, based upon a measure of time or a counter.  This plan can be setup for assets, asset types, functional locations or functional location types. These plans will be referenced for when creating work against assets for planned maintenance, including defined criteria such as spare parts to use, checklists, worker resources to perform the maintenance, and estimate in hours for completion.

#### Define a preventive maintenance plan in Dynamics 365 Supply Chain Management (10.50.020.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance plan > Maintenance plans
- Menu item: $mi=EntAssetMaintenancePlan
- Functional area: Functional areas > Operations > Production > Maintenance

On the Maintenance plans page, create a preventive maintenance plan that schedules pre-planned jobs on assets by time or counter interval. Plan lines define the maintenance job types and intervals that generate maintenance requests, and the plan is scoped to assets, asset types, or functional locations.

Test cases:

- `10.50.020.100.100.100` Create a maintenance plan — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.100.100.200` Add a time-based plan line — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.100.100.300` Scope the plan to assets or asset types — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure maintenance worker group in Dynamics 365 Finance (10.50.020.100.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Maintenance worker groups
- Menu item: EntAssetWorkerGroup
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Maintenance worker groups surface to create and configure maintenance worker group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.50.020.100.810.100` Create maintenance worker group — Prerequisite: open the cached Maintenance worker groups page and perform one profile-supported objective: Create maintenance worker group. Do not infer continuation beyond captured controls.
- `10.50.020.100.810.200` Copy from resource group — Prerequisite: open the cached Maintenance worker groups page and perform one profile-supported objective: Copy from resource group. Do not infer continuation beyond captured controls.
- `10.50.020.100.810.300` Add — Prerequisite: open the cached Maintenance worker groups page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `10.50.020.100.810.400` Remove — Prerequisite: open the cached Maintenance worker groups page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `10.50.020.100.810.500` Edit — Prerequisite: open the cached Maintenance worker groups page and perform one profile-supported objective: Edit. Do not infer continuation beyond captured controls.

#### Create and configure preferred maintenance worker in Dynamics 365 Finance (10.50.020.100.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Workers > Preferred maintenance workers
- Menu item: EntAssetWorkerPreferred
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Preferred maintenance workers surface to create and configure preferred maintenance worker in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.50.020.100.820.100` Create preferred maintenance worker — Prerequisite: open the cached Preferred maintenance workers page and perform one profile-supported objective: Create preferred maintenance worker. Do not infer continuation beyond captured controls.
- `10.50.020.100.820.200` View preferred maintenance worker — Prerequisite: open the cached Preferred maintenance workers page and perform one profile-supported objective: View preferred maintenance worker. Do not infer continuation beyond captured controls.
- `10.50.020.100.820.300` Delete preferred maintenance worker — Prerequisite: open the cached Preferred maintenance workers page and perform one profile-supported objective: Delete preferred maintenance worker. Do not infer continuation beyond captured controls.

### Define Asset Maintenance rounds in Dynamics 365 Supply Chain Management (10.50.020.105)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance plan > Maintenance rounds
- Menu item: $mi=EntAssetRoundTable
- Functional area: Functional areas > Operations > Production > Maintenance

Rounds will be created to allow similar jobs to be completed at regular intervals, on same types of equipment.  These jobs can be safety inspections, lubrication jobs, or counter reading for assets, that cover a wide area of assets or locations.  Once created, the system will schedule and create work on a repeated basis, for the rounds to be completed, at the intervals specified.

#### Define asset maintenance rounds in Dynamics 365 Supply Chain Management (10.50.020.105.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Maintenance plan > Maintenance rounds
- Menu item: $mi=EntAssetRoundTable
- Functional area: Functional areas > Operations > Production > Maintenance

On the Maintenance rounds page, create a maintenance round that groups similar jobs to be performed at regular intervals across the same type of equipment. The round header carries a required round ID and start date; asset lines and functional location lines list the assets covered, and pools group them.

Test cases:

- `10.50.020.105.100.100` Create a maintenance round — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.105.100.200` Add asset lines to the round — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.105.100.300` View a maintenance round — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain maintenance round in Dynamics 365 Supply Chain Management (10.50.020.105.510)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Preventive maintenance > Maintenance rounds
- Menu item: EntAssetRoundTable
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove maintenance round setup using the captured Maintenance rounds page. Maintenance rounds group recurring maintenance work for multiple assets or functional locations that should be performed together, such as lubrication or safety-inspection routes. They coordinate a common start date, expected completion window, service level, and work-order behavior for related maintenance stops.

Create a round and name, establish its start date and active status, and define expected completion in days and hours. Select the work order type, service level, and automatic creation behavior where applicable, then add asset lines, functional location lines, and pools that make up the route. Maintenance planning and operations owners should agree route scope, ownership, timing, and workload before activation.

Scheduled rounds produce maintenance schedule records for the included work and can create work orders according to the configured policy. Validate the round by scheduling a representative route and confirming that every intended asset or location appears, completion expectations are correct, and resulting work uses the expected service level and work order type. Review rounds when plant layout, route ownership, asset population, frequency, or service commitments change; stale membership can omit required work or create unnecessary maintenance activity.

Test cases:

- `10.50.020.105.510.100` Create maintenance round — Perform the profile-supported operation **Create maintenance round** on the cached Maintenance rounds page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.105.510.200` Update maintenance round — Perform the profile-supported operation **Update maintenance round** on the cached Maintenance rounds page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.105.510.300` View maintenance round — Perform the profile-supported operation **View maintenance round** on the cached Maintenance rounds page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.105.510.400` Delete maintenance round — Perform the profile-supported operation **Delete maintenance round** on the cached Maintenance rounds page. Stay within captured controls and stop at uninspected dialog boundaries.

### Forecast hours expenses and items for work orders in Dynamics 365 Supply Chain Management (10.50.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job types
- Menu item: $mi=EntAssetJobType
- Functional area: Functional areas > Operations > Production > Maintenance

After planned maintenance records are created by the team, work order generation process will create work records for when the planned maintenance will occur, including any tools, parts, and checklists needed to perform the planned maintenance.  This process will create a batch job to run periodically and create the work automatically. Note:  Changed Microsoft name from "Plan maintenance" to "Generate preventive maintenance work orders."

#### Forecast hours, expenses, and items on maintenance job types for work orders in Dynamics 365 Supply Chain Management (10.50.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job types
- Menu item: $mi=EntAssetJobType
- Functional area: Functional areas > Operations > Production > Maintenance

On the Maintenance job types page, define the default forecast (estimated hours, expenses, and item consumption) that a maintenance job type contributes to a work order. When work orders are generated for the job type, these forecasts seed the planned labour, cost, and material for the work.

Test cases:

- `10.50.020.200.100.100` Create a maintenance job type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.200.100.200` Set default forecast values via job type defaults — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.200.100.300` View a maintenance job type — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain maintenance job type default in Dynamics 365 Supply Chain Management (10.50.020.200.510)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job type defaults
- Menu item: EntAssetJobTypeDefault
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove maintenance job type default setup using the captured Maintenance job type defaults page. Maintenance job type defaults define the standard work content and expected resource requirements for combinations of maintenance job type, variant, trade, location, asset type, manufacturer, model, or asset. They let planners reuse consistent forecasts, checklists, tools, and work descriptions while still applying the most appropriate default for a specific equipment context.

Design the matching hierarchy carefully, beginning with maintenance job types and adding variants, trades, asset classifications, and equipment identities only where they materially change the work. For each default, maintain forecasted hours, items, expenses, fees, required checks, tools, and work description as applicable. Use the usage view and copy function to govern reuse and avoid competing defaults whose selection criteria overlap.

The defaults are consumed when maintenance work is planned for the matching asset and job combination. Validate with representative assets at both general and specific levels, confirming that the intended forecast, checklist, tools, and description are selected. Review defaults when maintenance methods, labor standards, parts, costs, safety checks, or equipment models change. Regression testing should cover all affected combinations because an overly broad or conflicting default can change planned work across many work orders.

Test cases:

- `10.50.020.200.510.100` Create maintenance job type default — Perform the profile-supported operation **Create maintenance job type default** on the cached Maintenance job type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.510.200` Update maintenance job type default — Perform the profile-supported operation **Update maintenance job type default** on the cached Maintenance job type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.510.300` View maintenance job type default — Perform the profile-supported operation **View maintenance job type default** on the cached Maintenance job type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.510.400` Forecast — Perform the profile-supported operation **Forecast** on the cached Maintenance job type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.510.500` Maintenance checklist — Perform the profile-supported operation **Maintenance checklist** on the cached Maintenance job type defaults page. Stay within captured controls and stop at uninspected dialog boundaries.

#### Create and maintain maintenance job type variant in Dynamics 365 Supply Chain Management (10.50.020.200.520)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job type variants
- Menu item: EntAssetJobVariant
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove maintenance job type variant setup using the captured Maintenance job type variants page. Maintenance job type variants define reusable variations of a maintenance job type, such as different sizes, frequencies, or equipment configurations. They let one job type represent a common maintenance purpose while preserving the distinctions that affect how the work is planned or performed.

Create a unique variant identifier and description, then associate it with the maintenance job types for which it is valid. Maintenance engineering and planning owners should agree when a difference warrants a variant rather than a separate job type. Keep variant names consistent across related job types and avoid overlapping variations that make selection ambiguous. Variants can be added to or removed from job types as the maintenance design evolves.

Variants are consumed in maintenance job type defaults and during work-order job selection, where they help identify the appropriate version of the work. Validate the setup by associating representative variants with job types and confirming that only relevant combinations are available in downstream maintenance planning. Review variants when maintenance intervals, equipment configurations, or work standards change. Before deleting or repurposing a variant, assess job defaults and historical work that use it.

Test cases:

- `10.50.020.200.520.100` Create maintenance job type variant — Perform the profile-supported operation **Create maintenance job type variant** on the cached Maintenance job type variants page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.520.200` Update maintenance job type variant — Perform the profile-supported operation **Update maintenance job type variant** on the cached Maintenance job type variants page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.520.300` View maintenance job type variant — Perform the profile-supported operation **View maintenance job type variant** on the cached Maintenance job type variants page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.520.400` Add — Perform the profile-supported operation **Add** on the cached Maintenance job type variants page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.020.200.520.500` Remove — Perform the profile-supported operation **Remove** on the cached Maintenance job type variants page. Stay within captured controls and stop at uninspected dialog boundaries.

### Generate maintenance request work orders in Dynamics 365 Supply Chain Management (10.50.020.205)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Maintenance requests > All maintenance requests
- Menu item: $mi=EntAssetWorkRequestListPage
- Functional area: Functional areas > Operations > Production > Maintenance

After Maintenance requests are reviewed by the team, and it is determined that work orders should be created due to logging time, parts, or completing checklist work, the asset team will create a work order to allow the posting of the time and parts against the asset.  This will also allow the team to assign and schedule when the work order will be carried out by the tradesman (technician, mechanic), and will be visible to them on their open work lists.

#### Generate work orders from approved maintenance requests in Dynamics 365 Supply Chain Management (10.50.020.205.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Maintenance requests > All maintenance requests
- Menu item: $mi=EntAssetWorkRequestListPage
- Functional area: Functional areas > Operations > Production > Maintenance

On the All maintenance requests page, review approved maintenance requests and generate work orders from them so the maintenance work can be scheduled and executed. The maintenance request type governs how the request is classified before a work order is created.

Test cases:

- `10.50.020.205.100.100` Generate a work order from a maintenance request — Test type: Convert. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.205.100.200` View the generated work order link — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Create maintenance jobs with forecasts in Dynamics 365 Supply Chain Management (10.50.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job types
- Menu item: $mi=EntAssetJobType
- Functional area: Functional areas > Operations > Production > Maintenance

This process enables users to create maintenance jobs with associated forecasts for labor, costs, and materials. The system supports job scheduling, resource allocation, and tracking of forecasted versus actual performance, helping optimize maintenance operations and control costs.

#### Create maintenance jobs with labour, cost, and item forecasts in Dynamics 365 Supply Chain Management (10.50.020.300.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Jobs > Maintenance job types
- Menu item: $mi=EntAssetJobType
- Functional area: Functional areas > Operations > Production > Maintenance

On the Maintenance job types page, create the maintenance jobs (job types and variants) and attach forecasts for labour hours, costs, and materials so that generated work orders inherit a complete estimate of the work.

Test cases:

- `10.50.020.300.100.100` Create a maintenance job type with a variant — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.300.100.200` Attach a forecast to the job — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.020.300.100.300` View a maintenance job and its forecast — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use project forecasts with work orders in Dynamics 365 Project Operations (10.50.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Project delivery > Project delivery

Project Operations in Dynamics 365 allows users to link maintenance work orders to project forecasts, integrating maintenance activities with broader project planning and financial management. Users can forecast costs, resources, and timelines for maintenance within project budgets and schedules.

## Schedule maintenance jobs (10.50.030.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 10.3.1.7 Create work plans
- Functional area: Business process catalog > Acquire to dispose

Users can schedule maintenance jobs for assets, assigning technicians, resources, and time slots. The system supports automated scheduling based on maintenance plans, asset conditions, and resource availability, with notifications and work order management.

### Schedule maintenance manually in Dynamics 365 Supply Chain Management (10.50.030.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Periodic > Maintenance plan > Scheduled execution
- Menu item: $mi=EntAssetScheduledExecution
- Functional area: Functional areas > Operations > Production > Maintenance

Maintenance can be scheduled per maintenance request or per multiple requests to find available time windows and maintenance workers that can perform the maintenance as requested.  The start/end timeframes including the workers can be selected for best fit scheduling scenarios based upon technical ability and overall availability.

#### Schedule asset maintenance manually in Dynamics 365 Supply Chain Management (10.50.030.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Periodic > Maintenance plan > Scheduled execution
- Menu item: $mi=EntAssetScheduledExecution
- Functional area: Functional areas > Operations > Production > Maintenance

On the Scheduled execution page, run the scheduling for maintenance so that work orders and maintenance requests are scheduled into available time windows. Filter by functional location, work order type, asset type, maintenance job type, trade, and service level to control which work is scheduled.

Test cases:

- `10.50.030.100.100.100` Run scheduled execution for selected work — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.030.100.100.200` Review the scheduling result — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Schedule a work order in the mobile device with Dynamics 365 Supply Chain Management (10.50.030.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Periodic > Maintenance plan > Scheduled execution
- Menu item: $mi=EntAssetScheduledExecution
- Functional area: Functional areas > Operations > Production > Maintenance

This process enables field technicians or supervisors to schedule work orders directly from a mobile device using Dynamics 365 Supply Chain Management’s mobile capabilities. Users can view asset details, select maintenance tasks, assign themselves or others, and set scheduling parameters while on-site. The mobile interface supports real-time updates, resource allocation, and immediate work order creation, improving responsiveness and operational efficiency.

#### Schedule a work order from the mobile device in Dynamics 365 Supply Chain Management (10.50.030.150.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Periodic > Maintenance plan > Scheduled execution
- Menu item: $mi=EntAssetScheduledExecution
- Functional area: Functional areas > Operations > Production > Maintenance

Using the Asset management mobile experience, a technician or supervisor reviews assigned work orders and schedules them from a mobile device. The underlying scheduling follows the same Scheduled execution logic as the desktop; the mobile app presents the schedule and lets the user confirm the time window.

Test cases:

- `10.50.030.150.100.100` Schedule a work order from the mobile device — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain scheduled execution in Dynamics 365 Supply Chain Management (10.50.030.150.510)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Work orders > Sheduled execution
- Menu item: EntAssetScheduledExecution
- Functional area: Functional areas > Operations > Production > Maintenance

Create, review, update, or remove scheduled execution setup using the captured Scheduled execution page. Scheduled execution rules define the acceptable completion interval used when maintenance work is dispatched and planned. They give planners flexibility to express that a job should be completed within a day, week, or other operating window, enabling available workers to take nearby eligible work while still respecting maintenance commitments.

Configure service levels first, then determine how broadly each scheduled-execution line should apply. Rules can be general or narrowed by maintenance context such as work order type, asset type, or maintenance job type. Agree the ordering and specificity of rules so the intended interval is selected consistently and so narrowly targeted requirements do not conflict with broader defaults.

The rules are consumed during work order planning, scheduling, and dispatch. Validate with representative combinations of service level and maintenance attributes, confirming that the resulting execution interval supports the intended worker schedule and due-date expectations. Review the setup when service commitments, maintenance strategies, workforce capacity, asset criticality, or planning horizons change. Incorrect or overlapping rules can make urgent work appear flexible or constrain routine work unnecessarily, reducing scheduling efficiency.

Test cases:

- `10.50.030.150.510.100` Create scheduled execution — Perform the profile-supported operation **Create scheduled execution** on the cached Scheduled execution page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.030.150.510.200` Update scheduled execution — Perform the profile-supported operation **Update scheduled execution** on the cached Scheduled execution page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.030.150.510.300` View scheduled execution — Perform the profile-supported operation **View scheduled execution** on the cached Scheduled execution page. Stay within captured controls and stop at uninspected dialog boundaries.
- `10.50.030.150.510.400` Delete scheduled execution — Perform the profile-supported operation **Delete scheduled execution** on the cached Scheduled execution page. Stay within captured controls and stop at uninspected dialog boundaries.

### Use Unified Resource Scheduling to schedule asset maintenance in Dynamics 365 Field Service (10.50.030.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

### Use the mobile device to schedule asset maintenance in Dynamics 365 Field Service (10.50.030.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

### Use IoT signals to automatically schedule asset maintenance in Dynamics 365 Field Service (10.50.030.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

## Perform preventative maintenance (10.50.040.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management; Field Service
- APQC: 10.3.3.1 Perform preventative asset maintenance
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports execution of preventative maintenance tasks according to defined schedules. Users can record completed maintenance, update asset status, and track compliance with maintenance plans. Preventative maintenance helps extend asset life and reduce unplanned downtime.

### Perform preventative maintenance in your own facility using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Using Microsoft Dynamics Asset Management, review and perform work assigned on the functional location and/or assets in your facility.

#### Perform preventive maintenance in your own facility using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned preventive maintenance work in your own facility using Asset maintenance on the desktop. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order.

Test cases:

- `10.50.040.100.100.100` Progress and execute the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.100.100.200` Complete the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.100.100.300` View the preventive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform preventative maintenance in another location using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Using Microsoft Dynamics Asset Management, review and perform work assigned on the functional location and/or assets in another location.

#### Perform preventive maintenance in another location using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned preventive maintenance work at another location using Asset maintenance on the desktop. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order.

Test cases:

- `10.50.040.200.100.100` Progress and execute the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.200.100.200` Complete the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.200.100.300` View the preventive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure service agreement group in Dynamics 365 Finance (10.50.040.200.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Service management
- Products: Supply Chain Management
- Menu path: Service management > Setup > Service agreements > Service agreement groups
- Menu item: SMAAgreementGroup
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Service agreement groups surface to create and configure service agreement group in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.50.040.200.410.100` Create service agreement group — Prerequisite: open the cached Service agreement groups page and perform one profile-supported objective: Create service agreement group. Do not infer continuation beyond captured controls.
- `10.50.040.200.410.200` View service agreement group — Prerequisite: open the cached Service agreement groups page and perform one profile-supported objective: View service agreement group. Do not infer continuation beyond captured controls.
- `10.50.040.200.410.300` Delete service agreement group — Prerequisite: open the cached Service agreement groups page and perform one profile-supported objective: Delete service agreement group. Do not infer continuation beyond captured controls.

#### Create and configure service interval in Dynamics 365 Finance (10.50.040.200.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Service management
- Products: Supply Chain Management
- Menu path: Service management > Setup > Service agreements > Service intervals
- Menu item: SMAAgreementInterval
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Service intervals surface to create and configure service interval in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.50.040.200.420.100` Create service interval — Prerequisite: open the cached Service intervals page and perform one profile-supported objective: Create service interval. Do not infer continuation beyond captured controls.
- `10.50.040.200.420.200` View service interval — Prerequisite: open the cached Service intervals page and perform one profile-supported objective: View service interval. Do not infer continuation beyond captured controls.
- `10.50.040.200.420.300` Delete service interval — Prerequisite: open the cached Service intervals page and perform one profile-supported objective: Delete service interval. Do not infer continuation beyond captured controls.

#### Create and configure time window in Dynamics 365 Finance (10.50.040.200.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Service management
- Products: Supply Chain Management
- Menu path: Service management > Setup > Service agreements > Time window
- Menu item: SMATimeAgreement
- Functional area: Functional areas > Operations > Production > Maintenance

Use the captured Time window surface to create and configure time window in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `10.50.040.200.430.100` Create time window — Prerequisite: open the cached Time window page and perform one profile-supported objective: Create time window. Do not infer continuation beyond captured controls.
- `10.50.040.200.430.200` View time window — Prerequisite: open the cached Time window page and perform one profile-supported objective: View time window. Do not infer continuation beyond captured controls.
- `10.50.040.200.430.300` Delete time window — Prerequisite: open the cached Time window page and perform one profile-supported objective: Delete time window. Do not infer continuation beyond captured controls.

### Perform preventative maintenance in your own facility using the mobile device with Dynamics 365 Supply Chain Management (10.50.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Perform assigned maintenance work using Dynamics 365 Remote Assist on HoloLens 2, Android, or iOS devices.

#### Perform preventive maintenance in your own facility using the mobile device with Dynamics 365 Supply Chain Management (10.50.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned preventive maintenance work in your own facility using the Dynamics 365 mobile / Remote Assist experience. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Mixed-reality instructions are delivered via Dynamics 365 Remote Assist.

Test cases:

- `10.50.040.300.100.100` Progress and execute the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.300.100.200` Complete the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.300.100.300` View the preventive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform preventative maintenance in another location using the mobile device with Dynamics 365 Supply Chain Management (10.50.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Perform assigned maintenance work using remote collaboration and with mixed-reality instructions using HoloLens.

#### Perform preventive maintenance in another location using the mobile device with Dynamics 365 Supply Chain Management (10.50.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned preventive maintenance work at another location using the Dynamics 365 mobile / Remote Assist experience. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Remote collaboration with mixed-reality instructions via Dynamics 365 Remote Assist.

Test cases:

- `10.50.040.400.100.100` Progress and execute the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.400.100.200` Complete the preventive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.040.400.100.300` View the preventive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform preventive maintenance for rental fleet assets in Dynamics 365 Field Service (10.50.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

Perform scheduled preventive maintenance and interval inspections for rental fleet assets.

## Perform corrective maintenance (10.50.042.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management; Field Service
- APQC: 10.3.3.5 Perform unplanned maintenance and repairs
- Functional area: Business process catalog > Acquire to dispose

Users can initiate corrective maintenance for assets when failures or issues are detected. The system supports work order creation, technician assignment, parts requisition, and recording of repair activities. Corrective maintenance is tracked for cost analysis and asset reliability.

### Perform corrective maintenance in your own facility using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.042.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process enables maintenance teams to manage and execute unplanned or corrective maintenance tasks on assets located within the organization’s own facilities. Using Dynamics 365 Supply Chain Management, users can create work orders in response to asset failures or breakdowns, assign resources, track parts and labor, and document the resolution and asset status. The system supports real-time tracking of corrective actions, maintenance history, and compliance with internal procedures.

#### Perform corrective maintenance in your own facility using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.042.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned corrective maintenance work in your own facility using Asset maintenance on the desktop. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Corrective work orders originate from unplanned faults or breakdowns.

Test cases:

- `10.50.042.100.100.100` Progress and execute the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.100.100.200` Complete the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.100.100.300` View the corrective work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform corrective maintenance in another location using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.042.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process supports the management and execution of corrective maintenance on assets at remote or offsite locations. Maintenance teams can generate work orders in Dynamics 365 in response to asset failures, assign field resources, track repair progress, and update asset records. The system enables centralized tracking of offsite corrective actions, resource allocation, and compliance documentation.

#### Perform corrective maintenance in another location using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.042.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned corrective maintenance work at another location using Asset maintenance on the desktop. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Corrective work orders originate from unplanned faults or breakdowns.

Test cases:

- `10.50.042.200.100.100` Progress and execute the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.200.100.200` Complete the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.200.100.300` View the corrective work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform corrective maintenance in your own facility using the mobile device with Dynamics 365 Supply Chain Management (10.50.042.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process allows maintenance technicians to use mobile devices to initiate, execute, and record corrective maintenance tasks on assets within their own facilities. The Dynamics 365 mobile interface provides real-time access to work orders, enables immediate task logging, parts usage, and asset status updates directly from the facility floor, improving responsiveness and data accuracy.

#### Perform corrective maintenance in your own facility using the mobile device with Dynamics 365 Supply Chain Management (10.50.042.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned corrective maintenance work in your own facility using the Dynamics 365 mobile / Remote Assist experience. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Technician records the corrective work from the mobile device.

Test cases:

- `10.50.042.300.100.100` Progress and execute the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.300.100.200` Complete the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.300.100.300` View the corrective work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform corrective maintenance in another location using the mobile device with Dynamics 365 Supply Chain Management (10.50.042.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process enables technicians to perform and record corrective maintenance on assets at remote locations using mobile devices connected to Dynamics 365. The mobile interface allows for real-time work order management, task completion, and asset updates from the field, supporting distributed corrective maintenance operations and compliance tracking.

#### Perform corrective maintenance in another location using the mobile device with Dynamics 365 Supply Chain Management (10.50.042.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned corrective maintenance work at another location using the Dynamics 365 mobile / Remote Assist experience. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Technician records the corrective work from a mobile device at a remote location.

Test cases:

- `10.50.042.400.100.100` Progress and execute the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.400.100.200` Complete the corrective work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.042.400.100.300` View the corrective work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Repair rental fleet assets in Dynamics 365 Field Service (10.50.042.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

Diagnose and perform corrective repairs for rental fleet assets, including repair-versus-disposal evaluation.

### Replace damaged parts on fleet equipment in Dynamics 365 Field Service (10.50.042.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Operations > Production > Maintenance

## Perform predictive maintenance (10.50.044.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management; Field Service
- APQC: 10.3.3.2 Perform routine asset maintenance
- Functional area: Business process catalog > Acquire to dispose

Dynamics 365 finance and operations apps supports predictive maintenance by analyzing asset data, sensor inputs, and historical trends to anticipate failures and schedule maintenance before breakdowns occur. The system integrates with IoT devices and analytics platforms for advanced maintenance planning.

### Perform predictive maintenance in your own facility using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.044.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process uses the predictive maintenance capabilities of Dynamics 365 Supply Chain Management to monitor asset condition and usage data within an organization’s own facility. The system analyzes sensor data, historical maintenance records, and operational parameters to forecast potential failures and automatically generate maintenance work orders before breakdowns occur. Maintenance teams can review, schedule, and execute these predictive work orders, update asset records, and track maintenance effectiveness, all within the Dynamics 365 platform.

#### Perform predictive maintenance in your own facility using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.044.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned predictive maintenance work in your own facility using Asset maintenance on the desktop. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Predictive work orders are triggered from asset condition / IoT sensor signals monitored for the asset.

Test cases:

- `10.50.044.100.100.100` Progress and execute the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.100.100.200` Complete the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.100.100.300` View the predictive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform predictive maintenance in another location using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.044.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process enables organizations to apply predictive maintenance to assets located at remote or offsite locations. Dynamics 365 collects and analyzes remote asset data, forecasts potential failures, and generates predictive maintenance work orders for field teams. Maintenance activities, findings, and asset status updates are tracked centrally, supporting proactive maintenance and compliance for distributed assets.

#### Perform predictive maintenance in another location using Asset maintenance in Dynamics 365 Supply Chain Management (10.50.044.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned predictive maintenance work at another location using Asset maintenance on the desktop. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Predictive work orders are triggered from asset condition / IoT sensor signals for remote assets.

Test cases:

- `10.50.044.200.100.100` Progress and execute the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.200.100.200` Complete the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.200.100.300` View the predictive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform predictive maintenance in your own facility using the mobile device with Dynamics 365 Supply Chain Management (10.50.044.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process enables technicians to perform and record predictive maintenance on assets at remote locations using mobile devices connected to Dynamics 365. The mobile interface allows for real-time work order management, task completion, and asset health updates from the field, supporting proactive maintenance and compliance tracking for distributed assets.

#### Perform predictive maintenance in your own facility using the mobile device with Dynamics 365 Supply Chain Management (10.50.044.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned predictive maintenance work in your own facility using the Dynamics 365 mobile / Remote Assist experience. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Technician records predictive work from the mobile device; triggering uses IoT/condition signals.

Test cases:

- `10.50.044.300.100.100` Progress and execute the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.300.100.200` Complete the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.300.100.300` View the predictive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Perform predictive maintenance in another location using the mobile device with Dynamics 365 Supply Chain Management (10.50.044.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

This process enables technicians to perform and record predictive maintenance on assets at remote locations using mobile devices connected to Dynamics 365. The mobile interface allows for real-time work order management, task completion, and asset health updates from the field, supporting proactive maintenance and compliance tracking for distributed assets.

#### Perform predictive maintenance in another location using the mobile device with Dynamics 365 Supply Chain Management (10.50.044.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Asset management > Common > Work orders > All work orders
- Menu item: $mi=EntAssetWorkOrderTableAll
- Functional area: Functional areas > Operations > Production > Maintenance

Review and perform assigned predictive maintenance work at another location using the Dynamics 365 mobile / Remote Assist experience. The technician progresses the work order through the lifecycle states defined by its Work order type, registers hours and item consumption for the maintenance job, and completes the work order. Technician records predictive work from a mobile device at a remote location; triggering uses IoT/condition signals.

Test cases:

- `10.50.044.400.100.100` Progress and execute the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.400.100.200` Complete the predictive work order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `10.50.044.400.100.300` View the predictive work order — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Trigger rental fleet maintenance from asset counters in Dynamics 365 Field Service (10.50.044.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Asset management
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Maintenance

Use rental fleet meter, usage, or condition counters to identify and initiate predictive maintenance requirements.
