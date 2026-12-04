# Estimate and quote sales (85.55.000.000)

End-to-end process: **Prospect to quote** (85.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 3.5 Develop and manage sales plans
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/prospect-to-quote-estimate-quote-sales-overview


## Define customer order requirements (85.55.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3.1 Receive Request For Proposal (RFP)/Request For Quote (RFQ)
- Functional area: Business process catalog > Prospect to quote

### Gather information about customer requirements in Dynamics 365 Business Central (85.55.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Gather information about customer requirements manually Dynamics 365 Supply Chain Management (85.55.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

#### Capture customer requirements on a quotation (Gather information about customer requirements manually Dynamics 365 Supply Chain Management) (85.55.100.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

On the Sales quotation page, perform the work that backs "Gather information about customer requirements manually Dynamics 365 Supply Chain Management".

Test cases:

- `85.55.100.200.100.100` Create a Sales quotation record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.55.100.200.100.200` View a Sales quotation record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Gather information about customer requirements manually in Dynamics 365 Sales (85.55.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Gather information about customer requirements in Dynamics 365 Copilot in Sales (85.55.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Setup requires:

- Admin access in D365 Sales.
- A valid Copilot Studio license.
- Updated Sales Hub UI.
- Proper security roles and permissions.

## Respond to requests for proposal (85.55.150.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/
https://learn.microsoft.com/dynamics365/guidance/business-processes/prospect-to-quote-estimate-quote-sales-overview

Respond to requests for proposal covers how sales teams turn customer requests for proposal, requests for quotation, and questionnaires into approved, compliant responses. Scenarios include building request for quotation response packages and answering requests for proposal with a compliance matrix by using Copilot Cowork.

### Build an RFQ response package with Copilot Cowork (85.55.150.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Sales teams use Copilot Cowork to turn a customer request for quotation into a structured response that lists requirements, identifies gaps, gathers pricing inputs, and tracks approvals. The team reviews the response package in Word and Excel before it is submitted to the customer.

### Respond to an RFP with a compliance matrix with Copilot Cowork (85.55.150.200)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Sales and bid teams use Copilot Cowork to answer high-volume RFP questionnaires with tailored answers drawn from approved content. Cowork builds a compliance matrix that flags gaps for subject matter experts, and the team reviews and approves the responses before submission.

## Define sales quotations (85.55.200.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 3.5.3.1 Receive Request For Proposal (RFP)/Request For Quote (RFQ)
- Functional area: Business process catalog > Prospect to quote

Setup requires: * Admin access in Dynamics 365 Sales. * A valid Copilot Studio license. * Updated Sales Hub UI. * Proper security roles and permissions.

### Integrate Configure Price Quote (CPQ) with Dynamics 365 Supply Chain Mangement (85.55.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Configure products, calculate prices and discounts, and select price lists for accurate sales quotes in Dynamics 365 Sales (85.55.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Manually create or edit sales quotations in Dynamics 365 Business Central (85.55.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Manually create or edit sales quotations in Dynamics 365 Supply Chain Management (85.55.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

#### Create and manage sales quotations (Manually create or edit sales quotations in Dynamics 365 Supply Chain Management) (85.55.200.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

On the Sales quotation page, perform the work that backs "Manually create or edit sales quotations in Dynamics 365 Supply Chain Management".

Test cases:

- `85.55.200.400.100.100` Create a Sales quotation record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.55.200.400.100.200` View a Sales quotation record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain sales quotation document conclusions in Dynamics 365 Supply Chain Management (85.55.200.400.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Quotations > Document conclusions
- Menu item: $mi=Display:smmQuotationDocuConclusionGroup
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Create and maintain named document conclusion values exposed on the sales quotation Document conclusions setup grid, and review existing use before invoking Delete.

Test cases:

- `85.55.200.400.200.100` Create a document conclusion — Use the captured New action and grid controls to enter one document conclusion row. No uncaptured Save or confirmation action is asserted.
- `85.55.200.400.200.200` View a document conclusion — Read the captured fields on an existing document conclusion row without changing it.
- `85.55.200.400.200.300` Delete a document conclusion — Invoke the exact captured Delete action for a selected document conclusion row and stop before any uncaptured confirmation surface.

#### Create and maintain sales quotation document titles in Dynamics 365 Supply Chain Management (85.55.200.400.300)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Quotations > Document titles
- Menu item: $mi=Display:smmQuotationDocuTitles
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Create and maintain document title values exposed on the sales quotation Document titles setup grid, and review existing use before invoking Delete.

Test cases:

- `85.55.200.400.300.100` Create a document title — Use the captured New action and grid controls to enter one document title row. No uncaptured Save or confirmation action is asserted.
- `85.55.200.400.300.200` View a document title — Read the captured fields on an existing document title row without changing it.
- `85.55.200.400.300.300` Delete a document title — Invoke the exact captured Delete action for a selected document title row and stop before any uncaptured confirmation surface.

#### Review quotation template groups in Dynamics 365 Supply Chain Management (85.55.200.400.610)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Quotations > Template groups
- Menu item: SalesQuotationTemplateGroup
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Quotation template groups organize reusable sales quotation templates so users can find and apply the appropriate starting content when preparing quotations. A group is a prerequisite for creating quotation templates and provides a stable category for managing related offers.

Create a concise identifier and description for each meaningful template family before defining the templates themselves. Decide whether groups represent product lines, customer segments, campaign offers, regions, or another durable business distinction. Assign ownership for group and template maintenance, avoid overlapping categories, and retire unused groups without changing the historical meaning of quotations created from their templates.

Template groups are consumed when quotation templates are created and when users select reusable content for individual or mass sales quotations. Validate a group by creating a representative template within it and applying that template to a quotation, confirming that users can locate the correct family and obtain the expected lines or terms. Review groups when offerings, sales channels, quotation policy, or template ownership changes. Owner mapping requires review before publication.

Test cases:

- `85.55.200.400.610.100` View quotation template groups — Read procedure for quotation template groups using the cached Quotation template groups form profile.

### Synchronize quotations using Dual Write between Dynamics 365 Sales and Dynamics 365 Supply Chain Management (85.55.200.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

#### Create and manage sales quotations (Synchronize quotations using Dual Write between Dynamics 365 Sales and Dynamics 365 Supply Chain Management) (85.55.200.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

On the Sales quotation page, perform the work that backs "Synchronize quotations using Dual Write between Dynamics 365 Sales and Dynamics 365 Supply Chain Management".

Test cases:

- `85.55.200.500.100.100` Create a Sales quotation record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.55.200.500.100.200` View a Sales quotation record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define quote with Configure, Price, Quote capabilities using Product configuration models in Dynamics 365 Supply Chain Management (85.55.200.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Integrate Configure Price Quote (CPQ) with Dynamics 365 Sales (85.55.200.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Create service contracts in Dynamics 365 Sales (85.55.200.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Create service contracts in Dynamics 365 Supply Chain Management (85.55.200.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service agreements
- Menu item: SMAAgreementTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/manage-template-boms-on-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/modify-service-bom; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-intervals; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-template; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-preferred-technician; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-template-to-represent-objects-at-customer-site; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

#### Create service contracts (Create service contracts in Dynamics 365 Supply Chain Management) (85.55.200.900.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Supply Chain Management > Service management > Common > Service agreements
- Menu item: SMAAgreementTableListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/service-management/copy-service-template-lines; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-orders-manually; https://learn.microsoft.com/dynamics365/supply-chain/service-management/create-service-task-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/fulfill-service-agreements-overview; https://learn.microsoft.com/dynamics365/supply-chain/service-management/manage-template-boms-on-object-relations; https://learn.microsoft.com/dynamics365/supply-chain/service-management/modify-service-bom; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-agreements; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-intervals; https://learn.microsoft.com/dynamics365/supply-chain/service-management/service-template; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-preferred-technician; https://learn.microsoft.com/dynamics365/supply-chain/service-management/set-up-template-to-represent-objects-at-customer-site; https://learn.microsoft.com/dynamics365/supply-chain/service-management/working-with-customer-service

On the Service agreements page, perform the work that backs "Create service contracts in Dynamics 365 Supply Chain Management".

Test cases:

- `85.55.200.900.100.100` Create a Service agreements record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.55.200.900.100.200` View a Service agreements record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.55.200.900.100.300` Update a Service agreements record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.55.200.900.100.400` Delete a Service agreements record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Orchestrate quote responses across pricing, contracts, and availability with Copilot Cowork (85.55.200.910)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Sales teams use Copilot Cowork to turn a customer request into a quote-ready response by checking pricing, contract terms, product availability, and required approvals. Cowork gathers the details from connected business systems and drafts the response, which the seller reviews before it is sent.

## Negotiate and finalize quotations (85.55.300.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3.14 Revise bid/proposal/quote
- Functional area: Business process catalog > Prospect to quote

### Negotiate and finalize quotations manually in Dynamics 365 Sales (85.55.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Negotiate and finalize quotations manually in Dynamics 365 Supply Chain Management (85.55.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

#### Create and manage sales quotations (Negotiate and finalize quotations manually in Dynamics 365 Supply Chain Management) (85.55.300.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales quotations > All quotations
- Menu item: SalesQuotationListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/data-entities/add-efficiency-in-quote-to-cash-use; https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations; https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/mass-sales-quotations

On the Sales quotation page, perform the work that backs "Negotiate and finalize quotations manually in Dynamics 365 Supply Chain Management".

Test cases:

- `85.55.300.200.100.100` Create a Sales quotation record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.55.300.200.100.200` View a Sales quotation record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Negotiate and finalize quotations using Dynamics 365 Copilot in Sales (85.55.300.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

## Ensure client approval and sign-off (85.55.400.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- APQC: 3.5.3.3 Review RFP/RFQ request
- Functional area: Business process catalog > Prospect to quote

### Convert approved quotes into sales orders in Dynamics 365 Sales (85.55.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Order entry

## Confirm purchase details (85.55.500.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.3.3 Review RFP/RFQ request
- Functional area: Business process catalog > Prospect to quote

### Confirm purchase details manually in Dynamics 365 Sales (85.55.500.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Confirm purchase details using Dynamics 365 Copilot for Sales (85.55.500.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Confirm purchase details manually in Dynamics 365 Supply Chain Management (85.55.500.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

## Conduct post-sale follow-up (85.55.600.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- Functional area: Business process catalog > Prospect to quote

### Conduct post-sales follow-up using Dynamics 365 Sales for Copilot (85.55.600.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

To use these features: You need Dynamics 365 Sales Premium and Copilot for Microsoft 365 licenses. Admins must configure Copilot access in Outlook and Teams, and connect it to the Dynamics 365 Sales environment

### Conduct post-sale follow-up manually in Dynamics 365 Supply Chain Management (85.55.600.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

To use these features: You need Dynamics 365 Sales Premium and Copilot for Microsoft 365 licenses. Admins must configure Copilot access in Outlook and Teams, and connect it to the Dynamics 365 Sales environment

### Conduct post-sale follow-up manually in Dynamics 365 Sales (85.55.600.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Orchestrate new-customer onboarding with Copilot Cowork (85.55.600.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Account teams use Copilot Cowork to onboard a new customer in one coordinated run, updating customer records, setting up a workspace in Teams and SharePoint, drafting welcome communications, scheduling kickoff meetings, and preparing adoption materials. The account team reviews each action before Cowork sends or creates anything.

## Conduct upsell, cross sell or repeat sale prompt (85.55.700.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- Functional area: Business process catalog > Prospect to quote

### Conduct upsell, cross sell, or repeat sale prompt in Dynamics 365 Supply Chain Management (85.55.700.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

#### Create and maintain up-sell and cross-sell conditions in Dynamics 365 Supply Chain Management (85.55.700.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Up-sell/cross-sell > Conditions
- Menu item: $mi=Display:MCRUpSellVarCondition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Create reusable conditions that identify when a recommendation is relevant. Ask which observable facts should trigger a suggestion, where trusted values originate, and how missing or changed data is handled. Listen for hard-coded values, duplicate conditions, unsupported assumptions, and recommendations appearing for the wrong customers or products.

Test cases:

- `85.55.700.100.100.100` Create an up-sell and cross-sell condition — Execute the profile-grounded create procedure.
- `85.55.700.100.100.200` View an up-sell and cross-sell condition — Execute the profile-grounded read procedure.
- `85.55.700.100.100.300` Delete an up-sell and cross-sell condition — Execute the profile-grounded delete procedure.

#### Add field expressions to an up-sell and cross-sell condition in Dynamics 365 Supply Chain Management (85.55.700.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Up-sell/cross-sell > Conditions
- Menu item: $mi=Display:MCRUpSellVarCondition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Add field-level expressions to a condition using the captured field, type, operand, and value controls. Ask how expressions are combined, which values require governance, and what positive and boundary examples prove the condition. Listen for contradictory expressions, ambiguous operands, frequently changing values, and conditions understood by only one administrator.

Test cases:

- `85.55.700.100.200.100` Add a field expression to a condition — Execute the profile-grounded add procedure.
- `85.55.700.100.200.200` View a field expression on a condition — Execute the profile-grounded read procedure.
- `85.55.700.100.200.300` Remove a field expression from a condition — Execute the profile-grounded remove procedure.

#### Create and maintain up-sell and cross-sell rules in Dynamics 365 Supply Chain Management (85.55.700.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Up-sell/cross-sell > Rules
- Menu item: $mi=Display:MCRUpSellVarRule
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Create rules that combine approved conditions into recommendation logic. Ask what combination of facts makes a recommendation useful, how competing suggestions are prioritized, and who approves the commercial logic. Listen for excessive prompts, rules that never fire, unreadable nested expressions, duplicates, obsolete products, and sales users routinely dismissing suggestions.

Test cases:

- `85.55.700.100.300.100` Create an up-sell and cross-sell rule — Execute the profile-grounded create procedure.
- `85.55.700.100.300.200` View an up-sell and cross-sell rule — Execute the profile-grounded read procedure.
- `85.55.700.100.300.300` Delete an up-sell and cross-sell rule — Execute the profile-grounded delete procedure.
- `85.55.700.100.300.400` Test rule — Execute the profile-grounded named action procedure.

#### Add conditions to an up-sell and cross-sell rule in Dynamics 365 Supply Chain Management (85.55.700.100.400)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Up-sell/cross-sell > Rules
- Menu item: $mi=Display:MCRUpSellVarRule
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Add condition references and logical structure to a rule. Ask how conditions should be grouped, what precedence is intended, and which examples prove all, some, or none of the conditions. Listen for contradictory logic, unmatched parentheses, ambiguous AND/OR relationships, duplicate condition references, and expressions no longer aligned with commercial policy.

Test cases:

- `85.55.700.100.400.100` Add a condition to an up-sell and cross-sell rule — Execute the profile-grounded add procedure.
- `85.55.700.100.400.200` View a condition on an up-sell and cross-sell rule — Execute the profile-grounded read procedure.
- `85.55.700.100.400.300` Remove a condition from an up-sell and cross-sell rule — Execute the profile-grounded remove procedure.

#### Create and maintain up-sell and cross-sell variables in Dynamics 365 Supply Chain Management (85.55.700.100.500)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Up-sell/cross-sell > Variables
- Menu item: $mi=Display:MCRUpSellVarSys
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Create the variables evaluated by up-sell and cross-sell logic. Ask which stable business facts are required, who owns the source fields, and how data-model changes are governed. Listen for duplicate variables, unclear technical names, unreliable source values, and rules that break when fields change.

Test cases:

- `85.55.700.100.500.100` Create an up-sell or cross-sell variable — Create one row using only the captured New action and four captured grid controls.
- `85.55.700.100.500.200` View an up-sell or cross-sell variable — Read the four captured controls on an existing variable row.
- `85.55.700.100.500.300` Delete an up-sell or cross-sell variable — Invoke the exact captured Delete action and stop before any uncaptured confirmation surface.

### Conduct upsell, cross sell, or repeat sale manually in Dynamics 365 Sales (85.55.700.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Conduct upsell, cross sell, or repeat sale in Dynamics 365 Copilot for Sales (85.55.700.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Identify expansion and upsell opportunities with Copilot Cowork (85.55.700.400)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Account managers use Copilot Cowork to find growth potential across their book of business by combining CRM data, account history, and customer communications. Cowork produces the rationale, recommended next action, and pitch inputs for each opportunity for the account manager to review.

## Nurture trust relationship regularly with customer (85.55.800.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management; Copilot Cowork
- Functional area: Business process catalog > Prospect to quote

### Maintain relationship notes manually in Dynamics 365 Supply Chain Management (85.55.800.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Prepare renewal and quarterly business review packages with Copilot Cowork (85.55.800.200)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Account managers use Copilot Cowork to build renewal and quarterly business review packages from usage, support history, pipeline, relationship history, and earlier materials. Cowork drafts the presentation and supporting notes in PowerPoint and Word for the account manager to review before the customer meeting.
