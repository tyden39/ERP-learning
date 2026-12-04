# Conduct sales and operations planning (50.25.000.000)

End-to-end process: **Forecast to plan** (50.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 3.5 Develop and manage sales plans
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps’s “Develop Sales and Marketing Strategy” process area empowers organizations to analyze market trends, segment customers, and plan sales campaigns. The solution integrates sales forecasting, customer relationship management, and marketing analytics, enabling teams to optimize product offerings, pricing, and promotional activities. Forecasting tools help align inventory and supply chain plans with anticipated demand, ensuring sales objectives are supported by operational readiness.


## Plan marketing campaigns (50.25.500.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps enables organizations to plan, execute, and analyze marketing campaigns, integrating customer data, channel performance, and campaign ROI. The system supports campaign scheduling, budget allocation, and performance measurement.

### Forecast impact of a marketing campaign in Dynamics 365 Supply Chain Management (50.25.500.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

## Forecast sales (50.25.600.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management; Microsoft 365 Copilot
- APQC: 3.5.4 Manage sales orders
- Functional area: Business process catalog > Forecast to plan

This process involves estimating future sales revenue based on historical sales data, market trends, and other relevant inputs. It typically includes analyzing past sales performance, considering current market conditions, and projecting future sales figures to inform business decisions. Dynamics 365 Sales Insights empowers sellers by integrating relevant sales intelligence from Dynamics 365, Microsoft Teams, and Microsoft 365 into one platform. This solution uses artificial intelligence to generate automated insights, helping sellers build better customer relationships and win more deals. It includes features like Sales Accelerator and Assistant Studio, which enhance the efficiency of the sales process by providing predictive scoring and relationship insights. Additionally, Dynamics 365 Project Operations offers budget management and time-phased forecasting, which integrates sales, resourcing, project management, and finance teams into a single application.

### Automatically a generate a statistical forecast (50.25.600.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Demand forecasting > Demand forecasting parameters
- Menu item: reqdemPlanForecastParams
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/demand-forecasting-setup; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/remove-historical-outliers-calculating-demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-baseline-forecast

#### Configure demand forecasting parameters to automatically generate a statistical forecast in Dynamics 365 Supply Chain Management (50.25.600.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Demand forecasting > Demand forecasting parameters
- Menu item: reqdemPlanForecastParams
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/demand-forecasting-setup; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/remove-historical-outliers-calculating-demand-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-baseline-forecast

On the Demand forecasting parameters page, configure the settings that back "Automatically a generate a statistical forecast".

Test cases:

- `50.25.600.100.100.200` View a Demand forecasting parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.25.600.100.100.300` Update a Demand forecasting parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Review forecast algorithm default parameters in Dynamics 365 Supply Chain Management (50.25.600.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Demand forecasting > Forecast algorithm default parameters
- Menu item: &mi=Display:ReqDemPlanDefaultAlgorithmParameters
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Review the profile-confirmed forecast algorithm parameter names, descriptions, values, and explanations without changing defaults. During discovery, ask which forecast behavior requires controlled defaults, who approves algorithm changes, and how planners compare results before adoption. Listen for unexplained overrides, inconsistent parameter values, repeated manual tuning, or restore requests that require a captured change-control and post-action verification flow. During discovery, ask how Description, Name, and Value should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Description, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `50.25.600.100.200.100` View forecast algorithm default parameters — Open the profile-confirmed surface and review only the captured fields without changing data.

#### Create and configure forecast plan in Dynamics 365 Supply Chain Management (50.25.600.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Plans > Forecast plans
- Menu item: ReqPlanForecast
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Forecast plans setup surface to configure setup data for Automatically a generate a statistical forecast.

Test cases:

- `50.25.600.100.310.100` Create forecast plan — Validate create forecast plan using the profiled setup surface.
- `50.25.600.100.310.200` View forecast plan — Validate view forecast plan using the profiled setup surface.
- `50.25.600.100.310.300` History — Validate history using the profiled setup surface.
- `50.25.600.100.310.400` Delete forecast plan — Validate delete forecast plan using the profiled setup surface.

#### Create and configure forecast model in Dynamics 365 Supply Chain Management (50.25.600.100.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master Planning > Setup > Demand forecasting > Forecast models
- Menu item: ForecastModel
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Forecast models page to create and configure forecast model in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `50.25.600.100.710.100` Update forecast model — Perform the profile-supported operation: Update forecast model. Use only captured controls for Forecast models.
- `50.25.600.100.710.200` View forecast model — Perform the profile-supported operation: View forecast model. Use only captured controls for Forecast models.

#### Maintain project settings for forecast model in Dynamics 365 Supply Chain Management (50.25.600.100.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master Planning > Setup > Demand forecasting > Forecast models
- Menu item: ForecastModel
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Forecast models page to maintain project settings for forecast model in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `50.25.600.100.720.100` Update forecast model — Perform the profile-supported operation: Update forecast model. Use only captured controls for Forecast models.
- `50.25.600.100.720.200` View forecast model — Perform the profile-supported operation: View forecast model. Use only captured controls for Forecast models.

#### Review customer group in Dynamics 365 Supply Chain Management (50.25.600.100.730)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Forecasting > Manual forecast entry > Customer groups
- Menu item: ForecastCustGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Customer groups page to review customer group in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `50.25.600.100.730.100` View customer group — Perform the profile-supported operation: View customer group. Use only captured controls for Customer groups.
- `50.25.600.100.730.200` Define demand forecast — Perform the profile-supported operation: Define demand forecast. Use only captured controls for Customer groups.

#### Review planned orders for decoupling points in Dynamics 365 Supply Chain Management (50.25.600.100.740)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Master planning > DDMRP > Planned orders for decoupling points
- Menu item: ReqPlannedOrdersForDecouplingPoints
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Planned orders for decoupling points page to review planned orders for decoupling points in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `50.25.600.100.740.100` View planned orders for decoupling points — Perform the profile-supported operation: View planned orders for decoupling points. Use only captured controls for Planned orders for decoupling points.

#### Create and configure planning priority model in Dynamics 365 Supply Chain Management (50.25.600.100.750)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Planning priority models
- Menu item: ReqPlanningPriorityModel
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Planning priority models page to create and configure planning priority model in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `50.25.600.100.750.100` Create planning priority model — Perform the profile-supported operation: Create planning priority model. Use only captured controls for Planning priority models.
- `50.25.600.100.750.200` View planning priority model — Perform the profile-supported operation: View planning priority model. Use only captured controls for Planning priority models.
- `50.25.600.100.750.300` Delete planning priority model — Perform the profile-supported operation: Delete planning priority model. Use only captured controls for Planning priority models.

#### Create and configure continuity plan in Dynamics 365 Supply Chain Management (50.25.600.100.760)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Plans > Continuity plans
- Menu item: MCRReqPlanContinuity
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Continuity plans page to create and configure continuity plan in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `50.25.600.100.760.100` Update continuity plan — Perform the profile-supported operation: Update continuity plan. Use only captured controls for Continuity plans.
- `50.25.600.100.760.200` View continuity plan — Perform the profile-supported operation: View continuity plan. Use only captured controls for Continuity plans.

#### Create and configure sequence in Dynamics 365 Supply Chain Management (50.25.600.100.770)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Sequencing > Sequences
- Menu item: PMFSequenceTable
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Use the captured Sequence page to create and configure sequence in Dynamics 365 Supply Chain Management. Stay within cached profile controls and stop at uninspected boundaries.

Test cases:

- `50.25.600.100.770.100` Create sequence — Perform the profile-supported operation: Create sequence. Use only captured controls for Sequence.
- `50.25.600.100.770.200` View sequence — Perform the profile-supported operation: View sequence. Use only captured controls for Sequence.
- `50.25.600.100.770.300` Sequence group — Perform the profile-supported operation: Sequence group. Use only captured controls for Sequence.
- `50.25.600.100.770.400` Add — Perform the profile-supported operation: Add. Use only captured controls for Sequence.
- `50.25.600.100.770.500` Remove — Perform the profile-supported operation: Remove. Use only captured controls for Sequence.

### Establish intercompany forecast (50.25.600.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Intercompany planning groups
- Menu item: ReqIntercompanyPlanningGroupSetup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/forecast-to-plan-manage-intercompany-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/demand-forecasting-setup; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-baseline-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-intercompany-plan

#### Set up intercompany planning groups to establish an intercompany forecast in Dynamics 365 Supply Chain Management (50.25.600.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Intercompany planning groups
- Menu item: ReqIntercompanyPlanningGroupSetup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/demand-forecasting-setup; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-baseline-forecast; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/tasks/create-intercompany-plan

On the Intercompany planning groups page, configure the settings that back "Establish intercompany forecast".

Test cases:

- `50.25.600.200.100.100` Create a Intercompany planning groups record — Create the intercompany planning group header in the explicitly authorized company using the supported Name and Description inputs. Master plan belongs to a member legal entity, not to the header. Header creation alone does not establish a configured group: member insertion, member-specific plan, scheduling sequence and copy settings require their own supported continuation and readback. Preserve unresolved member-creation bindings; do not substitute planning execution for setup completion.
- `50.25.600.200.100.200` View a Intercompany planning groups record — Read the exact existing intercompany planning group and its specified existing member without modification. Confirm explicit operating company, group Name and member Legal entity separately. Report displayed member Company, Master plan, Scheduling sequence and automatic copy checkbox states; compare only supplied typed expectations. Missing, ambiguous, unavailable or noninterpretable values remain explicit. No member insertion, Save, copy or planning execution is part of this Read.
- `50.25.600.200.100.300` Update a Intercompany planning groups record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `50.25.600.200.100.400` Delete a Intercompany planning groups record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Export historical sales data for external forecasting (50.25.600.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

### Import forecast data from a third party tool (50.25.600.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/forecast-to-plan-multiple-forecasting-sources

### Forecast sales with Microsoft 365 Copilot (50.25.600.500)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://adoption.microsoft.com/scenario-library/finance/intelligent-sales-forecasting/
https://support.microsoft.com/excel/get-direct-answers-to-your-data-analysis-questions

Sales and finance analysts use Microsoft 365 Copilot in Excel to prepare historical sales, pipeline, and market data and ask Copilot to analyze trends and project revenue. Copilot explains the drivers behind the forecast, and analysts adjust assumptions before they share the forecast with stakeholders.

## Forecast demand (50.25.625.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Forecast to plan
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/forecast-to-plan-demand-forecasting-overview

This process focuses on predicting future customer demand for products or services. It involves gathering historical demand data, using statistical models and algorithms to generate demand forecasts, and adjusting these forecasts based on real-time data and changing market conditions. The goal is to ensure that the business can meet customer demand efficiently. Dynamics 365 Supply Chain Management (SCM) includes advanced demand planning capabilities. It leverages AI-driven integrated planning and insights across finance, sales, demand, and supply planning. This integration allows businesses to manage their global supply chain with real-time visibility, optimize forecasts, and make quick decisions. The demand planning app uses historical transactions and machine learning models to calculate future forecasts, ensuring accurate demand predictions. The SCM Demand & Supply Planning Newsletter highlights the seamless integration of demand planning with Dynamics 365 Finance and Supply Chain, leveraging Power Query and Azure Data Explorer for efficient data management.

### Collaboratively gather demand forecasts from stakeholders (50.25.625.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

### Set clear sales targets and quotas aligned with revenue forecasts (50.25.625.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

### Enter sales targets in Dynamics 365 Sales (50.25.625.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

### Enter sales targets in Dynamics 35 Supply Chain Management (50.25.625.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

### Use Dynamics 365 Supply Chain Management Premium Demand planning app to forecast sales (50.25.625.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

### Use Dynamics 365 Supply Chain Management Premium Demand planning app to modify a sales forecast (50.25.625.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

#### Configure phase in and phase out data in Demand Planning (50.25.625.600.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Demand planning
- Products: Supply Chain Management
- Menu path: Demand planning > Configuration > Phase In/Out
- Menu item: DemandPlanningApp
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Configure phase in and phase out data in Demand Planning using the Microsoft Learn task-guide sequence for Demand planning > Configuration > Phase In/Out. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `50.25.625.600.410.100` Configure phase in and phase out data — Configure phase in and phase out data using the Microsoft Learn task-guide sequence for Demand planning > Configuration > Phase In/Out. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and configure an export profile in Demand Planning (50.25.625.600.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Demand planning
- Products: Supply Chain Management
- Menu path: Demand planning > Data management > Export
- Menu item: DemandPlanningApp
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Create and configure an export profile in Demand Planning using the Microsoft Learn task-guide sequence for Demand planning > Data management > Export. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `50.25.625.600.420.100` Create export profile — Create export profile using the Microsoft Learn task-guide sequence for Demand planning > Data management > Export. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and configure an import profile in Demand Planning (50.25.625.600.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Demand planning
- Products: Supply Chain Management
- Menu path: Demand planning > Data management > Import
- Menu item: DemandPlanningApp
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Create and configure an import profile in Demand Planning using the Microsoft Learn task-guide sequence for Demand planning > Data management > Import. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `50.25.625.600.430.100` Create import profile — Create import profile using the Microsoft Learn task-guide sequence for Demand planning > Data management > Import. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and maintain Demand Planning tables (50.25.625.600.440)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Demand planning
- Products: Supply Chain Management
- Menu path: Demand planning > Data management > Tables and data
- Menu item: DemandPlanningApp
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Create and maintain Demand Planning tables using the Microsoft Learn task-guide sequence for Demand planning > Data management > Tables and data. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `50.25.625.600.440.100` Create Demand Planning table — Create Demand Planning table using the Microsoft Learn task-guide sequence for Demand planning > Data management > Tables and data. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and configure a calculation profile in Demand Planning (50.25.625.600.450)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Demand planning
- Products: Supply Chain Management
- Menu path: Demand planning > Operations > Calculations
- Menu item: DemandPlanningApp
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Create and configure a calculation profile in Demand Planning using the Microsoft Learn task-guide sequence for Demand planning > Operations > Calculations. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `50.25.625.600.450.100` Create calculation profile — Create calculation profile using the Microsoft Learn task-guide sequence for Demand planning > Operations > Calculations. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and configure a forecast profile in Demand Planning (50.25.625.600.460)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Demand planning
- Products: Supply Chain Management
- Menu path: Demand planning > Operations > Forecast profiles
- Menu item: DemandPlanningApp
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Create and configure a forecast profile in Demand Planning using the Microsoft Learn task-guide sequence for Demand planning > Operations > Forecast profiles. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `50.25.625.600.460.100` Create forecast profile — Create forecast profile using the Microsoft Learn task-guide sequence for Demand planning > Operations > Forecast profiles. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and configure a transformation profile in Demand Planning (50.25.625.600.470)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Demand planning
- Products: Supply Chain Management
- Menu path: Demand planning > Operations > Transformations
- Menu item: DemandPlanningApp
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

Create and configure a transformation profile in Demand Planning using the Microsoft Learn task-guide sequence for Demand planning > Operations > Transformations. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `50.25.625.600.470.100` Create transformation profile — Create transformation profile using the Microsoft Learn task-guide sequence for Demand planning > Operations > Transformations. Steps are transcribed from the cited Learn page and kept within the page boundary.

### Explain demand plan changes using Copilot in Demand Planning (50.25.625.700)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/demand-planning/demand-planning-copilot

Demand planners select a point on a worksheet chart in the Demand planning app for Dynamics 365 Supply Chain Management and ask Copilot one of its predefined questions. Copilot explains period-over-period shifts, trends, outliers, and deviations between time series, helping planners understand and adjust the demand plan.

## Plan demand consensus (50.25.650.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Forecast to plan

This process involves aligning demand forecasts across different departments and stakeholders within the organization. It includes reviewing and validating demand forecasts, aggregating them into a consensus plan, and ensuring that all parties agree on the projected demand figures. This collaborative approach helps to create a unified demand plan that can be used for strategic planning and resource allocation. Dynamics 365 Supply Chain Management facilitates real-time collaboration across departments using Microsoft Teams. This helps quickly gain consensus on demand plans, ensuring that all stakeholders are aligned. The platform supports continuous planning and faster replenishment cycles, allowing planners to react to demand changes in near-real time. It also offers AI-powered predictions and historical data to improve forecast accuracy. The demand planning feature in Dynamics 365 SCM allows for consensus demand planning, integrating marketing, sales, and demand planning to create a unified plan.

### Plan demand consensus in Dynamics 365 Finance (50.25.650.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

#### Create and configure safety stock journal name in Dynamics 365 Supply Chain Management (50.25.650.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Safety stock journal names
- Menu item: ReqItemJournalName
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Use the captured Safety stock journal names setup surface to configure setup data for Plan demand consensus in Dynamics 365 Finance.

Test cases:

- `50.25.650.100.310.100` Create safety stock journal name — Validate create safety stock journal name using the profiled setup surface.
- `50.25.650.100.310.200` View safety stock journal name — Validate view safety stock journal name using the profiled setup surface.
- `50.25.650.100.310.300` Delete safety stock journal name — Validate delete safety stock journal name using the profiled setup surface.

## Plan aggregate supply (50.25.675.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Forecast to plan

This process focuses on planning the overall supply to meet the aggregated demand forecast. It involves determining the total supply requirements, considering factors such as inventory levels, production capacity, and supplier capabilities. The goal is to ensure that the business can fulfill the demand efficiently and effectively, while optimizing resources and minimizing costs. Dynamics 365 Supply Chain Management includes tools for planning aggregate supply to meet demand forecasts. It offers features like Planning Optimization, which enhances supply planning capabilities. The platform supports efficient data transfers and transparent logistics management, ensuring that businesses can fulfill demand efficiently. It also includes functionalities for managing inventory, production capacity, and supplier capabilities. The Supply Chain Management capabilities in Dynamics 365 help modernize supply chain operations, streamline procurement, and optimize fulfillment.

### Create purchase forecasts (50.25.675.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

#### Create and configure forecast plan in Dynamics 365 Supply Chain Management (50.25.675.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Plans > Forecast plans
- Menu item: ReqPlanForecast
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Use the cached Forecast plans profile to maintain the forecast plan setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `50.25.675.100.910.100` Create forecast plan — Perform the profile-supported operation 'Create forecast plan' for Forecast plans. Do not infer continuation beyond captured controls.
- `50.25.675.100.910.200` View forecast plan — Perform the profile-supported operation 'View forecast plan' for Forecast plans. Do not infer continuation beyond captured controls.
- `50.25.675.100.910.300` History — Perform the profile-supported operation 'History' for Forecast plans. Do not infer continuation beyond captured controls.
- `50.25.675.100.910.400` Delete forecast plan — Perform the profile-supported operation 'Delete forecast plan' for Forecast plans. Do not infer continuation beyond captured controls.

### Import purchase forecasts for aggregate supply planning (50.25.675.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Maintain intercompany sales forecast (50.25.675.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning

### Maintain supply forecasts (50.25.675.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Import production forecasts (50.25.675.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Production > Production planning

## Plan workforce capacity (50.25.700.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Functional area: Business process catalog > Forecast to plan

Workforce capacity planning in Dynamics 365 finance and operations apps analyzes labor requirements, skill gaps, and scheduling needs to ensure operational readiness. The system supports resource allocation, shift planning, and productivity tracking.

### Forecast workforce staffing needs and skill requirements (50.25.700.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Human resources > Human resources > Training

### Use position forecasting to plan and manage budget for headcount (50.25.700.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Setup > Position forecasting > Compensation groups
- Menu item: HcmPositionForecastCompGroup
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

#### Set up position forecasting compensation groups to plan headcount budget in Dynamics 365 Finance (50.25.700.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Budgeting > Setup > Position forecasting > Compensation groups
- Menu item: HcmPositionForecastCompGroup
- Functional area: Functional areas > Finance > Financial planning and analysis > Budgeting

On the None page, configure the settings that back "Use position forecasting to plan and manage budget for headcount".

Test cases:

- `50.25.700.200.100.200` View a None record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use skill gap analysis in Dynamics 365 Human Resources to analyze skill requirements (50.25.700.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Human resources > Human resources > Training

## Plan physical capacity (50.25.725.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Forecast to plan
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/forecast-to-plan-establish-stocking-replenishment-policies-overview

Physical capacity planning in Dynamics 365 finance and operations apps evaluates facility constraints, equipment utilization, and storage needs to optimize operational throughput. The system supports layout planning, capacity modeling, and bottleneck analysis.

### Plan intercompany capacity (50.25.725.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Define inventory decoupling points (50.25.725.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Decoupling points
- Menu item: ReqDecouplingPointsStatusByNetFlow
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-visual-and-collaborative-execution

#### Define inventory decoupling points for demand-driven planning in Dynamics 365 Supply Chain Management (50.25.725.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Decoupling points
- Menu item: ReqDecouplingPointsStatusByNetFlow
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-visual-and-collaborative-execution

On the Decoupling points status by net flow page, configure the settings that back "Define inventory decoupling points".

Test cases:

- `50.25.725.200.100.200` View a Decoupling points status by net flow record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define item coverage (50.25.725.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Item coverage
- Menu item: ReqItemTableSetup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/safety-stock-journal; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/safety-stock-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/safety-stock-replenishment-in-deprecated-engine

#### Define item coverage settings for planned items in Dynamics 365 Supply Chain Management (50.25.725.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Item coverage
- Menu item: ReqItemTableSetup
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/coverage-settings; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/safety-stock-journal; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/safety-stock-replenishment; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/safety-stock-replenishment-in-deprecated-engine

On the Item coverage page, configure the settings that back "Define item coverage".

Test cases:

- `50.25.725.300.100.200` View a Item coverage record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define resources and calendars (50.25.725.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: WrkCtrTable
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/pstg-prfles-ovrvw; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/capability-based-scheduling; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/production-control/production-set-up-requirements; https://learn.microsoft.com/dynamics365/supply-chain/production-control/resource-capabilities; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-operations-resource

#### Define resources and calendars used by scheduling in Dynamics 365 Supply Chain Management (50.25.725.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Production control > Setup > Resources > Resources
- Menu item: WrkCtrTable
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/production-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/pstg-prfles-ovrvw; https://learn.microsoft.com/dynamics365/finance/general-ledger/recommended-practices-pstg-prfles; https://learn.microsoft.com/dynamics365/supply-chain/cost-management/production-posting; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/capability-based-scheduling; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/production-control/production-set-up-requirements; https://learn.microsoft.com/dynamics365/supply-chain/production-control/resource-capabilities; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-operations-resource

On the Resources page, configure the settings that back "Define resources and calendars".

Test cases:

- `50.25.725.400.100.200` View a Resources record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define scheduling strategy (50.25.725.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Scheduling parameters
- Menu item: WrkCtrSchedulingParameters
- Functional area: Functional areas > Operations > Procurement > Procurement planning

#### Configure scheduling parameters that define the scheduling strategy in Dynamics 365 Supply Chain Management (50.25.725.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Scheduling parameters
- Menu item: WrkCtrSchedulingParameters
- Functional area: Functional areas > Operations > Procurement > Procurement planning

On the Scheduling parameters page, configure the settings that back "Define scheduling strategy".

Test cases:

- `50.25.725.500.100.200` View a Scheduling parameters record — ## Scoped supplied inputs  | Input | Type | Exact source binding / scope | | --- | --- | --- | | `@company` | string | Explicit legal entity/access context; never default to a captured sample or change shared setup scope. | | `@parameterUsage` | string: exact supplied UI value | `ParameterLookup_WrkCtrSchedulingParamInventDimLookup` (Parameter usage). Read comparison only; cached map says writable=false. | | `@scheduleTimeoutEnabled` | boolean | `SchedulingParameters_SequenceScheduleTimeoutEnabled` (Schedule timeout enabled). Read comparison only; cached map says writable=false. | | `@maximumSchedulingTimePerSequence` | string: exact supplied UI value | `SchedulingParameters_SequenceScheduleRuntimeLimit` (Maximum scheduling time per sequence). Read comparison only; cached map says writable=false. | | `@scheduleOptimizationTimeoutEnabled` | boolean | `SchedulingParameters_SequenceOptimizationTimeoutEnabled` (Schedule optimization timeout enabled). Read comparison only; cached map says writable=false. | | `@optimizationAttemptsTimeout` | string: exact supplied UI value | `SchedulingParameters_SequenceOptimizationRuntimeLimit` (Optimization attempts timeout). Read comparison only; cached map says writable=false. | | `@keepProductionUnit` | boolean | `SchedulingParameters_KeepProductionUnit` (Keep production unit). Read comparison only; cached map says writable=false. | | `@keepWarehouseFromResource` | boolean | `SchedulingParameters_KeepWarehouseFromResource` (Keep warehouse from resource). Read comparison only; cached map says writable=false. | | `@primaryResourceSelection` | string: exact supplied UI value | `SchedulingParameters_PrimaryResourceSelection` (Primary resource selection). Read comparison only; cached map says writable=false. | | `@randomizeEqualResources` | boolean | `SchedulingParameters_RandomizeEqualResources` (Randomize equal resources). Read comparison only; cached map says writable=false. | | `@enableLoggingOnlyOnError` | boolean | `SchedulingParameters_LogOnlyOnErrorEnabled` (Enable logging only on error). Read comparison only; cached map says writable=false. | | `@expectedValues` | object of field-label-to-supplied-value pairs | Compare only source-visible labels in this operation. Unknown labels are rejected rather than invented. |  ### View a Scheduling parameters record  Menu path: `Master planning > Setup > Scheduling > Scheduling parameters` Menu item: `WrkCtrSchedulingParameters`  Expected result: The exact requested context is reviewed and supplied expected values are compared with displayed values without changing business data.  - 1. Open `WrkCtrSchedulingParameters` (Display) using `Master planning > Setup > Scheduling > Scheduling parameters` in the explicitly supplied `@company` context. Confirm the page caption `Scheduling parameters` and requested scope before continuing. - 2. Review only the source-visible page/tab in the requested scope; do not invent a record grid or selector. - 3. Compare only the supplied fields, using the exact bindings in the input table: `ParameterLookup_WrkCtrSchedulingParamInventDimLookup` (Parameter usage) equals `@parameterUsage`; `SchedulingParameters_SequenceScheduleTimeoutEnabled` (Schedule timeout enabled) equals `@scheduleTimeoutEnabled`; `SchedulingParameters_SequenceScheduleRuntimeLimit` (Maximum scheduling time per sequence) equals `@maximumSchedulingTimePerSequence`; `SchedulingParameters_SequenceOptimizationTimeoutEnabled` (Schedule optimization timeout enabled) equals `@scheduleOptimizationTimeoutEnabled`; `SchedulingParameters_SequenceOptimizationRuntimeLimit` (Optimization attempts timeout) equals `@optimizationAttemptsTimeout`; `SchedulingParameters_KeepProductionUnit` (Keep production unit) equals `@keepProductionUnit`; `SchedulingParameters_KeepWarehouseFromResource` (Keep warehouse from resource) equals `@keepWarehouseFromResource`; `SchedulingParameters_PrimaryResourceSelection` (Primary resource selection) equals `@primaryResourceSelection`; `SchedulingParameters_RandomizeEqualResources` (Randomize equal resources) equals `@randomizeEqualResources`; `SchedulingParameters_LogOnlyOnErrorEnabled` (Enable logging only on error) equals `@enableLoggingOnlyOnError`. Keep expected values separate from the observed values and report differences without changing the row.
- `50.25.725.500.100.300` Update a Scheduling parameters record — ## Scoped supplied inputs  | Input | Type | Exact source binding / scope | | --- | --- | --- | | `@company` | string | Explicit legal entity/access context; never default to a captured sample or change shared setup scope. | | `@parameterUsage` | string: exact supplied UI value | `ParameterLookup_WrkCtrSchedulingParamInventDimLookup` (Parameter usage). Read comparison only; cached map says writable=false. | | `@scheduleTimeoutEnabled` | boolean | `SchedulingParameters_SequenceScheduleTimeoutEnabled` (Schedule timeout enabled). Read comparison only; cached map says writable=false. | | `@maximumSchedulingTimePerSequence` | string: exact supplied UI value | `SchedulingParameters_SequenceScheduleRuntimeLimit` (Maximum scheduling time per sequence). Read comparison only; cached map says writable=false. | | `@scheduleOptimizationTimeoutEnabled` | boolean | `SchedulingParameters_SequenceOptimizationTimeoutEnabled` (Schedule optimization timeout enabled). Read comparison only; cached map says writable=false. | | `@optimizationAttemptsTimeout` | string: exact supplied UI value | `SchedulingParameters_SequenceOptimizationRuntimeLimit` (Optimization attempts timeout). Read comparison only; cached map says writable=false. | | `@keepProductionUnit` | boolean | `SchedulingParameters_KeepProductionUnit` (Keep production unit). Read comparison only; cached map says writable=false. | | `@keepWarehouseFromResource` | boolean | `SchedulingParameters_KeepWarehouseFromResource` (Keep warehouse from resource). Read comparison only; cached map says writable=false. | | `@primaryResourceSelection` | string: exact supplied UI value | `SchedulingParameters_PrimaryResourceSelection` (Primary resource selection). Read comparison only; cached map says writable=false. | | `@randomizeEqualResources` | boolean | `SchedulingParameters_RandomizeEqualResources` (Randomize equal resources). Read comparison only; cached map says writable=false. | | `@enableLoggingOnlyOnError` | boolean | `SchedulingParameters_LogOnlyOnErrorEnabled` (Enable logging only on error). Read comparison only; cached map says writable=false. | | `@expectedValues` | object of field-label-to-supplied-value pairs | Compare only source-visible labels in this operation. Unknown labels are rejected rather than invented. |  ### Update a Scheduling parameters record  Menu path: `Master planning > Setup > Scheduling > Scheduling parameters` Menu item: `WrkCtrSchedulingParameters`  Expected result: A source-visible before-image and exact supplied desired-value comparison for the existing Update selector; no unsourced write control or save outcome is asserted.  - 1. Open `WrkCtrSchedulingParameters` (Display) using `Master planning > Setup > Scheduling > Scheduling parameters` in the explicitly supplied `@company` context. Confirm the page caption `Scheduling parameters` and requested scope before continuing. - 2. Review only the source-visible page/tab in the requested scope; do not invent a record grid or selector. - 3. Capture the source-visible before-image and keep every supplied desired value paired with that exact field label and scope. Compare the requested values with the before-image and retain the proposed differences for the authorized configuration owner. Do not treat this comparison as a saved change. - 4. Read the bound scheduling fields below, including Primary resource selection and timeout values, without writing controls marked writable=false in the parameter map.

#### Create and configure a lean schedule group in Dynamics 365 Supply Chain Management (50.25.725.500.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Product information management
- Products: Supply Chain Management
- Menu path: Product information management > Lean manufacturing > Lean schedule groups
- Menu item: LeanScheduleGroup
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Create a lean schedule group, associate its work cell, and define the item relationship and throughput ratio shown on the Lean schedule items surface. Ask how products share capacity, which work cells own scheduling, and how throughput ratios are determined. Listen for product-specific capacity constraints, variant-level scheduling, and ratios maintained outside the system.

Test cases:

- `50.25.725.500.200.100` Create a lean schedule group — Prerequisite: approved values are supplied for @scheduleGroup, @workCell, and required @itemNumber. Create and save one lean schedule group.
- `50.25.725.500.200.200` View a lean schedule group — Prerequisite: @scheduleGroup identifies an existing lean schedule group. Open it and verify its work cell and lean schedule item details.
- `50.25.725.500.200.300` Delete a lean schedule group — Prerequisite: @scheduleGroup identifies a disposable lean schedule group approved for deletion. Select it and invoke Delete.

### Establish default, min, and max production quantities (50.25.725.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Item management > Product information management

## Balance supply and demand (50.25.750.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Forecast to plan
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/forecast-to-plan-supply-replenishment-overview

Balancing supply and demand in Dynamics 365 finance and operations apps leverages integrated planning tools to align inventory levels, production schedules, and customer orders. The system supports real-time adjustments, exception management, and fulfillment optimization.

### Develop tactical supply chain plans for efficient supply operations (50.25.750.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Manage sales and operations planning process for demand-supply synchronization (50.25.750.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

### Use planning optimization in Dynamics 365 Supply Chain Management to generate a coordinated master plan (50.25.750.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Master planning parameters
- Menu item: ReqParameters
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/finance/localizations/india/apac-ind-stock-transfer; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plans; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters

#### Enable Planning Optimization to generate a coordinated master plan in Dynamics 365 Supply Chain Management (50.25.750.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Master planning parameters
- Menu item: ReqParameters
- Functional area: Functional areas > Operations > Procurement > Procurement planning
- References: https://learn.microsoft.com/dynamics365/finance/localizations/india/apac-ind-stock-transfer; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/master-plans; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/not-used-parameters

On the Master planning parameters page, configure the settings that back "Use planning optimization in Dynamics 365 Supply Chain Management to generate a coordinated master plan".

Test cases:

- `50.25.750.300.100.200` View a Master planning parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `50.25.750.300.100.300` Update a Master planning parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect MpsIntegrationParameters configuration (50.25.750.300.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: MpsIntegrationParameters
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Planning Optimization connection/enablement inspection, not changing or executing a master plan. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `50.25.750.300.110.100` Inspect Planning Optimization connection and enablement — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "environmentAndCompany", "type": "explicit authorized target context", "default": null } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff." ]  Prohibited actions: []

## Plan risks and opportunities (50.25.775.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Forecast to plan

Dynamics 365 finance and operations apps supports risk and opportunity planning by integrating market intelligence, operational data, and scenario modeling. Users can assess potential disruptions, identify growth opportunities, and develop mitigation strategies.

### Plan risks and opportunities in Dynamics 365 Finance (50.25.775.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

## Project inventory levels (50.25.800.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Forecast to plan

Inventory projection in Dynamics 365 finance and operations apps utilizes demand forecasts, supply plans, and historical trends to estimate future inventory positions. The system supports scenario analysis, safety stock optimization, and replenishment planning.

### Project inventory levels in Dynamics 365 Supply Chain (50.25.800.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Operations > Procurement > Procurement planning

#### Create and configure safety stock journal name in Dynamics 365 Finance (50.25.800.100.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Master planning
- Products: Supply Chain Management
- Menu path: Master planning > Setup > Safety stock journal names
- Menu item: ReqItemJournalName
- Functional area: Functional areas > Operations > Procurement > Procurement planning

Use the captured Safety stock journal names surface to create and configure safety stock journal name in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `50.25.800.100.810.100` Create safety stock journal name — Prerequisite: open the cached Safety stock journal names page and perform one profile-supported objective: Create safety stock journal name. Do not infer continuation beyond captured controls.
- `50.25.800.100.810.200` View safety stock journal name — Prerequisite: open the cached Safety stock journal names page and perform one profile-supported objective: View safety stock journal name. Do not infer continuation beyond captured controls.
- `50.25.800.100.810.300` Delete safety stock journal name — Prerequisite: open the cached Safety stock journal names page and perform one profile-supported objective: Delete safety stock journal name. Do not infer continuation beyond captured controls.
