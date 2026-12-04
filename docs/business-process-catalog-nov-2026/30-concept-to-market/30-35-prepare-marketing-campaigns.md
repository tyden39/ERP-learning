# Prepare marketing campaigns (30.35.000.000)

End-to-end process: **Concept to market** (30.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Commerce; Copilot Cowork; Microsoft 365 Copilot
- Functional area: Business process catalog > Concept to market


## Identify campaign audiences (30.35.100.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Identify target audience with segments using Dynamics 365 Customer Insights - Data (30.35.100.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Insights Data
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Create static segments in Dynamics 365 Customer Insights - Journeys (30.35.100.125)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Create dynamic segments in Dynamics 365 Customer Insights - Journeys (30.35.100.150)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Import contacts into segments in Dynamics 365 Customer Insights - Journeys (30.35.100.175)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Conduct competitive analysis using Dynamics 365 Customer Insights - Data (30.35.100.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Customer Insights Data
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Identify targets using advanced find in Dynamics 365 customer engagement apps (30.35.100.225)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Leverage Copilot for Customer Insights - Data to create segments (30.35.100.250)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Customer Insights Data
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Leverage Copilot for Customer Insights - Journeys to create segments (30.35.100.275)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Use campaigns to identify targets in Microsoft Dynamics 365 Supply Chain Management (30.35.100.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaign targets
- Menu item: smmCampaignTargetTable
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

#### Define campaign targets (Use campaigns to identify targets in Microsoft Dynamics 365 Supply Chain Management) (30.35.100.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Campaigns > Campaign targets
- Menu item: smmCampaignTargetTable
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

On the Campaign target page, perform the work that backs "Use campaigns to identify targets in Microsoft Dynamics 365 Supply Chain Management".

Test cases:

- `30.35.100.300.100.100` Create a Campaign target record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.35.100.300.100.200` View a Campaign target record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.35.100.300.100.400` Delete a Campaign target record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain campaign group values in Dynamics 365 Supply Chain Management (30.35.100.300.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Compaigns > Compaign group
- Menu item: $mi=Display:smmCampaignGroup
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Create and maintain the group values used to classify campaigns. Ask campaign owners which stable categories support reporting and ownership, who governs the list, and how obsolete groups are retired without changing historical meaning. Listen for duplicate categories, one-off values, inconsistent assignments, and reports that combine unlike campaigns.

Test cases:

- `30.35.100.300.200.100` Create a campaign group — Use the captured New action and grid controls to enter one campaign group row. No uncaptured Save or confirmation action is asserted.
- `30.35.100.300.200.200` View a campaign group — Read the captured fields on an existing campaign group row without changing it.
- `30.35.100.300.200.300` Delete a campaign group — Invoke the exact captured Delete action for a selected campaign group row and stop before any uncaptured confirmation surface.

#### Create and maintain campaign types values in Dynamics 365 Supply Chain Management (30.35.100.300.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Campaigns > Compaign types
- Menu item: $mi=Display:smmCampaignTypeGroup
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Create and maintain the type values used to classify campaigns. Ask marketing and sales stakeholders which stable campaign purposes must be distinguished, who owns naming, and how retired values remain understandable on historical campaigns. Listen for overlapping types, temporary campaign names used as types, inconsistent selection, and fragmented reporting.

Test cases:

- `30.35.100.300.300.100` Create a campaign type — Use the captured New action and grid controls to enter one campaign type row. No uncaptured Save or confirmation action is asserted.
- `30.35.100.300.300.200` View a campaign type — Read the captured fields on an existing campaign type row without changing it.
- `30.35.100.300.300.300` Delete a campaign type — Invoke the exact captured Delete action for a selected campaign type row and stop before any uncaptured confirmation surface.

#### Create and maintain reasons canceled values in Dynamics 365 Supply Chain Management (30.35.100.300.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Compaigns > Reasons canceled
- Menu item: $mi=Display:smmCampaignReasonGroup
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Create and maintain controlled reasons that explain why campaigns are canceled. Ask which causes require management action, how cancellation differs from completion or postponement, and who reviews trends. Listen for free-text explanations, excessive use of Other, duplicate reasons, and campaigns canceled without a consistent reason.

Test cases:

- `30.35.100.300.400.100` Create a reason canceled — Use the captured New action and grid controls to enter one reason canceled row. No uncaptured Save or confirmation action is asserted.
- `30.35.100.300.400.200` View a reason canceled — Read the captured fields on an existing reason canceled row without changing it.
- `30.35.100.300.400.300` Delete a reason canceled — Invoke the exact captured Delete action for a selected reason canceled row and stop before any uncaptured confirmation surface.

### Use Audience Targeting in Microsoft Advertising (30.35.100.325)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

## Develop campaign themes and messages (30.35.200.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365 Copilot
- Functional area: Business process catalog > Concept to market

### Generate ideas using Microsoft 365 Copilot (30.35.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365; Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://support.microsoft.com/microsoft-365-copilot/create-content-using-microsoft-365-copilot-chat
https://support.microsoft.com/microsoft-365-copilot/draft-content-with-microsoft-365-copilot-chat-and-copilot-pages

### Plan and document consistent messaging using Microsoft 365 (30.35.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Collaborate on campaign themes and messages using Microsoft Teams (30.35.200.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Generate ideas using Microsoft Whiteboard (30.35.200.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

## Create marketing material (30.35.300.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- Functional area: Business process catalog > Concept to market

### Create marketing materials using Microsoft 365 (30.35.300.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Create marketing materials by leveraging Copilot for Customer Insights - Journeys (30.35.300.125)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Import marketing materials into Dynamics 365 Customer Insights - Journeys (30.35.300.150)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Create email templates in Dynamics 365 customer engagement apps (30.35.300.175)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

#### Create and manage document templates in customer engagement apps (30.35.300.175.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System Settings
- Products: Sales
- Menu path: System Settings > Templates  >  Document Templates
- Menu item: PowerPlatformAdminCenter
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Create and manage document templates in customer engagement apps using the Microsoft Learn task-guide sequence for System Settings > Templates  >  Document Templates. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `30.35.300.175.410.100` Create document template — Create document template using the Microsoft Learn task-guide sequence for System Settings > Templates  >  Document Templates. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and manage email signatures in customer engagement apps (30.35.300.175.420)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: System Settings
- Products: Sales
- Menu path: System Settings > Templates  >  Email signatures
- Menu item: PowerPlatformAdminCenter
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Create and manage email signatures in customer engagement apps using the Microsoft Learn task-guide sequence for System Settings > Templates  >  Email signatures. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `30.35.300.175.420.100` Create email signature — Create email signature using the Microsoft Learn task-guide sequence for System Settings > Templates  >  Email signatures. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and manage email templates in customer engagement apps (30.35.300.175.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System Settings
- Products: Sales
- Menu path: System Settings > Templates > Email templates
- Menu item: PowerPlatformAdminCenter
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

Create and manage email templates in customer engagement apps using the Microsoft Learn task-guide sequence for System Settings > Templates > Email templates. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `30.35.300.175.430.100` Create email template — Create email template using the Microsoft Learn task-guide sequence for System Settings > Templates > Email templates. Steps are transcribed from the cited Learn page and kept within the page boundary.

### Create video content using Microsoft Clipchamp (30.35.300.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Create images using Microsoft Designer (30.35.300.225)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Create content using Microsoft 365 Copilot (30.35.300.250)

- Work item type: Scenario
- Type: Setup
- Status: 30 - Updated
- Products: Microsoft 365; Microsoft 365 Copilot
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://support.microsoft.com/word/copilot/draft-and-add-content-with-copilot-in-word
https://support.microsoft.com/powerpoint/copilot/create-a-new-presentation-with-copilot-in-powerpoint
https://support.microsoft.com/microsoft-365-copilot/create-content-using-microsoft-365-copilot-chat

### Create marketing materials by leveraging templates from Microsoft Create (30.35.300.275)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Create marketing materials by using Ad Creation Tools in Microsoft Advertise (30.35.300.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Produce and activate campaign assets with Copilot Cowork (30.35.300.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Marketing teams use Copilot Cowork to turn a campaign brief into the required assets, such as Word documents, PowerPoint decks, and email copy, and to route drafts to reviewers through Outlook and Teams. Cowork keeps a tracker of open items and notifies owners when final versions are saved, with the marketer approving each message before it is sent.

### Generate item marketing text using Copilot in Dynamics 365 Business Central (30.35.300.500)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Business Central
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/business-central/item-marketing-text
https://learn.microsoft.com/dynamics365/business-central/ai-overview

Product and marketing staff use Copilot in Dynamics 365 Business Central to generate marketing text for items from their attributes, description, and category, with options for tone, format, and emphasis. They review and edit the suggested text on the item card before saving it for use in online stores such as Shopify or in customer communications.

## Plan events (30.35.500.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Plan events using Dynamics 365 Customer Insights - Journeys (30.35.500.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Plan events using Power Pages (30.35.500.125)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Pages
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Plan events using LinkedIn Events (30.35.500.150)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Other
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Plan events using Microsoft Teams (30.35.500.175)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Plan events using Microsoft 365 (30.35.500.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Plan events using Microsoft Planner (30.35.500.225)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Plan events using Microsoft Forms (30.35.500.250)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Plan events using Microsoft SharePoint (30.35.500.275)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: SharePoint
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

## Develop loyalty programs (30.35.600.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Develop loyalty programs with Dynamics 365 Commerce (30.35.600.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Develop loyalty program communication and integration strategy with Dynamics 365 Customer Insights - Data (30.35.600.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Insights Data
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

### Develop loyalty program communication and integration strategy with Dynamics 365 Customer Insights - Journeys (30.35.600.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Customer Insights Journey
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

## Comply with customer data regulations (30.35.700.000)

- Work item type: Process
- Type: Governance
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Concept to market

### Manage customer opt in with customer engagement apps (30.35.700.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Manage customer opt in with finance and operations apps (30.35.700.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Finance
- Menu path: Sales and marketing > Relationships > Contacts
- Menu item: smmContactsListPage
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

#### Manage customer opt-in/consent (Manage customer opt in with finance and operations apps) (30.35.700.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Sales and marketing > Relationships > Contacts
- Menu item: smmContactsListPage
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

On the Contacts page, perform the work that backs "Manage customer opt in with finance and operations apps".

Test cases:

- `30.35.700.200.100.100` Create a Contacts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `30.35.700.200.100.200` View a Contacts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `30.35.700.200.100.300` Update a Contacts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `30.35.700.200.100.400` Delete a Contacts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Create website for campaigns (30.35.800.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Power Pages; Commerce
- Functional area: Business process catalog > Concept to market

### Create website for campaigns with Power Pages (30.35.800.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Pages
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation

### Enrich product detail pages using Copilot in Dynamics 365 Commerce site builder (30.35.800.200)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Commerce
- Functional area: Functional areas > Customer experience > Marketing > Marketing automation
- References: https://learn.microsoft.com/dynamics365/commerce/copilot-site-builder

E-commerce and merchandising teams use Copilot in Dynamics 365 Commerce site builder to generate product detail page content from product information such as name, description, attributes, and price. They choose a tone and target audience, review and edit the generated text in content or text block modules, and publish the enriched page.
