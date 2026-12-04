# Identify and qualify leads (85.25.000.000)

End-to-end process: **Prospect to quote** (85.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot; Sales
- APQC: 3.5 Develop and manage sales plans
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/prospect-to-quote-identify-qualify-leads


## Manage lead identification process (85.25.100.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot; Sales
- APQC: 3.5.1 Manage leads/opportunities
- Functional area: Business process catalog > Prospect to quote

### Create leads manually in Dynamics 365 customer engagement apps (85.25.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Create leads manually in Dynamics 365 finance and operations apps (85.25.100.110)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Leads > Leads
- Menu item: smmProcessLeadDefinition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

#### Manage leads (Create leads manually in Dynamics 365 finance and operations apps) (85.25.100.110.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Leads > Leads
- Menu item: smmProcessLeadDefinition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the Lead qualifying process page, perform the work that backs "Create leads manually in Dynamics 365 finance and operations apps".

Test cases:

- `85.25.100.110.100.100` Create a Lead qualifying process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.25.100.110.100.200` View a Lead qualifying process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.25.100.110.100.400` Delete a Lead qualifying process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Review leads based on existing contacts, accounts, opportunities using duplicate detection rules in Dynamics 365 customer engagement apps (85.25.100.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Review leads based on existing contacts, accounts, opportunities using matching suggestion in Dynamics 365 Copilot in sales (85.25.100.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Generate leads from campaigns with Dynamics 365 customer engagement apps (85.25.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Generate leads from events with Dynamics 365 customer insights journey (85.25.100.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Generate leads through cold calls or emails with Dynamics 365 customer engagement apps (85.25.100.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Generate leads from commercial or industry-specific databases with Dynamics 365 customer engagement apps (85.25.100.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Acquire lead from cross selling process with Dynamics 365 customer engagement apps (85.25.100.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Acquire lead from up selling process with Dynamics 365 customer engagement apps (85.25.100.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Configure predictive lead scoring with Dynamics 365 Sales (85.25.100.910)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Configure predictive lead scoring with Dynamics 365 Customer Insight (85.25.100.920)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Integrate LinkedIn Sales Navigator (85.25.100.930)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Enable duplicate lead detection in Dynamics 365 Business Central (85.25.100.940)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Automate prospect outreach using Sales Development agent in Dynamics 365 Sales (85.25.100.950)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/sales/sales-dev-agent/sales-development-agent-overview

Sales teams use the Sales Development agent in Dynamics 365 Sales to run personalized prospect outreach and respond to replies in multiple languages, working within Microsoft Teams. Once started, the agent works through assigned prospects on its own and hands engaged prospects to sellers for follow-up.

### Research and contact leads using the Sales agent in Microsoft 365 Copilot (85.25.100.960)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/microsoft-sales-copilot/sales-agent-overview

Sellers use the Sales agent in Microsoft 365 Copilot to find leads in their CRM, research each lead's company and recent news, and generate personalized outreach emails. Sellers review and send the outreach from within Microsoft 365, so prospecting takes less manual research.

## Qualify and disqualify leads (85.25.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 3.5.1.3 Validate and qualify leads/opportunities
- Functional area: Business process catalog > Prospect to quote

### Prioritize leads using predictive scores in Dynamics 365 Sales (85.25.200.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Qualify and disqualify leads using Sales Qualification Agent (SQA) in Dynamics 365 Sales (85.25.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Operations > Production > Manufacturing quality
- References: Sales Qualification Agent overview | Microsoft Learn
[https://learn.microsoft.com/en-us/dynamics365/sales/sales-qualification-agent]

### Qualify or disqualify leads manually based on budget, order size, and frequency of purchase with Dynamics 365 customer engagement apps (85.25.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Qualify or disqualify leads manually in person meeting or phone call engagement level with Dynamics 365 customer engagement apps (85.25.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Qualify or disqualify leads manually based on immediate intent to purchase and ability to pay with Dynamics 365 customer engagement apps (85.25.200.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Qualify or disqualify leads manually using frameworks like BANT (Budget, Authority, Need, Timeline)  with Dynamics 365 customer engagement apps (85.25.200.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Configure the process for marketing qualified leads (MQL) and sales accepted leads from Dynamics 365 Customer Insights Journeys (85.25.200.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

### Reopen leads in Dynamics 365 customer engagement apps (85.25.200.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

#### Reopen leads in Dynamics 365 customer engagement apps (85.25.200.800.100)

- Work item type: System process
- Status: 10 - New
- Module: Sales
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel

System process proposal for the Reopen Lead capability: configure or invoke the named flow, surface the command, and record/view the reopen reason and date. The exact target CE surfaces require profile confirmation.

Test cases:

- `85.25.200.800.100.100` Create reopen lead workflow in Dynamics 365 customer engagement apps — Test type: Create/Named operation. The reference describes a selected-lead flow named Reopen Lead that updates the lead to Open with the Reopened status reason and records the supplied reason and current timestamp.
- `85.25.200.800.100.200` View reopened lead history in Dynamics 365 customer engagement apps — Test type: Read. View the reopened lead reason and date. The source proposes lead columns new_reopenreason and new_reopeneddate; exact form placement and current field availability need confirmation.
- `85.25.200.800.100.300` Update reopened lead status in Dynamics 365 customer engagement apps — Test type: Named action. The Reopen Lead flow is described as setting lead state to Open, status reason to Reopened, date to the current timestamp, and reason from its input; live UI behavior was not executed.

### Qualify or disqualify leads manually in Dynamics 365 Supply Chain Management (85.25.200.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Leads > Leads
- Menu item: smmProcessLeadDefinition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

#### Manage leads (Qualify or disqualify leads manually in Dynamics 365 Supply Chain Management) (85.25.200.900.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Leads > Leads
- Menu item: smmProcessLeadDefinition
- Functional area: Functional areas > Customer experience > Sales execution > Sales funnel
- References: https://learn.microsoft.com/dynamics365/supply-chain/inventory/capa-set-up-case-components

On the Lead qualifying process page, perform the work that backs "Qualify or disqualify leads manually in Dynamics 365 Supply Chain Management".

Test cases:

- `85.25.200.900.100.100` Create a Lead qualifying process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.25.200.900.100.200` View a Lead qualifying process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.25.200.900.100.400` Delete a Lead qualifying process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
