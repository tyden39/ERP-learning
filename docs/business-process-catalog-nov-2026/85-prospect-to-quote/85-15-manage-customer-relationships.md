# Manage customer relationships (85.15.000.000)

End-to-end process: **Prospect to quote** (85.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Sales
- APQC: 3.5 Develop and manage sales plans
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/Dynamics365/guidance/business-processes/prospect-to-quote-manage-customer-relationships

Strong customer relationship management requires collaboration across Sales, Service, Marketing, and Operations to maximize customer lifetime value.

Effective customer relationship management starts when Sales classifies and documents new customer accounts. Prospects can be nurtured so that they become clients. Sales is also responsible for structuring customer hierarchies to represent organizational relationships. Account managers and cross-functional teams are assigned to manage key accounts and develop growth strategies.

As customers begin engaging, Customer Service provides ongoing support across channels such as email, chat, phone, and in person. Service agents have access to the full customer history and can therefore deliver personalized experiences. Marketing creates segmented customer journeys to guide customers through educational touchpoints. Operations fulfills orders and returns.

Throughout the customer lifecycle, teams track satisfaction metrics and loyalty through surveys and interaction analysis. This data helps identify upsell opportunities and prevent churn. Dynamics 365 empowers teams to work together seamlessly and gain unified visibility into all customer interactions. Proactive relationship management is vital for maximizing lifetime value, profitability, and traceability.


## Maintain contacts and accounts (85.15.100.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Sales
- APQC: 3.5.2 Manage customers and accounts
- Functional area: Business process catalog > Prospect to quote

### Configure contact reference data in Dynamics 365 Supply Chain Management (85.15.100.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service delivery

#### Configure contact character values in Dynamics 365 Supply Chain Management (85.15.100.010.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Contacts > Character
- Menu item: &mi=Display:smmCharacterGroup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Sales and marketing > Setup > Contacts > Character for the parent scenario.

Test cases:

- `85.15.100.010.010.100` Create contact character value — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.010.010.200` View contact character value — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.010.010.300` Delete contact character value — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure contact person titles in Dynamics 365 Supply Chain Management (85.15.100.010.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Contacts > Contact person titles
- Menu item: &mi=Display:smmJobTitles
- Functional area: Functional areas > Operations > Service operations > Service delivery

Configure and maintain Sales and marketing > Setup > Contacts > Contact person titles for the parent scenario.

Test cases:

- `85.15.100.010.020.100` View contact person title — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure relation types in Dynamics 365 Supply Chain Management (85.15.100.010.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Prospects > Relation types
- Menu item: smmBusRelTypeGroup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Relation types classify the business relationship represented by a prospect. Sales and marketing administrators establish the available values before prospect creation so each new prospect can be identified consistently, with common concepts including customer, vendor, new, imported, qualified, or not qualified. The default relation type in Sales and marketing parameters can be proposed when a prospect is created, but users should still understand when another type is appropriate. Define types around meaningful relationship states or roles, avoid overlapping values, and document how a prospect moves between them. Review the default and existing usage when sales policy changes. Validate representative prospect creation and confirm that the proposed value and available alternatives support the intended process. Questions to ask include what business relationship distinctions change ownership or follow-up, when a prospect changes type, and who may override the default. Listen for indicators such as most prospects retaining an inaccurate default, qualification stored in notes, duplicate types with different names, or teams confusing relationship type with prospect status. Owner mapping requires review before publication.

Test cases:

- `85.15.100.010.610.100` Create relation types — Create procedure for relation types using the cached Relation types form profile.
- `85.15.100.010.610.200` Delete relation types — Delete procedure for relation types using the cached Relation types form profile.

#### Review line of business in Dynamics 365 Supply Chain Management (85.15.100.010.620)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Statistics > Line of business
- Menu item: CustLineOfBusiness
- Functional area: Functional areas > Operations > Service operations > Service delivery

Line of business codes classify customers or vendors by an industry or economic-activity grouping in Dynamics 365 Supply Chain Management. Master-data administrators create a code and description for each approved classification, then apply it consistently where business partners must be analyzed by sector. The organization may align values with an external standard or use an internal structure, but the governing source, level of detail, and ownership should be explicit. Avoid parallel codes for the same industry, ambiguous abbreviations, and changes that make historical reporting misleading. Coordinate assignments with customer and vendor onboarding, segmentation, compliance, and reporting processes. Validate representative organizations and confirm that users can distinguish neighboring classifications without relying on informal knowledge. Questions to ask include which external or internal standard governs sector reporting, how organizations with several activities are classified, and who approves reclassification. Listen for indicators such as different codes for the same industry, missing classifications, acquisitions changing a partner's primary activity, regulatory reporting needs, or mappings maintained separately in spreadsheets. Owner mapping requires review before publication.

Test cases:

- `85.15.100.010.620.100` View line of business — Read procedure for line of business using the cached Line of business form profile.

#### Review statistics group in Dynamics 365 Supply Chain Management (85.15.100.010.630)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Statistics > Statistics group
- Menu item: CustStatGroup
- Functional area: Functional areas > Operations > Service operations > Service delivery

Statistics groups define reusable customer classifications for inquiries, reports, and sales analysis in Dynamics 365 Supply Chain Management. Sales or master-data administrators create a group code and description for each stable population that the organization needs to compare, then assign the appropriate group to customer records. Design groups around a clear analytical purpose rather than duplicating geography, customer group, line of business, or another existing attribute. Use mutually understandable names, document ownership, and establish how new customers are classified and how exceptions are corrected. Preserve historical interpretation when a group is retired or reorganized, because changing its meaning can distort trends. Validate representative customers and confirm the group produces the intended inquiry or report population. Questions to ask include which customer populations management compares, how assignment decisions are made, and who monitors completeness. Listen for indicators such as catch-all groups, many unassigned customers, duplicate segmentation schemes, manual report mappings, or statistics that change because a code was repurposed rather than because customer behavior changed. Owner mapping requires review before publication.

Test cases:

- `85.15.100.010.630.100` View statistics group — Read procedure for statistics group using the cached Statistics group form profile.

### Run due diligence check on contact by autonomous agent in Dynamics 365 customer engagement apps (85.15.100.100)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Functional area: Functional areas > Operations > Production > Manufacturing quality

### Run due diligence check on account by autonomous agent in Dynamics 365 customer engagement apps (85.15.100.200)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Functional area: Functional areas > Operations > Production > Manufacturing quality

### Approve sensitive data change in Dynamics 365 customer engagement apps (85.15.100.300)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

### Approve sensitive data change in Dynamics 365 finance and operations app (85.15.100.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Relationships > Contacts
- Menu item: smmContactsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

#### Maintain contacts and accounts (Approve sensitive data change in Dynamics 365 finance and operations app) (85.15.100.400.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Relationships > Contacts
- Menu item: smmContactsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

On the Contacts page, perform the work that backs "Approve sensitive data change in Dynamics 365 finance and operations app".

Test cases:

- `85.15.100.400.100.100` Create a Contacts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.400.100.200` View a Contacts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.400.100.300` Update a Contacts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.400.100.400` Delete a Contacts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage (create, update, delete) contacts and account with Dynamics 365 customer engagement apps (85.15.100.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

#### Create and review accounts in Dynamics 365 Sales (85.15.100.500.100)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Products: Sales
- Menu path: Sales Hub > Sales > Customers > Accounts
- Menu item: account
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Create an account from Accounts in Sales Hub and review the account list. On Summary, supply Account Name and, when needed, Phone. Parent Account is optional for a standalone account; maintaining parent-child relationships belongs to the customer hierarchy process. Questions to ask include how teams decide when an organization needs its own account, who supplies its trading name and contact number, and how conflicting organization details are resolved. Listen for indicators such as duplicate organization names, shared telephone numbers across branches, and inconsistent ownership of customer records.

Test cases:

- `85.15.100.500.100.100` Create a standalone account in Dynamics 365 Sales — Prerequisites: Use a non-production Sales Hub environment and an operator allowed to create accounts. Check that @accountName is unused. Leave Parent Account blank; no parent or contact fixture is required.
- `85.15.100.500.100.200` Review the account list in Dynamics 365 Sales — Prerequisites: Use an operator with account read access. No account fixture is required; an empty list is a valid result and is not proof that the environment has no accounts.

#### Create and review contacts in Dynamics 365 Sales (85.15.100.500.200)

- Work item type: System process
- Type: Master data
- Status: 10 - New
- Products: Sales
- Menu path: Sales Hub > Sales > Customers > Contacts
- Menu item: contact
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Create a contact from Contacts in Sales Hub and review the contact list. On Summary, Last Name is required; First Name and Email identify the person without forcing an account association. The Account Name customer lookup is optional and its polymorphic paths require separate verification before association tests are added. Questions to ask include how teams distinguish people with similar names, which address is appropriate for business correspondence, and who resolves conflicting contact details. Listen for indicators such as shared mailboxes, contacts working with several organizations, and incomplete names received from source systems.

Test cases:

- `85.15.100.500.200.100` Create a standalone contact in Dynamics 365 Sales — Prerequisites: Use a non-production Sales Hub environment and an operator allowed to create contacts. Check the fictional contact values for collisions. Leave Account Name blank. No account prerequisite is assumed.
- `85.15.100.500.200.200` Review the contact list in Dynamics 365 Sales — Prerequisites: Use an operator with contact read access. An empty My Active Contacts list is valid and is not proof that the organization has no contacts.

### Manage (create, update, delete) contacts and accounts manually in Dynamics 365 finance and operations app (85.15.100.600)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Accounts receivable > Customers > All customers; Sales and marketing > Relationships > Contacts; Sales and marketing > Relationships > Contacts > All contacts
- Menu item: $mi=CustTableListPage; $mi=mmContactsListPage; smmContactsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

#### Maintain contacts and accounts (Manage (create, update, delete) contacts and accounts manually in Dynamics 365 finance and operations app) (85.15.100.600.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Relationships > Contacts
- Menu item: smmContactsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

On the Contacts page, perform the work that backs "Manage (create, update, delete) contacts and accounts manually in Dynamics 365 finance and operations app".

Test cases:

- `85.15.100.600.010.100` Create a Contacts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.600.010.200` View a Contacts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.600.010.300` Update a Contacts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.600.010.400` Delete a Contacts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Manage customer details (85.15.100.600.100)

- Work item type: System process
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.100.100` Create a customer manually
- `85.15.100.600.100.200` Delete a customer with no transactions
- `85.15.100.600.100.300` [NEG] Delete a customer with transactions
- `85.15.100.600.100.400` Edit customer details
- `85.15.100.600.100.500` Create a customer using a template

#### Manage customer addresses (85.15.100.600.200)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.200.100` Add a new customer address
- `85.15.100.600.200.200` Edit a customer address
- `85.15.100.600.200.300` Map a customer address
- `85.15.100.600.200.400` Remove a customer address
- `85.15.100.600.200.500` Define the default address for a customer
- `85.15.100.600.200.600` Make future changes to a customer address

#### Manage customer contact information (85.15.100.600.300)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.300.100` Add contact information to a customer
- `85.15.100.600.300.200` Remove contact information from a customer
- `85.15.100.600.300.300` Edit contact information on a customer

#### Manage customer contact person information (85.15.100.600.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.400.100` Add a contact person to a customer
- `85.15.100.600.400.200` Deactivate a contact person
- `85.15.100.600.400.300` Define the default contact persons role for a customer

#### Manage customer bank accounts (85.15.100.600.500)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.500.100` Create a new customer bank account
- `85.15.100.600.500.200` Enable and test a customer bank account for prenotes
- `85.15.100.600.500.300` Deactivate a customer bank account

#### Manage customer document preferences (85.15.100.600.600)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.600.100` Define Summary update settings for a customer
- `85.15.100.600.600.200` Create Advanced notes for a customer
- `85.15.100.600.600.300` Define Print management settings for a customer

#### Manage customer business classifications (85.15.100.600.700)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.700.100` Add business classifications to a customer
- `85.15.100.600.700.200` Remove business classifications to a customer

#### Maintain responsibilities on customers (85.15.100.600.800)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Test cases:

- `85.15.100.600.800.100` Add responsibilities to a customer
- `85.15.100.600.800.200` Remove responsibilities from a customer
- `85.15.100.600.800.300` Edit responsibilities on a customer

#### Manage customers´ LATAM tax and legal attributes (85.15.100.600.850)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Accounts receivable
- Products: Supply Chain Management
- Menu path: Accounts receivable > Customers > All customers
- Menu item: $mi=CustTableListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing customer tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

Test cases:

- `85.15.100.600.850.100` Add a customer´s LATAM tax and legal attributes — Managing customer tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `85.15.100.600.850.200` Edit a customer´s LATAM tax and legal attributes — Managing customer tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

#### Manage contacts´ LATAM tax and legal attributes (85.15.100.600.900)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Relationships > Contacts > All contacts
- Menu item: $mi=mmContactsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing contact tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

Test cases:

- `85.15.100.600.900.100` Add a contact´s LATAM tax and legal attributes — Managing contact tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `85.15.100.600.900.200` Edit a contact´s LATAM tax and legal attributes — Managing contact tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes enable you to capture and maintain country-specific regulatory information, including tax identifications at different levels, permitted transactional fiscal documents, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

### Manage (create, update, delete) contacts and accounts manually in Dynamics 365 Business Central (85.15.100.650)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

### Use dual write to synchronize contacts and accounts between Dynamics 365 customer engagement apps and Dynamics 365 finance and operation apps (85.15.100.700)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

### Review personas and deduplicate contacts in Dynamics 365 customer engagement apps (85.15.100.800)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

### Review personas and deduplicate contacts in Dynamics 365 finance and operations app (85.15.100.900)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Relationships > Contacts
- Menu item: smmContactsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

#### Maintain contacts and accounts (Review personas and deduplicate contacts in Dynamics 365 finance and operations app) (85.15.100.900.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Sales and marketing > Relationships > Contacts
- Menu item: smmContactsListPage
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-customer-accounts-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/supply-chain/procurement/manage-vendor-collaboration-users; https://learn.microsoft.com/dynamics365/supply-chain/procurement/set-up-vendor-accounts

On the Contacts page, perform the work that backs "Review personas and deduplicate contacts in Dynamics 365 finance and operations app".

Test cases:

- `85.15.100.900.100.100` Create a Contacts record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.900.100.200` View a Contacts record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.900.100.300` Update a Contacts record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.100.900.100.400` Delete a Contacts record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Integrate accounts with a third-party system in Dynamics 365 customer engagement apps (85.15.100.910)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

### Create and manage customer hierarchy in Dynamics 365 Sales apps (85.15.100.920)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

### Use activity management using OOB activities, sales accelerator and sequences, or custom activities in Dynamics 365 customer engagement apps (85.15.100.930)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

#### Create and complete tasks in Dynamics 365 Sales (85.15.100.930.100)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Sales
- Menu path: Sales Hub > Sales > My Work > Activities > Task
- Menu item: task
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Open Task from Activities in Sales Hub to record a follow-up. Enter Subject on the TASK tab and use Description for the work details. Save retains the task, while Mark Complete is the separate named action for recording completion. An unsaved task can be abandoned through Close and Discard changes. Questions to ask include how sellers decide that follow-up work is complete, what detail another team member needs to take over an action, and how abandoned drafts are distinguished from outstanding commitments. Listen for indicators such as vague subjects, follow-ups recorded outside the activity list, and tasks marked complete before the agreed work is finished.

Test cases:

- `85.15.100.930.100.100` Create a follow-up task in Dynamics 365 Sales — Prerequisites: Use an operator allowed to create tasks in a non-production environment. Check @taskSubject for collisions. Subject is required. No Regarding association is assumed.
- `85.15.100.930.100.200` Mark a new task complete in Dynamics 365 Sales — Prerequisites: Use an operator allowed to create and complete tasks in a non-production environment. Use a distinct @taskSubject. Mark Complete saves a new task and changes its status to Completed.
- `85.15.100.930.100.300` Discard an unsaved task in Dynamics 365 Sales — Prerequisites: Open a new Task without selecting Save or Mark Complete. Defaulted form values can cause an Unsaved changes dialog even when no user text was entered. No saved task fixture is required.

### Enrich account and contact records using AI-powered data enrichment in Dynamics 365 Sales (85.15.100.940)

- Work item type: Scenario
- Type: Master data
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Finance > Accounts receivable > Customer management
- References: https://learn.microsoft.com/dynamics365/sales/data-enrichment-agent-overview

Sellers use AI-powered data enrichment in Dynamics 365 Sales to keep contact and account records current based on recent email and Teams meeting conversations. The agent suggests or applies updates to standard contact fields and links relevant emails and meetings to the account timeline, so CRM data stays accurate with less manual entry.

### Maintain rental customer job sites in Dynamics 365 Supply Chain Management (85.15.100.950)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounts receivable > Customer management

Maintain customer job-site addresses, contacts, aliases, constraints, geofences, and relationships used by rental transactions.

## Manage loyalty programs (85.15.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Functional area: Business process catalog > Prospect to quote

### Adjust loyalty points or status with Dynamics 365 Commerce (85.15.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Manage loyalty programs (Adjust loyalty points or status with Dynamics 365 Commerce) (85.15.200.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

On the Loyalty page, perform the work that backs "Adjust loyalty points or status with Dynamics 365 Commerce".

Test cases:

- `85.15.200.100.100.100` Create a Loyalty record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.100.100.200` View a Loyalty record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.100.100.400` Delete a Loyalty record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Enroll a customer in a loyalty program wih Dynamics 365 Commerce (85.15.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Manage loyalty programs (Enroll a customer in a loyalty program wih Dynamics 365 Commerce) (85.15.200.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

On the Loyalty page, perform the work that backs "Enroll a customer in a loyalty program wih Dynamics 365 Commerce".

Test cases:

- `85.15.200.200.100.100` Create a Loyalty record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.200.100.200` View a Loyalty record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.200.100.400` Delete a Loyalty record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Issue a loyalty card with Dynamics 365 Commerce (85.15.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Manage loyalty programs (Issue a loyalty card with Dynamics 365 Commerce) (85.15.200.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

On the Loyalty page, perform the work that backs "Issue a loyalty card with Dynamics 365 Commerce".

Test cases:

- `85.15.200.300.100.100` Create a Loyalty record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.300.100.200` View a Loyalty record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.300.100.400` Delete a Loyalty record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### View and manage loyalty points with Dynamics 365 Commerce (85.15.200.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

#### Manage loyalty programs (View and manage loyalty points with Dynamics 365 Commerce) (85.15.200.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Commerce
- Menu path: Retail and Commerce > Customers > Loyalty > Loyalty programs
- Menu item: smmLoyaltyGroup
- Functional area: Functional areas > Customer experience > Sales strategy > Sales management

On the Loyalty page, perform the work that backs "View and manage loyalty points with Dynamics 365 Commerce".

Test cases:

- `85.15.200.400.100.100` Create a Loyalty record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.400.100.200` View a Loyalty record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `85.15.200.400.100.400` Delete a Loyalty record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Develop account plans (85.15.300.000)

- Work item type: Process
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork; Sales
- Functional area: Business process catalog > Prospect to quote
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/dynamics365/guidance/business-processes/prospect-to-quote-manage-customer-relationships

Develop account plans covers how sellers monitor key accounts, map stakeholders and buying roles, and decide the next actions that grow the relationship. Scenarios include account intelligence and stakeholder mapping with Copilot Cowork and the Sales for Cowork plugin, and account news monitoring with Copilot in Dynamics 365 Sales.

### Monitor account intelligence and trigger seller actions with Copilot Cowork (85.15.300.100)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/

Sellers use Copilot Cowork to monitor changes at their accounts by combining CRM records, email, meetings, and external company information. Cowork identifies risks and opportunities, recommends next actions, and drafts follow-ups that the seller reviews before anything is sent.

### Map stakeholders and buying roles with Sales for Cowork (85.15.300.200)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Sellers use Copilot Cowork with the Sales for Cowork plugin to identify the buying group for an opportunity from existing emails, meetings, and CRM records. Cowork assesses each stakeholder's role and influence and produces a stakeholder and decision map that the seller reviews and uses to plan engagement.

### Monitor account news using Copilot in Dynamics 365 Sales (85.15.300.300)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Customer experience > Sales strategy > Sales planning
- References: https://learn.microsoft.com/dynamics365/sales/copilot-get-information
https://learn.microsoft.com/dynamics365/sales/copilot-overview

Sellers use Copilot in Dynamics 365 Sales to get the latest news that features or mentions the accounts they work with. Staying current on account developments helps sellers spot risks and openings and start timely conversations with customers.
