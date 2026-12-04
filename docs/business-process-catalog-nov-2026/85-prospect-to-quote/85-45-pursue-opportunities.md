# Pursue opportunities (85.45.000.000)

End-to-end process: **Prospect to quote** (85.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot; Sales
- APQC: 3.5 Develop and manage sales plans
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/prospect-to-quote-pursue-opportunities-overview


## Identify opportunity (85.45.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.1.2 Identify/receive leads/opportunities
- Functional area: Business process catalog > Prospect to quote

### Create opportunities or qualify leads manually with Dynamics 365 customer engagement apps (85.45.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Prioritize opportunity based on goals, KPIs, and forecasts in Dynamics 365 Sales (85.45.100.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Create or edit opportunities manually in Dynamics 365 Business Central (85.45.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Create opportunities or qualify leads manually in Dynamics 365 Supply Chain Management (85.45.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Leads > Leads
- Menu item: smmProcessLeadDefinition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

#### Manage leads (Create opportunities or qualify leads manually in Dynamics 365 Supply Chain Management) (85.45.100.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Leads > Leads
- Menu item: smmProcessLeadDefinition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the Lead qualifying process page, perform the work that backs "Create opportunities or qualify leads manually in Dynamics 365 Supply Chain Management".

Test cases:

- `85.45.100.400.100.100` Create a Lead qualifying process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.100.400.100.200` View a Lead qualifying process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.100.400.100.400` Delete a Lead qualifying process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Capture rental opportunities in Dynamics 365 Supply Chain Management (85.45.100.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Capture prospective rental demand, customer, job site, equipment, timing, and commercial context as an opportunity.

## Manage opportunity process (85.45.200.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Sales
- APQC: 3.5.1 Manage leads/opportunities
- Functional area: Business process catalog > Prospect to quote

### Monitor the customer’s progress through a pipeline focused on needs, price and logistics in Dynamics 365 Sales (85.45.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Monitor the opportunity’s progress in a fast-moving, automated pipeline in Dynamics 365 Sales (85.45.200.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Monitor the prospect’s progress through a structured pipeline in Dynamics 365 Sales (85.45.200.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Encourage the customer to finalize a purchase with fast and targeted actions in Dynamics 365 Sales (85.45.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Provide competitive pricing and terms to move the prospect toward a commitment in Dynamics 365 Sales (85.45.200.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Provide the information to quickly secure the sale and manage risks in Dynamics 365 Sales app (85.45.200.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Push the prospect to act immediately using urgency tactics in Dynamics 365 Sales. (85.45.200.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Manage rental opportunities in Dynamics 365 Supply Chain Management (85.45.200.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Configure sales stages in Dynamics 365 Business Central (85.45.200.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Monitor and manually maintain opportunities in Dynamics 365 Supply Chain Management (85.45.200.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales pipeline > Opportunities
- Menu item: smmOpportunitiesListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning

#### Manage opportunities (Monitor and manually maintain opportunities in Dynamics 365 Supply Chain Management) (85.45.200.900.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales pipeline > Opportunities
- Menu item: smmOpportunitiesListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning

On the All opportunities page, perform the work that backs "Monitor and manually maintain opportunities in Dynamics 365 Supply Chain Management".

Test cases:

- `85.45.200.900.100.100` Create a All opportunities record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.200.900.100.200` View a All opportunities record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.200.900.100.300` Update a All opportunities record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.200.900.100.400` Delete a All opportunities record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain opportunity reason values in Dynamics 365 Supply Chain Management (85.45.200.900.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Opportunities > Reason
- Menu item: $mi=Display:smmQuotationReasonGroup
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Create and maintain the reason values exposed on the opportunity Reason setup grid. Use governed reason codes and descriptions, and review existing use before invoking Delete.

Test cases:

- `85.45.200.900.200.100` Create a reason — Use the captured New action and grid controls to enter one reason row. No uncaptured Save or confirmation action is asserted.
- `85.45.200.900.200.200` View a reason — Read the captured fields on an existing reason row without changing it.
- `85.45.200.900.200.300` Delete a reason — Invoke the exact captured Delete action for a selected reason row and stop before any uncaptured confirmation surface.

### Act on at-risk commit deals with Sales for Cowork (85.45.200.910)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Sellers and sales managers use Copilot Cowork with the Sales for Cowork plugin to find committed deals that need attention, understand why they are stalled, and see what changed since the last review. Cowork recommends the action most likely to advance each deal, which the seller reviews before acting.

### Build opportunity-specific competitive positioning with Sales for Cowork (85.45.200.920)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Sellers use Copilot Cowork with the Sales for Cowork plugin to map a customer's decision criteria to approved competitive content for a specific opportunity. Cowork drafts deal-specific positioning and talking points that the seller reviews before using them with the customer.

### Assess deal risk and prioritize opportunities using Sales Opportunity Agent in Dynamics 365 Sales (85.45.200.930)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/sales/use-sales-opportunity-agent

Sellers use the Sales Opportunity Agent in Dynamics 365 Sales to identify high-value and at-risk opportunities. The agent's research shows deal importance and risk, recent updates, recommended actions, stakeholders, and competitors, so sellers can focus on the deals that matter most and address risks early.

### Prioritize seller actions using recommended actions in Dynamics 365 Sales (85.45.200.940)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/sales/recommended-actions-overview

Sellers use recommended actions in Dynamics 365 Sales to see a prioritized list of tasks for their leads and opportunities in one place. The list combines suggestions from agents such as the Sales Opportunity Agent, Sales Qualification Agent, and Data Enrichment Agent, so sellers act on the most valuable work first.

### Qualify rental demand and equipment requirements in Dynamics 365 Supply Chain Management (85.45.200.950)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

Qualify the customer need, rental period, equipment class, availability constraints, services, and next commercial action.

## Nurture opportunities and finalize the sale (85.45.300.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot; Sales
- APQC: 3.5.1 Manage leads/opportunities
- Functional area: Business process catalog > Prospect to quote

### Nurture trust relation and demonstrate value (85.45.300.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Prepare proposal and accomodate it during alignment phase (85.45.300.200)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/sales-marketing/tasks/create-edit-sales-quotations

### Conduct discovery meetings, share tailored content, maintain regular follow-ups (85.45.300.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Assign tasks or activities of tasks to opportunities in Dynamics 365 Business Central (85.45.300.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Develop and present a customized solution (85.45.300.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Refine the deal terms to reach a mutual agreement (85.45.300.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Finalize the sale by converting the opportunity into a quote or closing it as a lost opportunity with Dynamics 365 Sales (85.45.300.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Close opportunities as won or lost in Dynamics 365 Business Central (85.45.300.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Win opportunities using the Sales Close Agent in Dynamics 365 Sales (85.45.300.625)

- Work item type: Scenario
- Type: Transactional
- Status: 30 - Updated
- Products: Sales
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: Sales Close Agent overview (preview) | Microsoft Learn
[https://learn.microsoft.com/en-us/dynamics365/sales/sales-close-agent]
https://learn.microsoft.com/dynamics365/sales/sales-close-agent

### Maintain the relationship to ensure satisfaction and future opportunities (85.45.300.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales pipeline > Opportunities
- Menu item: smmOpportunitiesListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning

#### Manage opportunities (Maintain the relationship to ensure satisfaction and future opportunities) (85.45.300.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Sales pipeline > Opportunities
- Menu item: smmOpportunitiesListPage
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/master-planning/planning-optimization/quotation-planning

On the All opportunities page, perform the work that backs "Maintain the relationship to ensure satisfaction and future opportunities".

Test cases:

- `85.45.300.700.100.100` Create a All opportunities record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.300.700.100.200` View a All opportunities record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.300.700.100.300` Update a All opportunities record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.45.300.700.100.400` Delete a All opportunities record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Provide demonstration equipment to prospective customers in Dynamics 365 Supply Chain Management (85.45.300.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Prepare for customer meetings and follow up with Sales for Cowork (85.45.300.800)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Sellers use Copilot Cowork with the Sales for Cowork plugin to prepare for a customer meeting from prior commitments, CRM records, email, and meeting history. After the meeting, Cowork captures decisions and commitments and drafts the follow-up email and tasks, which the seller reviews before anything is sent.

### Orchestrate a proposal pursuit with Copilot Cowork (85.45.300.900)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Sales teams use Copilot Cowork to coordinate a proposal pursuit across Outlook, Teams, Word, and PowerPoint, gathering inputs, pricing, and proof points and scheduling legal and security reviews. Cowork assembles the proposal package, tracks approvals, and drafts follow-up communications for the team to review before they are sent.

### Prepare for customer meetings using Copilot in Dynamics 365 Sales (85.45.300.910)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/sales/copilot-stay-ahead
https://learn.microsoft.com/dynamics365/sales/copilot-overview

Sellers use Copilot in Dynamics 365 Sales to prepare for upcoming customer meetings with a summary of the related opportunity, recent changes, notes, and open tasks. Copilot also helps draft follow-up email so sellers can act quickly on what was discussed.

### Work customer email and meetings with CRM insights using the Sales agent in Microsoft 365 Copilot (85.45.300.920)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-sales-copilot/introduction

Sellers use the Sales agent in Microsoft 365 Copilot to work customer email and meetings in Outlook and Teams with CRM context. The agent summarizes email with CRM insights, drafts replies, prepares meeting briefings and recaps, and suggests follow-up tasks that sellers can save to the CRM.

### Create a customized sales pitch with Microsoft 365 Copilot (85.45.300.930)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://support.microsoft.com/powerpoint/copilot/create-a-new-presentation-with-copilot-in-powerpoint
https://adoption.microsoft.com/scenario-library/sales/

Sellers use Microsoft 365 Copilot to draft a tailored sales pitch from customer research, product content, and proof points. Copilot in Word and PowerPoint helps turn the material into a pitch document or presentation that the seller refines before meeting the customer.

## Develop customer business cases (85.45.400.000)

- Work item type: Process
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/dynamics365/guidance/business-processes/prospect-to-quote-pursue-opportunities-overview

Develop customer business cases covers building a value case that justifies a purchase for the customer, checking its assumptions, routing it for internal and customer review, and tracking follow-up. Scenarios include composing and routing a business case with Copilot Cowork and the Sales for Cowork plugin.

### Build and route a customer value case with Sales for Cowork (85.45.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Sellers use Copilot Cowork with the Sales for Cowork plugin to compose a decision-ready business case from customer data, deal history, and value drivers. Cowork checks key assumptions, routes the draft for review, and tracks follow-up items, with the seller approving each step before it is shared.
