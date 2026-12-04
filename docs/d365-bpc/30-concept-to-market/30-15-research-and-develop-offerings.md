# Research and develop offerings (30.15.000.000)

End-to-end process: **Concept to market** (30.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- Functional area: Business process catalog > Concept to market

Conduct thorough research to understand customer needs and market demands, then design and develop innovative products or services that meet those requirements and provide value to customers.


## Define research and development approach (30.15.100.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365; Microsoft 365 Copilot
- Functional area: Business process catalog > Concept to market

Defining the research and development approach involves outlining the methodology and strategies for conducting research and development. It includes setting objectives, identifying resources, and planning the steps needed to innovate and improve offerings.

### Use Microsoft 365 to develop R&D strategy (30.15.100.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Operations > Item management > Engineering

Leverage the suite of tools in Microsoft 365 to formulate a robust research and development strategy by collaborating on ideas, analyzing data, and managing projects efficiently to drive innovation.

### Use Microsoft 365 Copilot to develop R&D strategy (30.15.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365; Microsoft 365 Copilot
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/microsoft-365/copilot/researcher-agent
https://support.microsoft.com/word/copilot/draft-and-add-content-with-copilot-in-word

Utilize Microsoft 365 Copilot to enhance the development of research and development strategies by providing intelligent insights, automating tasks, and facilitating data-driven decision-making to accelerate innovation.

## Generate ideas (30.15.200.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365 Copilot
- Functional area: Business process catalog > Concept to market

Utilize Microsoft 365 Copilot to enhance the development of research and development strategies by providing intelligent insights, automating tasks, and facilitating data-driven decision-making to accelerate innovation.

### Define potential offerings by using Microsoft 365 (30.15.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Collaborate on potential offerings by using Microsoft Teams (30.15.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Develop potential offerings by using  Microsoft 365 Copilot (30.15.200.300)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365; Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://support.microsoft.com/microsoft-365-copilot/draft-content-with-microsoft-365-copilot-chat-and-copilot-pages
https://support.microsoft.com/microsoft-365-copilot/create-content-using-microsoft-365-copilot-chat

## Conduct research (30.15.300.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- Functional area: Business process catalog > Concept to market

### Conduct user research using Dynamics 365 Customer Voice (30.15.300.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Voice
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Gain insights using Dynamics 365 Customer Insights - Data (30.15.300.125)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Insights Data
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Research prospects using LinkedIn Sales Navigator with Dynamics 365 Sales (30.15.300.150)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Review sales data with Dynamics 365 Sales (30.15.300.175)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

#### Review sales dashboard indicators in Dynamics 365 Sales (30.15.300.175.100)

- Work item type: System process
- Type: Analytical
- Status: 10 - New
- Module: Sales
- Products: Sales
- Menu path: Sales > My Work > Dashboards
- Menu item: &pagetype=dashboard&id=2701de60-8f2a-48a4-8262-4a35ca7441fa&type=system
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Salespeople and sales managers review the Sales Activity Social Dashboard in Sales Hub when assessing pipeline and lead signals for offering research. The dashboard places Sales Pipeline under My Open Opportunities and Leads by Source under My Open Leads. Reviewers identify the relevant view before interpreting a chart. A No data available message describes the chart state and does not by itself establish that no underlying opportunities exist. Expanding the pipeline chart provides a larger reading surface without changing sales records. View Records opens the source opportunity list, where ownership and open-status filters provide context for the review. Changes to opportunities and dashboard design remain separate maintenance activities. Questions to ask include which pipeline and lead signals influence offering decisions, how teams distinguish missing chart information from a lack of demand, and who resolves incomplete sales information before conclusions are shared. Listen for indicators such as conflicting chart and list results, unclear ownership filters, and decisions based on incomplete revenue information.

Test cases:

- `30.15.300.175.100.100` View pipeline and lead no-data indicators in Sales Activity Social Dashboard — Prerequisites: the user is authenticated to the target Sales Hub sandbox, can access Dashboards and the Sales Activity Social Dashboard, and starts from the Sales area with the navigation pane expanded. The current dashboard selector is Sales Activity Social Dashboard, as in the captured state. The salesHubHome variable points to the inspected Sales accelerator home route in the target organization. These are test designs, not permission to change defaults, create source records or execute writes. The reviewed chart baseline displays No data available for both Sales Pipeline and Leads by Source. Do not infer the number of source records from either message or create data to force this state.
- `30.15.300.175.100.200` Expand and close the Sales Pipeline chart without editing sales data — Prerequisites: the user is authenticated to the target Sales Hub sandbox, can access Dashboards and the Sales Activity Social Dashboard, and starts from the Sales area with the navigation pane expanded. The current dashboard selector is Sales Activity Social Dashboard, as in the captured state. The salesHubHome variable points to the inspected Sales accelerator home route in the target organization. These are test designs, not permission to change defaults, create source records or execute writes. The Sales Pipeline component under My Open Opportunities exposes Expand Chart and currently displays No data available. Fullscreen presentation, not chart content or design modification, is the validation objective.
- `30.15.300.175.100.300` View source opportunities from the Sales Pipeline chart — Prerequisites: the user is authenticated to the target Sales Hub sandbox, can access Dashboards and the Sales Activity Social Dashboard, and starts from the Sales area with the navigation pane expanded. The current dashboard selector is Sales Activity Social Dashboard, as in the captured state. The salesHubHome variable points to the inspected Sales accelerator home route in the target organization. These are test designs, not permission to change defaults, create source records or execute writes. The user can read opportunities through the My Open Opportunities view. The current chart can show No data available even when a source record is visible. If the observed first-use Switch layout tour appears, dismiss only that guidance before list checks; do not change the view, filters or source records.

### Review sales data with Microsoft Power BI (30.15.300.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Power BI
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Conduct research using Microsoft Teams (30.15.300.225)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Use events to conduct research in Dynamics 365 Customer Insights - Journeys (30.15.300.250)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Use Microsoft 365 Copilot to conduct research (30.15.300.275)

- Work item type: Scenario
- Type: Analytical
- Status: 30 - Updated
- Products: Microsoft 365; Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/microsoft-365/copilot/researcher-agent
https://support.microsoft.com/microsoft-365-copilot/get-started-with-researcher-in-microsoft-365-copilot

## Develop prototypes (30.15.400.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Manage prototypes by leveraging the product catalog in Dynamics 365 customer engagement apps (30.15.400.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Operations > Item management > Engineering

#### Create and configure a Draft Product in Dynamics 365 Sales (30.15.400.100.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Sales
- Products: Sales
- Menu path: Sales > Collateral > Products
- Menu item: product
- Functional area: Functional areas > Operations > Item management > Engineering

A product administrator creates a standalone Draft Product when a prototype needs an identifiable record in the Dynamics 365 Sales product catalog. In Sales Hub, Products under Collateral provides the Add Product command and the standard Product form. Name and Product ID identify the prototype, while Unit Group, Default Unit and Decimals Supported define its unit information. Selecting an existing Unit Group makes Default Unit available, and the user explicitly selects a unit belonging to that group. A whole-unit prototype can use an explicitly agreed value of zero decimals rather than assuming an organization-wide default. The standalone record is saved without a Parent or Default Price List and remains Draft, with a warning that a default price list has not been set. Users reopen its Summary to review the saved identifiers and unit information; Unit Group is locked after creation. A Name-only correction preserves the prototype's other selected details and does not publish it. Questions to ask include how teams distinguish prototype identifiers from commercially available offerings, who decides the unit and precision used during evaluation, and how naming corrections are agreed before later release decisions. Listen for indicators such as duplicate prototype identifiers, inconsistent whole-unit expectations and pressure to treat a saved Draft as a published offering.

Test cases:

- `30.15.400.100.100.100` Create a standalone Draft Product — Test type: Functional. Prerequisites: A fresh exact-input create approval and unused @productId are required. Start with no selected parent or grid record. The standard Product main form must be used, not Quick Create or PDS Product. Existing @unitGroup and its @defaultUnit have been approved; @decimalsSupported is explicitly 0 for this whole-unit example. Parent and Default Price List remain blank. No unit setup, family creation or publication is authorized.
- `30.15.400.100.100.200` View a persisted Draft Product Summary — Test type: Functional. Prerequisites: An approved fictional standalone Draft Product exists with exact @productId and current @productName. The target record uses the standard Product form and the observed unit pair and 0 decimals, with Parent and Default Price List blank. Select the known matching row, not a Product Family or Bundle. Do not edit fields or Save.
- `30.15.400.100.100.300` Update only Name on a Draft Product — Test type: Functional. Prerequisites: A fresh exact-input update approval identifies the same fictional standalone Draft Product by record GUID and @productId. Its current Name equals @productName and full selected before-image has been reconciled. Use the standard Product main form only. Change no other field. An independent post-Save read-back must compare the approved Name and all 17 selected preserved fields; modifiedon and versionnumber may advance. The historical two-Save approval is exhausted and cannot authorize this test.

### Prototype applications with Microsoft Power Apps (30.15.400.125)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Operations > Item management > Engineering

### Prototype applications with Microsoft Blend for Visual Studio (30.15.400.150)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Operations > Item management > Engineering

### Prototype agents with AutoGen Studio in Azure AI Agent Services (30.15.400.175)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Operations > Item management > Engineering

### Manage prototypes with bills of materials in Microsoft Dynamics 365 Supply Chain Management (30.15.400.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

#### Manage prototype bills of materials (Manage prototypes with bills of materials in Microsoft Dynamics 365 Supply Chain Management) (30.15.400.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Bills of materials > Bills of materials
- Menu item: BOMTable
- Functional area: Functional areas > Operations > Item management > Engineering
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/scrap-calculations; https://learn.microsoft.com/dynamics365/supply-chain/pim/dimension-based-product-configuration; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-bill-materials-dimension-based-product-master; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/create-configuration-rules; https://learn.microsoft.com/dynamics365/supply-chain/pim/tasks/define-configuration-route; https://learn.microsoft.com/dynamics365/supply-chain/production-control/batch-balancing; https://learn.microsoft.com/dynamics365/supply-chain/production-control/bill-of-material-bom; https://learn.microsoft.com/dynamics365/supply-chain/production-control/consumption; https://learn.microsoft.com/dynamics365/supply-chain/production-control/reserve-same-batch-production-order; https://learn.microsoft.com/dynamics365/supply-chain/production-control/tasks/create-formula-copying-existing-formula

On the Bills of materials page, perform the work that backs "Manage prototypes with bills of materials in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.15.400.200.100.200` View a Bills of materials record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manage prototypes with formulas in Microsoft Dynamics 365 Supply Chain Management (30.15.400.225)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

#### Manage prototype formulas (Manage prototypes with formulas in Microsoft Dynamics 365 Supply Chain Management) (30.15.400.225.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Product information management > Formulas > Formulas
- Menu item: PmfFormulaTable
- Functional area: Functional areas > Operations > Item management > Engineering

On the Formulas page, perform the work that backs "Manage prototypes with formulas in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.15.400.225.100.200` View a Formulas record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manage prototypes with projects in Microsoft Dynamics 365 Project Operations (lite deployment) (30.15.400.250)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Item management > Engineering

### Manage prototypes with products in Microsoft Dynamics 365 Project Operations (resource non-stocked deployment) (30.15.400.275)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Operations > Item management > Engineering

## Test prototypes (30.15.500.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Conduct a market test with Dynamics 365 Customer Voice (30.15.500.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Voice
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Conduct quality test in Microsoft Dynamics 365 Supply Chain Management (30.15.500.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Quality management > Quality associations
- Menu item: InventTestAssociationTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-associations; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes

#### Configure quality testing (Conduct quality test in Microsoft Dynamics 365 Supply Chain Management) (30.15.500.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Setup > Quality management > Quality associations
- Menu item: InventTestAssociationTable
- Functional area: Functional areas > Operations > Logistics > Inventory quality
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/enable-quality-management; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-acceptance-sampling; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-associations; https://learn.microsoft.com/dynamics365/supply-chain/inventory/quality-management-for-warehouses-processes

On the Quality associations page, perform the work that backs "Conduct quality test in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.15.500.200.100.100` Create a Quality associations record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.15.500.200.100.200` View a Quality associations record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.15.500.200.100.300` Update a Quality associations record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `30.15.500.200.100.400` Delete a Quality associations record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Test software using Azure DevOps test suites (30.15.500.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications

### Test software using Visual Studio Test Platform (30.15.500.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Information technology > Applications

### Use events to test prototypes in Dynamics 365 Customer Insights - Journeys (30.15.500.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

## Identify target markets (30.15.600.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Identify target markets using Dynamics 365 Customer Insights - Data (30.15.600.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Insights Data
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Identify target markets using Dynamics 365 Customer Insights - Journeys (30.15.600.125)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Identify target markets using Microsoft Clarity (30.15.600.150)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Power BI
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Identify target marketings using Power BI (30.15.600.175)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
