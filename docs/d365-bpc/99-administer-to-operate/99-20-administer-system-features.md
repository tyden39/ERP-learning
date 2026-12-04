# Administer system features (99.20.000.000)

End-to-end process: **Administer to operate** (99.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Sales; Azure; Commerce; Microsoft Copilot Studio; Customer Service; Field Service; Finance; Human Resources; Microsoft 365; Power Apps; Power Automate; Project Operations; Supply Chain Management; Teams; Power Pages; Business Central; Copilot Cowork; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-administer-system-features

System feature administration maintains the shared capabilities and configurations on which business operations depend. It includes the reporting and communication infrastructure used by service teams while preserving ownership of business policies in the relevant process area. Administrators coordinate changes with affected operational owners. The outcome is maintained platform functionality rather than execution of an individual customer interaction.


## Configure and administer workflows (99.20.010.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Power Automate; Project Operations
- Functional area: Business process catalog > Administer to operate

### Configure workflow batch jobs in finance and operations apps (99.20.010.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure workflow batch settings on the Workflow parameters page (99.20.010.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Setup > Workflow > Workflow parameters
- Menu item: WorkflowParameters
- Functional area: Functional areas > Information technology > Applications > System administration

On the Workflow parameters page, perform the work that backs "Configure workflow batch jobs in finance and operations apps".

Test cases:

- `99.20.010.100.100.200` View a Workflow parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.010.100.100.300` Update a Workflow parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Configure workflow security in finance and operations apps (99.20.010.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure workflow security on the Workflow parameters page (99.20.010.200.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Setup > Workflow > Workflow parameters
- Menu item: WorkflowParameters
- Functional area: Functional areas > Information technology > Applications > System administration

On the Workflow parameters page, perform the work that backs "Configure workflow security in finance and operations apps".

Test cases:

- `99.20.010.200.100.200` View a Workflow parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.010.200.100.300` Update a Workflow parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Configure workflow parameters in finance and operations apps (99.20.010.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure workflow parameters on the Workflow parameters page (99.20.010.300.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: System administration > Setup > Workflow > Workflow parameters
- Menu item: WorkflowParameters
- Functional area: Functional areas > Information technology > Applications > System administration

On the Workflow parameters page, perform the work that backs "Configure workflow parameters in finance and operations apps".

Test cases:

- `99.20.010.300.100.200` View a Workflow parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.010.300.100.300` Update a Workflow parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Configure Power Automate controls (99.20.010.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Power Automate
- Functional area: Functional areas > Information technology > Applications > System administration

This is tracking the setup/configuration of Power Automate setup to facilitate workflow that extends outside of Dynamics 365 and into other systems such as WINS

## Configure, monitor, and send emails (99.20.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Field Service; Finance; Customer Service; Sales
- Functional area: Business process catalog > Administer to operate

### Send emails from finance and operations apps (99.20.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create and maintain email category values in Dynamics 365 Supply Chain Management (99.20.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Mailings > Email categories
- Menu item: $mi=Display:smmEmailCategoryGroup
- Functional area: Functional areas > Information technology > Applications > System administration

Create and maintain the email category values exposed on the Email categories setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `99.20.020.100.100.100` Create a email category — Use the captured New action and grid controls to enter one email category row. No uncaptured Save or confirmation action is asserted.
- `99.20.020.100.100.200` View a email category — Read the captured fields on an existing email category row without changing it.
- `99.20.020.100.100.300` Delete a email category — Invoke the exact captured Delete action for a selected email category row and stop before any uncaptured confirmation surface.

#### Create and maintain email group values in Dynamics 365 Supply Chain Management (99.20.020.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Mailings > Email groups
- Menu item: $mi=Display:smmEmailGroups
- Functional area: Functional areas > Information technology > Applications > System administration

Create and maintain the email group values exposed on the Email groups setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `99.20.020.100.200.100` Create a email group — Use the captured New action and grid controls to enter one email group row. No uncaptured Save or confirmation action is asserted.
- `99.20.020.100.200.200` View a email group — Read the captured fields on an existing email group row without changing it.
- `99.20.020.100.200.300` Delete a email group — Invoke the exact captured Delete action for a selected email group row and stop before any uncaptured confirmation surface.
- `99.20.020.100.200.400` Open email group members — Invoke the exact captured Members action for a selected email group and stop at the uncaptured launched surface.

#### Create and maintain mailing category values in Dynamics 365 Supply Chain Management (99.20.020.100.300)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Mailings > Mailing categories
- Menu item: $mi=Display:smmMailingCategoryGroup
- Functional area: Functional areas > Information technology > Applications > System administration

Create and maintain the mailing category values exposed on the Mailing categories setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `99.20.020.100.300.100` Create a mailing category — Use the captured New action and grid controls to enter one mailing category row. No uncaptured Save or confirmation action is asserted.
- `99.20.020.100.300.200` View a mailing category — Read the captured fields on an existing mailing category row without changing it.
- `99.20.020.100.300.300` Delete a mailing category — Invoke the exact captured Delete action for a selected mailing category row and stop before any uncaptured confirmation surface.

#### Create and maintain mailing item values in Dynamics 365 Supply Chain Management (99.20.020.100.400)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Sales and marketing
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Mailings > Mailing items
- Menu item: $mi=Display:smmMailingGroup
- Functional area: Functional areas > Information technology > Applications > System administration

Create and maintain the mailing item values exposed on the Mailing items setup grid. Use governed values that remain meaningful for classification and reporting, and review existing use before deleting a value.

Test cases:

- `99.20.020.100.400.100` Create a mailing item — Use the captured New action and grid controls to enter one mailing item row. No uncaptured Save or confirmation action is asserted.
- `99.20.020.100.400.200` View a mailing item — Read the captured fields on an existing mailing item row without changing it.
- `99.20.020.100.400.300` Delete a mailing item — Invoke the exact captured Delete action for a selected mailing item row and stop before any uncaptured confirmation surface.

#### Review email parameters in Dynamics 365 Finance (99.20.020.100.500)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Email > Email parameters
- Menu item: &mi=Display:SysEmailParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Review the exact captured Email parameters tabs and Batch email provider value. During discovery, ask which captured provider, history, throttling, SMTP, Microsoft Graph, or test-email section is in scope; no configuration change or test-email outcome is asserted. During discovery, ask how Batch email provider should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Batch email provider, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.20.020.100.500.100` View email parameter sections — Test type: Read. Review only exact captured tabs and the Batch email provider value; do not save.

#### Maintain email client constraint in Dynamics 365 Finance (99.20.020.100.910)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Email > Email client constraints
- Menu item: SysEmailPopClientConstraints
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain email client constraint in Dynamics 365 Finance is performed by system administrators when the business needs to review or maintain this surface. Open System administration > Setup > Email > Email client constraints from the home page. Relevant captured information includes Maximum connected time (seconds), Maximum message batch size (KB), Maximum message size (KB), Minimum interval between connections (seconds). Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how mail clients are approved, what limits affect delivery, and who reviews blocked clients. Listen for indicators such as unsupported clients, rejected delivery attempts, and support ownership gaps.

Test cases:

- `99.20.020.100.910.100` Update email client constraint — Start at the Dynamics 365 home page with access to System administration > Setup > Email > Email client constraints. Use an authorized test context and project-supplied values when a record is required. Objective: Update email client constraint. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.20.020.100.910.200` View email client constraint — Start at the Dynamics 365 home page with access to System administration > Setup > Email > Email client constraints. Use an authorized test context and project-supplied values when a record is required. Objective: View email client constraint. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

#### Maintain email history in Dynamics 365 Finance (99.20.020.100.920)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Email > Email history
- Menu item: SysEmailHistory
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain email history in Dynamics 365 Finance is performed by support administrators when the business needs to review or maintain this surface. Open System administration > Setup > Email > Email history from the home page. Relevant captured information includes Subject, Sent date and time, Email recipients. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how teams investigate failed email delivery, what evidence is retained, and who authorizes a retry. Listen for indicators such as repeated delivery failures, retention gaps, and unclear incident ownership.

Test cases:

- `99.20.020.100.920.100` View email history — Start at the Dynamics 365 home page with access to System administration > Setup > Email > Email history. Use an authorized test context and project-supplied values when a record is required. Objective: View email history. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.20.020.100.920.300` Email parameters — Start at the Dynamics 365 home page with access to System administration > Setup > Email > Email history. Use an authorized test context and project-supplied values when a record is required. Objective: Email parameters. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.20.020.100.920.400` Batch email sending status — Start at the Dynamics 365 home page with access to System administration > Setup > Email > Email history. Use an authorized test context and project-supplied values when a record is required. Objective: Batch email sending status. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Send emails from customer engagement apps (99.20.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure email settings for customer engagement apps (99.20.020.200.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System Settings
- Products: Sales; Customer Service; Field Service
- Menu path: System Settings > Email Configuration > Email configuration settings
- Menu item: PowerPlatformAdminCenter
- Functional area: Functional areas > Information technology > Applications > System administration

Configure email settings for customer engagement apps using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Email configuration settings. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `99.20.020.200.410.100` Update email configuration settings — Update email configuration settings using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Email configuration settings. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Configure an Exchange Online email server profile for customer engagement apps (99.20.020.200.420)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System Settings
- Products: Sales; Customer Service; Field Service
- Menu path: System Settings > Email Configuration > Email server profile
- Menu item: PowerPlatformAdminCenter
- Functional area: Functional areas > Information technology > Applications > System administration

Configure an Exchange Online email server profile for customer engagement apps using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Email server profile. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `99.20.020.200.420.100` Configure Exchange Online email server profile — Configure Exchange Online email server profile using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Email server profile. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Create and edit mailboxes for customer engagement apps (99.20.020.200.430)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: System Settings
- Products: Sales; Customer Service; Field Service
- Menu path: System Settings > Email Configuration > Mailboxes
- Menu item: PowerPlatformAdminCenter
- Functional area: Functional areas > Information technology > Applications > System administration

Create and edit mailboxes for customer engagement apps using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Mailboxes. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `99.20.020.200.430.100` Create or edit mailbox — Create or edit mailbox using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Mailboxes. Steps are transcribed from the cited Learn page and kept within the page boundary.

#### Configure synchronization settings for customer engagement apps (99.20.020.200.440)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System Settings
- Products: Sales; Customer Service; Field Service
- Menu path: System Settings > Email Configuration > Synchronization
- Menu item: PowerPlatformAdminCenter
- Functional area: Functional areas > Information technology > Applications > System administration

Configure synchronization settings for customer engagement apps using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Synchronization. Steps are transcribed from the cited Learn page and kept within the page boundary.

Test cases:

- `99.20.020.200.440.100` Update synchronization settings — Update synchronization settings using the Microsoft Learn task-guide sequence for System Settings > Email Configuration > Synchronization. Steps are transcribed from the cited Learn page and kept within the page boundary.

## Manage file storage (99.20.030.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Azure; Commerce; Customer Service; Human Resources; Project Operations; Sales; Microsoft 365
- Functional area: Business process catalog > Administer to operate

### Configure and use document handling in finance and operations apps (99.20.030.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure document handling on the Document management parameters page (99.20.030.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Menu path: Organization administration > Document management > Document management parameters
- Menu item: DocuParameters
- Functional area: Functional areas > Information technology > Applications > System administration

On the Document management parameters page, perform the work that backs "Configure and use document handling in finance and operations apps".

Test cases:

- `99.20.030.100.100.200` View a Document management parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.030.100.100.300` Update a Document management parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect DocuExportAttachmentsForm configuration (99.20.030.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: DocuExportAttachmentsForm
- Functional area: Functional areas > Information technology > Applications > System administration

Attachment export source-table inspection belongs to document handling; no export is executed. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `99.20.030.100.110.100` Inspect attachment-export source-table selection — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use SourceTableId; displayed table name is a method and not the stored key.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["DocuExportAttachments"]

#### Review active document tables in Dynamics 365 Finance (99.20.030.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Document management > Active document tables
- Menu item: &mi=Display:DocuTableEnabled
- Functional area: Functional areas > Information technology > Applications > System administration

Review the captured active-document-table allow list without changing data. During discovery, ask which record types require attachments, which tables must remain always enabled, and who approves allow-list changes. Listen for missing attachment access, uncontrolled evidence storage, custom-table dependencies, or regulatory retention needs.

Test cases:

- `99.20.030.100.200.100` View active document tables — Open the profile-confirmed surface and review only the captured grid columns without changing data.

### Use Azure Blob storage for documents in Microsoft Azure (99.20.030.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Azure
- Functional area: Functional areas > Information technology > Applications > System administration

### Use SharePoint for storing documents in finance and operations apps (99.20.030.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure SharePoint document storage on the Document management parameters page (99.20.030.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: Organization administration > Document management > Document management parameters
- Menu item: DocuParameters
- Functional area: Functional areas > Information technology > Applications > System administration

On the Document management parameters page, perform the work that backs "Use SharePoint for storing documents in finance and operations apps".

Test cases:

- `99.20.030.300.100.200` View a Document management parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.030.300.100.300` Update a Document management parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Use SharePoint for storing documents in customer engagement apps (99.20.030.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Use omnichannel media management to manage files in Dynamics 365 Commerce (99.20.030.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > Store management

#### Inspect RetailWorkerImage configuration (99.20.030.500.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: RetailWorkerImage
- Functional area: Functional areas > Customer experience > Commerce > Store management

Accepted RetailWorkerImage opens employee-image media gallery, not the legacy catalog-image process. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `99.20.030.500.100.100` Inspect exact Employee images context. Shared RetailMediaGallery does not authorize CatalogImages, upload, View, references or replacement. LookupStringMediaUsage requires a lookup and is not a raw setter. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

### Redirect known folders to OneDrive with Known Folder Move (99.20.030.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/sharepoint/redirect-known-folders

Administrators use the Known Folder Move policies for the OneDrive sync app to redirect users' Desktop, Documents, Pictures, Screenshots, and Camera Roll folders to OneDrive. Users keep working in familiar folders while their files are backed up to the cloud and available from any device.

## Configure and monitor system generated numbers (99.20.040.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Customer Service; Sales
- Functional area: Business process catalog > Administer to operate

### Configure and monitor number sequences in finance and operations apps (99.20.040.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure credit management number sequences in Dynamics 365 Finance (99.20.040.100.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Credit and collections parameters > Number sequences
- Menu item: &mi=Display:CredManCustCreditCollectionsParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Configure and maintain Number sequences: Credit management for the parent scenario.

Test cases:

- `99.20.040.100.020.100` View credit management number sequences — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.040.100.020.200` Update credit management number sequences — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure and monitor number sequences on the Number sequences page (99.20.040.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: Organization administration > Number sequences > Number sequences
- Menu item: NumberSequenceTableListPage
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/set-up-number-sequences-individual-basis; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/set-up-number-sequences-wizard; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-invoices-packing-slips-numbering; https://learn.microsoft.com/dynamics365/supply-chain/warehousing/tasks/license-plate-label-printing

On the Number sequences page, perform the work that backs "Configure and monitor number sequences in finance and operations apps".

Test cases:

- `99.20.040.100.100.200` View a Number sequences record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.  Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open exact Display NumberSequenceTableListPage. Verify actual form NumberSequenceTableListPage; retained source is an original list capture, not a fresh environment availability certificate. - 2. Use grid NumberSequences and its actual NumberSequenceTable_NumberSequence code column to identify candidate rows for the caller's existing code. Column IsFilterable=true is observed. No record filtering was executed in this authoring packet; do not claim a tested query or a unique module match. - 3. Read each candidate's NumberSequenceTable_NumberSequence, NumberSequenceTable_Txt, NumberSequenceTable_Lowest, NumberSequenceTable_Highest, NumberSequenceTable_NextRec and NumberSequenceTable_Format. Code/Name/Format child Inputs and range/Next child Integers are explicitly readonly on the list; do not use them as setters. - 4. Retained list has25 visible rows and HasNextPage=true. Return the actual inspected subset and pagination state. Never equate the visible page with every sequence or use visible Acco_* rows as module defaults. - 5. Retained company is CCUS but the SAME visible list includes both CCUS-###### and DAT-###### format strings. Company of the open form and a code/name/format prefix do NOT prove scope or ownership. This list source exposes no module/reference/scope column sufficient to resolve those associations. - 6. If multiple candidate identities or an unverified company/module assignment remain, report that ambiguity without choosing a sequence, following a record link, allocating a number or changing a reference. - 7. Return the observed current Next value only as read data. Reading it does not reserve/consume a number and cannot prove that a previous New/Revert released any reservation. Close without modification.
- `99.20.040.100.100.300` Update a Number sequences record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.040.100.100.310` Create an individual number sequence with approved scope and segments — Test type: Create. Create exactly one new individual NumberSequenceDetails definition. Support only the source-captured Shared or Company scope-value branches. Preserve the existing separate organization-record wizard and existing-record Update; reference assignment is a separate action-specific L6.
- `99.20.040.100.100.320` Assign an approved reference to an existing scoped number sequence — Test type: Add. Select an existing sequence by code plus full organizational scope, then assign only the caller-approved Area/Reference pairs. No header New, code entry, format edit or scope change is part of this action.

#### Inspect Payroll > Setup > Parameters > Payroll parameters > Number sequences (99.20.040.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Payroll > Setup > Parameters > Payroll parameters > Number sequences
- Menu item: &mi=Display:PayrollParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Payroll > Setup > Parameters > Payroll parameters > Number sequences through &mi=Display:PayrollParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.110.100` Read Payroll > Setup > Parameters > Payroll parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:PayrollParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. PayrollParameters/NumberSequencesPage -> Grid: referenceLabel, NumberSequenceReference_NumberSequenceId, referenceHelp. Current actual rows: Earnings statement number, Pay statement document number, Pay statement voucher, Vendor invoice number, Batch number, Electronic payment number. Six visible rows/HasNextPage=true, not six total. - 3. Match payroll reference/company; code wrapper readonly, first reference Earnings statement number and observed Payr_1. Payroll clearing account/calculation settings root belongs to other domains, not number-reference inputs. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Human resources > Setup > Human resources parameters > Number sequences (99.20.040.100.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Human Resources
- Menu path: Human resources > Setup > Human resources parameters > Number sequences
- Menu item: &mi=Display:HRMParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Human resources > Setup > Human resources parameters > Number sequences through &mi=Display:HRMParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.120.100` Read Human resources > Setup > Human resources parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open exact HRMParameters, then NumberSeq/Number sequences. Grid has readonly referenceLabel, NumberSequenceReference_NumberSequenceId lookup and readonly multiline referenceHelp. This is HR reference assignment, not a generic number-sequence definition or other HR policies. - 3. The first page shows Application, Absence registration, Course ID, Agenda, Compensation process result, Case number, Leave request ID, Buy sell leave request ID, Recruiting request ID and Candidate ID. HasNextPage=true: this is not an exhaustive ten-reference inventory. - 4. Find caller-requested reference by visible label, use pagination if needed and verify its selected label/help before reading code. Reference and help are not setters. NumberSequenceReference_NumberSequenceId_NumberSequence is a child display input, not a replacement for lookup resolution. - 5. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `99.20.040.100.120.110` Prepare: Requested configuration source and application boundary — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-number-sequences-human-resources version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Number sequences in Human Resources." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c56374v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Human Resources aliases: - d6689987c56374v0 ---  # Human resources > Setup > Human resources parameters > Number sequences  ## Description  Number sequences defines the numbering references used by Human resources records and documents. Implementation teams configure these references before transactions are created so identifiers are assigned consistently and remain traceable across the legal entity.  Before configuration, confirm the approved sequence scope, format, ownership, and any continuity requirements for each reference shown on the page. Coordinate the design with the organization-wide number-sequence framework, and avoid reusing codes whose purpose or scope could make identifiers ambiguous. Changes should be governed because an exhausted, overlapping, or incorrectly scoped sequence can interrupt record creation or produce confusing document histories.  Validate the setup by creating a representative Human resources record or document for each configured reference and confirming that the identifier is generated from the intended sequence. Reopen the configuration to verify the saved assignments without consuming unnecessary production numbers. Review the setup when legal entities, transaction volumes, audit requirements, or document-retention policies change.  ## Execution contract  Menu path: `Human resources > Setup > Human resources parameters > Number sequences` Menu item: `&mi=Display:HRMParameters`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Human Resources` - Configuration keys MS BPC: `HRMAdministration`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@referenceLabel` | required exact label | NumberSeq/Grid readonly referenceLabel+referenceHelp; resolve all relevant pages, not captured row0. | | `@sequenceExpected` | existing code comparison / requested mapping | NumberSequenceReference_NumberSequenceId actual HRMParameters__NumberSequenceReference_NumberSequenceId_SysTCL/Grid/SysGen_NumberSequence; compatible scope must be approved independently, no Huma_ prefix/default. |  ## Specific source boundaries  HR module-reference mapping only, not a number-sequence definition/generator. Historical requested Unmarked versus native IsMarked=true are both retained; future inspection must observe actual marking rather than assume the request took effect.  ### Exact context-scoped Read  Operation key: `source:d6689987c56374v0:read`  Expected result: Report the requested Human resources reference, its current code and its help in caller context. A future authorized mapping would need named reference/code readback; it must not allocate numbers or generate business records.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open exact HRMParameters, then NumberSeq/Number sequences. Grid has readonly referenceLabel, NumberSequenceReference_NumberSequenceId lookup and readonly multiline referenceHelp. This is HR reference assignment, not a generic number-sequence definition or other HR policies. - 3. The first page shows Application, Absence registration, Course ID, Agenda, Compensation process result, Case number, Leave request ID, Buy sell leave request ID, Recruiting request ID and Candidate ID. HasNextPage=true: this is not an exhaustive ten-reference inventory. - 4. Find caller-requested reference by visible label, use pagination if needed and verify its selected label/help before reading code. Reference and help are not setters. NumberSequenceReference_NumberSequenceId_NumberSequence is a child display input, not a replacement for lookup resolution. - 5. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Requested configuration source and application boundary  Operation key: `source:d6689987c56374v0:configurecandidate`  Expected result: Report the requested Human resources reference, its current code and its help in caller context. A future authorized mapping would need named reference/code readback; it must not allocate numbers or generate business records.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Only an explicitly requested mapping to an existing approved sequence is a candidate. The opened exact lookup is HRMParameters__NumberSequenceReference_NumberSequenceId_SysTCL/Grid/SysGen_NumberSequence, with actual filterable sequence-code column and pagination. - 3. Lookup lists both Huma_ and other Inve_/Inte_ codes; mere list presence is not compatibility approval. Do not create a new sequence, replace a business numbering standard or infer scope compatibility from a code prefix.

#### Inspect Organization administration > Number sequences > Chronological number sequence groups (99.20.040.100.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu path: Organization administration > Number sequences > Chronological number sequence groups
- Menu item: &mi=Display:ChronologicalNumberSequenceGroupSetup
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Organization administration > Number sequences > Chronological number sequence groups through &mi=Display:ChronologicalNumberSequenceGroupSetup. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.130.100` Read Organization administration > Number sequences > Chronological number sequence groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open ChronologicalNumberSequenceGroupSetup. Grid displays effective/expiration, Default and Original number sequence group. Disambiguate requested period and original/default context before selected-record work; a single group label is not sufficient identity evidence. - 3. Grid_ValidFrom/Grid_ValidTo/Grid_DefaultUse are readonly comparisons. Actual DetailsGroup_ValidFrom/ValidTo and DetailsGroup_DefaultUse are distinct detail controls; do not send setters to the readonly grid fields. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `99.20.040.100.130.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-chronological-number-sequence-groups version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Chronological number sequence groups." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c56811v0" microsoftId: "d6689987c56811v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: [] aliases: ["d6689987c56811v0", "Organization administration > Number sequences > Chronological number sequence groups"] ---  # Organization administration > Number sequences > Chronological number sequence groups  ## Description  Chronological number sequence groups defines the numbering references used by Organization administration records and documents. Implementation teams configure these references before transactions are created so identifiers are assigned consistently and remain traceable across the legal entity.  Before configuration, confirm the approved sequence scope, format, ownership, and any continuity requirements for each reference shown on the page. Coordinate the design with the organization-wide number-sequence framework, and avoid reusing codes whose purpose or scope could make identifiers ambiguous. Changes should be governed because an exhausted, overlapping, or incorrectly scoped sequence can interrupt record creation or produce confusing document histories.  Validate the setup by creating a representative Organization administration record or document for each configured reference and confirming that the identifier is generated from the intended sequence. Reopen the configuration to verify the saved assignments without consuming unnecessary production numbers. Review the setup when legal entities, transaction volumes, audit requirements, or document-retention policies change.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness gates remain unchanged; wider intent and unresolved requested branches retain their own precise boundaries.  ## Execution contract  Menu path: `Organization administration > Number sequences > Chronological number sequence groups` Menu item: `&mi=Display:ChronologicalNumberSequenceGroupSetup`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Feature management keys MS BPC: `ChronologicalNumberingFeature`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@periodIdentity` | required complete requested scope | Actual effective/expiration+original/default context, not one group label. | | `@effectiveDates` | explicit dates / requested input | DetailsGroup_ValidFrom/ValidTo; Grid_ValidFrom/ValidTo readonly, no copied buffer dates or invented overlap rule. | | `@defaultUse` | explicit Boolean / optional | DetailsGroup_DefaultUse; readonly Grid_DefaultUse comparison, no default policy. | | `@originalGroup` | optional existing reference | DetailsGroup_OriginalNumberSequenceGroupId is group REPLACED, not target. | | `@targetGroup` | required existing reference | NumberSeqGroup_NumberSequenceGroupId is target group TO BE SET; NumberSequenceGroup_SysTL/Grid/Sel+SysGen_description cancelled, no new group. |  ## Specific source boundaries  Required TARGET group to be set differs from optional ORIGINAL group replaced. Actual detail dates/default differ from readonly grid columns; no invented effective-dating/overlap/uniqueness rules or mandatory original group.  ### Exact context-scoped Read  Operation key: `source:d6689987c56811v0:read`  Expected result: Report the period-scoped original/default-to-target group relationship distinctly from assigning a voucher number, guaranteeing statutory chronology or generating documents.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open ChronologicalNumberSequenceGroupSetup. Grid displays effective/expiration, Default and Original number sequence group. Disambiguate requested period and original/default context before selected-record work; a single group label is not sufficient identity evidence. - 3. Grid_ValidFrom/Grid_ValidTo/Grid_DefaultUse are readonly comparisons. Actual DetailsGroup_ValidFrom/ValidTo and DetailsGroup_DefaultUse are distinct detail controls; do not send setters to the readonly grid fields. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c56811v0:createcandidate`  Expected result: Report the period-scoped original/default-to-target group relationship distinctly from assigning a voucher number, guaranteeing statutory chronology or generating documents.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual New exposes details dates and Default flag, optional lookup-capable DetailsGroup_OriginalNumberSequenceGroupId and REQUIRED NumberSeqGroup_NumberSequenceGroupId on General. - 3. Help explicitly distinguishes Original group to be replaced from target Number sequence group to be set. Default is described as setup for a period when an original group is not applicable; do not reverse source and replacement or fabricate additional default-branch rules. - 4. Target lookup opens NumberSequenceGroup_SysTL/Grid/Sel and SysGen_description, then was cancelled. This links an existing group; it does not create sequence definitions or counters. - 5. Observed dates11/21/2026 and12/31/2154 and unchecked Default are source-buffer observations, not caller policy. Required target group is the only one of these controls explicitly marked required in the returned metadata.

#### Inspect Product information management > Setup > Product information management parameters > Number sequences (99.20.040.100.140)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Product information management > Setup > Product information management parameters > Number sequences
- Menu item: &mi=Display:EcoResProductParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Product information management > Setup > Product information management parameters > Number sequences through &mi=Display:EcoResProductParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.140.100` Read Product information management > Setup > Product information management parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:EcoResProductParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. EcoResProductParameters has distinct TabNumberSeqCompany (Number sequences) and TabNumberSeq (Shared number sequences). Company tab -> GridCompany/referenceLabelCompany/NumberSequenceReferenceCompany_NumberSequenceId/referenceHelpCompany: Item - barcode association, observed Prod_25. Shared tab -> Grid/referenceLabel/NumberSequenceReference_NumberSequenceId/referenceHelp: Product number Prod_7, Constraint-Based product configuration name Prod_8, Change order Engi_1, Change request Engi_2. - 3. Company CCUS in FormState does not make the Shared-tab records ordinary company-scoped numbering. Conversely, do not move Item-barcode association into Shared. Each grid HasNextPage=true despite1/4visible rows. Both code wrappers readonly. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Retail and commerce > Headquarters setup > Parameters > Commerce parameters > Number sequences (99.20.040.100.150)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Commerce
- Menu path: Retail and commerce > Headquarters setup > Parameters > Commerce parameters > Number sequences
- Menu item: &mi=Display:RetailParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Retail and commerce > Headquarters setup > Parameters > Commerce parameters > Number sequences through &mi=Display:RetailParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.150.100` Read Retail and commerce > Headquarters setup > Parameters > Commerce parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:RetailParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. RetailParameters/NumberSequencePage -> Grid columns referenceLabel1, NumberSequenceReference_NumberSequence, NumberSequenceReference_AllowSameAs, referenceSameAsLabel.23visible reference rows/HasNextPage=true, not total23. Code wrapper has NO Id suffix here: NumberSequenceReference_NumberSequence, nested ..._NumberSequence; readonly. - 3. Actual Checkbox NumberSequenceReference_AllowSameAs (Reuse numbers), help specifically reuse numbers in the sequence no longer used. This checkbox is separate from Use same number as grid column; no actual same-as choice editor returned for current Offer number row. referenceHelp is readonly outside grid. Observed reuse0/no is not customer policy. - 4. Preserve accepted nonblank Commerce posting instructions/URL and this exact menu's numbering context; do not rewrite its Description or certify unexpanded Posting controls from this numbering continuation. - 5. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Warehouse management > Setup > Warehouse management parameters > Number sequences (99.20.040.100.160)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse management parameters > Number sequences
- Menu item: &mi=Display:InventParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Warehouse management > Setup > Warehouse management parameters > Number sequences through &mi=Display:InventParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.160.100` Read Warehouse management > Setup > Warehouse management parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:InventParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. Exact InventParameters/NumberSeq: Grid/referenceLabel/NumberSequenceReference_NumberSequenceId/referenceHelp,25visible rows/HasNextPage=true. Same physical source as57660, preserve distinct accepted Warehouse-management identity rather than invent alias. - 3. Observed Item number description explicitly legal-entity item identity and product-number fallback if no sequence specified. Journal voucher description says individual journal names may override. These two source explanations are conditional behavior, not an instruction to clear assignment or change journal defaults. - 4. Read exact caller reference such as Quarantine number/Transfer number/Quality order/Certificate of analysis or picking-workbench reference only when actually visible. Do not relabel this shared Inventory and warehouse management source as separate WHSParameters. - 5. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Inventory management > Setup > Inventory and warehouse management parameters > Number sequences (99.20.040.100.170)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Inventory management > Setup > Inventory and warehouse management parameters > Number sequences
- Menu item: &mi=Display:InventParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Inventory management > Setup > Inventory and warehouse management parameters > Number sequences through &mi=Display:InventParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.170.100` Read Inventory management > Setup > Inventory and warehouse management parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:InventParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. Same retained InventParameters/NumberSeq capture, not a duplicate open or new physical alias. Grid/referenceLabel/NumberSequenceReference_NumberSequenceId/referenceHelp; readonly wrapper and25visible/HasNextPage=true. Preserve accepted Inventory-management identity separately from57658. - 3. Actual inventory references include Item number, Lot ID, Dimension number, Journal/Journal voucher, Closing/Adjustment/Revaluation vouchers, Settlement transaction No., Batch/Serial No., quality/transfer/quarantine references and Sample ID. Values Inve_* are observed assignments, not issued numbers or recommended setup. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Warehouse management > Setup > Warehouse management parameters > Number sequences (99.20.040.100.180)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Warehouse management > Setup > Warehouse management parameters > Number sequences
- Menu item: &mi=Display:WHSParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Warehouse management > Setup > Warehouse management parameters > Number sequences through &mi=Display:WHSParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.180.100` Read Warehouse management > Setup > Warehouse management parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:WHSParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. WHSParameters/TabNumberSeq -> Grid/referenceLabel/NumberSequenceReference_NumberSequenceId/taxBookSectionId/WHSNumberSequenceExtReference_NumberSequenceExtId/referenceHelp.25visible rows/HasNextPage=true; do not alias InventParameters. - 3. Actual Load ID first row code Ware_1 and readonly code wrapper. Distinct Number sequence extension grid column/Link help says controls GS1 compliance e.g. SSCC/Bill of Lading ID. NO extension Input/ReferenceGroup for current Load ID is exposed; tax-book-section column is not an editable field contract. - 4. General root GS1 company prefix is separate from assigning a number-sequence extension; neither is actual load/wave/license-plate generation. - 5. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Transportation management > Setup > Transportation management parameters > Number sequences (99.20.040.100.190)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Transportation management > Setup > Transportation management parameters > Number sequences
- Menu item: &mi=Display:TMSparameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Transportation management > Setup > Transportation management parameters > Number sequences through &mi=Display:TMSparameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.190.100` Read Transportation management > Setup > Transportation management parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:TMSparameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. Same TMSparameters/TMSParameters actual TabNumberSeq source, retained once. Grid/referenceLabel/NumberSequenceReference_NumberSequenceId/taxBookSectionId/referenceHelp; readonly code wrapper, no actual tax-book-section setter. Caller exact transportation reference/company, six visible/HasNextPage=true. - 3. Descriptions distinguish planned freight Route, Internal invoice, Freight bill ID and Transportation order (whose actual source description is misc.charge posting). Preserve exact labels/help rather than invent business equivalence or posting operation. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Procurement and sourcing > Setup > Procurement and sourcing parameters > Number sequences (99.20.040.100.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Procurement and sourcing parameters > Number sequences
- Menu item: &mi=Display:SrmParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Procurement and sourcing > Setup > Procurement and sourcing parameters > Number sequences through &mi=Display:SrmParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.200.100` Read Procurement and sourcing > Setup > Procurement and sourcing parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open shared SrmParameters and actual TabNumberSeq. Grid columns are readonly referenceLabel, NumberSequenceReference_NumberSequenceId and taxBookSectionId; referenceHelp is readonly description. Identify caller reference by its actual label, not a row number or sequence code alone. - 3. Sixteen visible references include purchase order/confirmation/receipts, RFQ case/RFQ/internal RFQ, consolidation, purchase agreement, requisition voucher, product receipt source document, direct delivery, attribute pricing, consignment, ownership change, rebate and vendor invoice. HasNextPage=true means this is not an exhaustive inventory. - 4. Purchase order reference row0 was selected requesting Unmarked; actual response IsMarked=true is retained. The readonly wrapper has HasLookup=true and its child NumberSequence display showed Purc_2, an observation rather than an approved code. - 5. Actual lookup SrmParameters__NumberSequenceReference_NumberSequenceId_SysTCL/Grid/SysGen_NumberSequence was opened and cancelled without selecting/applying a row. Its visible list also contains Ques_/Reta_/Rout_/Sale_ codes; mere list presence does not establish compatibility with the chosen purchasing reference. - 6. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `99.20.040.100.200.110` Prepare: Requested configuration source and application boundary — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-number-sequences-purchase version: 2.0-grounded-source description: "Use when configuring, maintaining, or verifying Number sequences in Supply Chain Management." metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c58261v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c58261v0 ---  # Procurement and sourcing > Setup > Procurement and sourcing parameters > Number sequences  ## Description  Number sequences defines the numbering references used by Procurement and sourcing records and documents. Implementation teams configure these references before transactions are created so identifiers are assigned consistently and remain traceable across the legal entity.  Before configuration, confirm the approved sequence scope, format, ownership, and any continuity requirements for each reference shown on the page. Coordinate the design with the organization-wide number-sequence framework, and avoid reusing codes whose purpose or scope could make identifiers ambiguous. Changes should be governed because an exhausted, overlapping, or incorrectly scoped sequence can interrupt record creation or produce confusing document histories.  Validate the setup by creating a representative Procurement and sourcing record or document for each configured reference and confirming that the identifier is generated from the intended sequence. Reopen the configuration to verify the saved assignments without consuming unnecessary production numbers. Review the setup when legal entities, transaction volumes, audit requirements, or document-retention policies change.  ## Execution contract  Menu path: `Procurement and sourcing > Setup > Procurement and sourcing parameters > Number sequences` Menu item: `&mi=Display:SrmParameters`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Supply Chain Management`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@referenceLabel` | required exact label | SrmParameters/TabNumberSeq/Grid referenceLabel+referenceHelp, resolve pagination and actual book-section context. | | `@sequenceExpected` | existing code comparison / requested mapping | Readonly lookup-backed NumberSequenceReference_NumberSequenceId and real SrmParameters__NumberSequenceReference_NumberSequenceId_SysTCL/Grid/SysGen_NumberSequence. Code prefix/list presence is not compatibility. | | `@bookSectionExpected` | optional comparison | taxBookSectionId displayed context, not an inferred setter or global identity. |  ## Specific source boundaries  Same physical SrmParameters surface as58229, distinct catalog intent and current canonical identity, not a new independent owner. Read reference label/help/book scope before code; no code-prefix approval. Failed Cancel selector is not a procedure: actual form_close_form cancelled the lookup and returned parent, not all forms. Historical requested Unmarked/native IsMarked=true discrepancy retained.  ### Exact context-scoped Read  Operation key: `source:d6689987c58261v0:read`  Expected result: A reference-qualified read or explicitly bounded proposed sequence mapping, not created number sequences, an allocated purchase number, changed sequence format or generation certification.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open shared SrmParameters and actual TabNumberSeq. Grid columns are readonly referenceLabel, NumberSequenceReference_NumberSequenceId and taxBookSectionId; referenceHelp is readonly description. Identify caller reference by its actual label, not a row number or sequence code alone. - 3. Sixteen visible references include purchase order/confirmation/receipts, RFQ case/RFQ/internal RFQ, consolidation, purchase agreement, requisition voucher, product receipt source document, direct delivery, attribute pricing, consignment, ownership change, rebate and vendor invoice. HasNextPage=true means this is not an exhaustive inventory. - 4. Purchase order reference row0 was selected requesting Unmarked; actual response IsMarked=true is retained. The readonly wrapper has HasLookup=true and its child NumberSequence display showed Purc_2, an observation rather than an approved code. - 5. Actual lookup SrmParameters__NumberSequenceReference_NumberSequenceId_SysTCL/Grid/SysGen_NumberSequence was opened and cancelled without selecting/applying a row. Its visible list also contains Ques_/Reta_/Rout_/Sale_ codes; mere list presence does not establish compatibility with the chosen purchasing reference. - 6. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Requested configuration source and application boundary  Operation key: `source:d6689987c58261v0:configurecandidate`  Expected result: A reference-qualified read or explicitly bounded proposed sequence mapping, not created number sequences, an allocated purchase number, changed sequence format or generation certification.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. For a future requested mapping, resolve caller company/reference/approved compatible sequence and any actual scope/book-section context. Use the actual lookup-backed reference, never the readonly referenceLabel/help or child display input as a raw setter. - 3. To cancel the actual sequence lookup without application, use the observed form_close_form and inspect its returned SrmParameters parent state. Do not author or invoke an unobserved Cancel selector, and do not assume closing one lookup closes all forms.

#### Inspect Asset management > Setup > Asset management parameters > Number sequences (99.20.040.100.210)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Asset management > Setup > Asset management parameters > Number sequences
- Menu item: &mi=Display:EntAssetParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Asset management > Setup > Asset management parameters > Number sequences through &mi=Display:EntAssetParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.210.100` Read Asset management > Setup > Asset management parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:EntAssetParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. EntAssetParameters/NumberSeq -> Grid/referenceLabel/NumberSequenceReference_NumberSequenceId/ctrlAllowSameAs/ctrlLabelSameAs. Eight visible references/HasNextPage=true: Asset, Automatically created asset, Maintenance request, Work order, Condition assessment, Loan, Fault, Maintenance Checklist template. - 3. Readonly code wrapper; actual ctrlAllowSameAs Reuse numbers checkbox has EMPTY help, observed no. Use same number as only a grid column in this current context; do not import Commerce reuse help or invent a dropdown. Readonly referenceHelp outside grid. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Inspect Sales and marketing > Setup > Sales and marketing parameters > Number sequences (99.20.040.100.220)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Sales and marketing > Setup > Sales and marketing parameters > Number sequences
- Menu item: &mi=Display:smmParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Sales and marketing > Setup > Sales and marketing parameters > Number sequences through &mi=Display:smmParameters. Exact source scope is number-sequence references/definitions, not the unrelated receiving, maintenance or business-operation owner sharing the parameter form. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.040.100.220.100` Read Sales and marketing > Setup > Sales and marketing parameters > Number sequences — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Open only `&mi=Display:smmParameters` in caller-authorized scope; bind explicit requested identity/comparisons and the exact operation, not a shared-form alias or first visible row. - 2. smmParameters/NumberSeq -> Grid/referenceLabel/NumberSequenceReference_NumberSequenceId/referenceHelp,11visible rows/HasNextPage=true. Prospect, Relation account, Relation journal ID, Member ID, Campaign ID, Knowledge article item ID, Sales unit member ID, Key, Call list ID, Lead ID, Opportunity ID. - 3. Readonly code wrapper; exact reference/company, not all Sale_* codes interchangeable with Accounts-receivable or sales-order numbering. General auto-create-opportunity/customer flags and quotation Prompt enums are unrelated to this numbering source and not invoked. - 4. Report actual identity/context and requested values, or precise unresolved/nonvisible/different/ambiguous scope; leave configuration unchanged. No New, setter, lookup/application, unsupported filter/paging, Save, Delete, activation, number request or downstream execution.

#### Create and configure number sequence in Dynamics 365 Supply Chain Management (99.20.040.100.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Transportation management
- Products: Finance
- Menu path: Transportation management > Setup > Carriers > Number sequences
- Menu item: TMSNumberSequence
- Functional area: Functional areas > Information technology > Applications > System administration

Create and configure number sequence in Dynamics 365 Supply Chain Management is performed by the administrators responsible for Number sequences when the business needs to review or maintain this surface. Open Transportation management > Setup > Carriers > Number sequences from the home page. Relevant captured information includes Check digit, Name, Number sequence. Use the supported operations recorded in the child test cases; do not assume that an empty page or an uninspected dialog supports editing. Review the applicable record or page context before invoking a named action. Stop at the captured boundary when a continuation is not documented, and hand unresolved questions to the responsible owner. Questions to ask include how ownership of Check digit, Name, Number sequence is established, what exceptions require review, and which teams depend on this information. Listen for indicators such as inconsistent Check digit, Name, Number sequence values, unresolved ownership, and downstream reconciliation needs.

Test cases:

- `99.20.040.100.910.100` Create number sequence — Start at the Dynamics 365 home page with access to Transportation management > Setup > Carriers > Number sequences. Use an authorized test context and project-supplied values when a record is required. Objective: Create number sequence. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.20.040.100.910.200` View number sequence — Start at the Dynamics 365 home page with access to Transportation management > Setup > Carriers > Number sequences. Use an authorized test context and project-supplied values when a record is required. Objective: View number sequence. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.
- `99.20.040.100.910.300` Delete number sequence — Start at the Dynamics 365 home page with access to Transportation management > Setup > Carriers > Number sequences. Use an authorized test context and project-supplied values when a record is required. Objective: Delete number sequence. Follow only the captured child steps; stop before any uncaptured confirmation or dialog continuation.

### Use auto-numbering in customer engagement apps (99.20.040.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

## Configure and maintain cloud-based printing (99.20.050.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Commerce; Microsoft Copilot Studio; Customer Service; Human Resources; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate

### Set up and use print management in finance and operations apps (99.20.050.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

#### Inspect Accounts receivable > Setup > Advanced notes > Customers advanced notes groups (99.20.050.100.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: Accounts receivable > Setup > Advanced notes > Customers advanced notes groups
- Menu item: &mi=Display:CustNotesGroup_IT
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Accounts receivable > Setup > Advanced notes > Customers advanced notes groups through &mi=Display:CustNotesGroup_IT. Technical F&O printed-document notes, branding/images or purchasing-document sorting definition; not the graph's unrelated consumer transaction. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.050.100.100.100` Read Accounts receivable > Setup > Advanced notes > Customers advanced notes groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use OverviewGrid/FreeNotesGroup_GroupId, FreeNotesGroup_Name and FreeNotesGroup_Module for exact caller company/customer-group identity. Both grid FreeNotesGroup_Module and detail FreeNotesGroup_Module1 are readonly Customer1/Options[]. - 3. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.
- `99.20.050.100.100.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-customers-advanced-notes-groups version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Customers advanced notes groups in Finance." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c54407v0" microsoftId: "d6689987c54407v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Finance"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c54407v0", "Accounts receivable > Setup > Advanced notes > Customers advanced notes groups"] ---  # Accounts receivable > Setup > Advanced notes > Customers advanced notes groups  ## Description  Customer advanced notes groups provide the grouping structure used to organize advanced notes for customer-facing documents in the Italian localization. The configuration is needed when an organization must maintain reusable note content under controlled groupings rather than entering document wording independently each time. The group list should make note ownership and intended use understandable to users who maintain the related advanced-note setup.  Before creating groups, confirm that the target legal entity uses the applicable Italian functionality and agree how notes should be separated by business purpose, document audience, or regulatory use. Establish concise names, prevent duplicate meanings, and define who can approve wording assigned to each group. The related Customers advanced notes setup page maintains the note content and assignment; this page should remain focused on the grouping taxonomy.  Validate a group by confirming that it is available on the related customer advanced-note setup and that users can distinguish it from vendor-oriented or differently purposed groups. Review the taxonomy when document obligations or localization requirements change. Questions to ask include which customer documents need controlled wording, who owns legal review, and how obsolete groups should be retired. Listen for indicators such as duplicated notes, inconsistent wording, unclear customer-versus-vendor ownership, or localized text maintained outside the system.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness authority is unchanged; unresolved owner/reference/application/lifecycle branches remain qualified.  ## Execution contract  Menu path: `Accounts receivable > Setup > Advanced notes > Customers advanced notes groups` Menu item: `&mi=Display:CustNotesGroup_IT`  ## Grounded source scope  Require caller-authorized `@company`, the named operation, complete requested identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Exact accepted menu, configuration/localization/feature gates, original metadata and richer/manual Description remain controlling. A shared form or label never makes customer/vendor/Project/demand contexts aliases or creates an owning graph edge.  Readonly wrappers, lookup-backed relations and child display inputs are not raw setters. Resolve only the correct context's reference with descriptive identity, fresh row resolution and independently observed application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source without historical Save; empty buffers/observed policy values are not defaults or persistence. No API/public-write capability is inferred from UI fields.  Read inspects existing context and values without New, reference application, Save, activation, printing or generation. Mentions of New controls below describe inspected layouts, not extra actions in Read. Candidate entry is source preparation only, not a business mutation/replay recipe. Future mutation requires separate exact-target/payload authorization, current editable required controls, a genuine commit contract and independently reselected full-identity/all-requested-value comparison with omitted-field before-images. Preserve warning/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Finance`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default. | | `@groupId` | required string | FreeNotesGroup_GroupId1; OverviewGrid/FreeNotesGroup_GroupId exact existing identity within Customer1. | | `@name` | optional string | FreeNotesGroup_Name1; compare actual FreeNotesGroup_Name. | | `@moduleExpected` | comparison only | Both Module/Module1 readonly Customer1/Options[]; exact CustNotesGroup_IT, never a setter. |  ## Specific source boundaries  Customer1 is fixed by exact customer menu and readonly module fields, not another required input. Group identity is company+customer context+ID; vendor2 with matching ID is different. Assignment/document-use, selected lifecycle, approved owner and persistence remain separate requested continuations.  ### Exact context-scoped Read  Operation key: `source:d6689987c54407v0:read`  Expected result: Identify and report the full scoped definition and actual requested values without changing configuration.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use OverviewGrid/FreeNotesGroup_GroupId, FreeNotesGroup_Name and FreeNotesGroup_Module for exact caller company/customer-group identity. Both grid FreeNotesGroup_Module and detail FreeNotesGroup_Module1 are readonly Customer1/Options[]. - 3. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.  ### Named header and supported entry source  Operation key: `source:d6689987c54407v0:createcandidate`  Expected result: Prepare only the source-supported named header or independent requested entry; report actual inputs and exact unresolved reference/application/commit scope, not saved persistence or downstream execution.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual SystemDefinedNewButton exposes required FreeNotesGroup_GroupId1 and optional FreeNotesGroup_Name1. Module is selected by the exact customer menu and is not a writable enum or another required caller input.

#### Inspect Accounts receivable > Setup > Advanced notes > Customers advanced notes setup (99.20.050.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: Accounts receivable > Setup > Advanced notes > Customers advanced notes setup
- Menu item: &mi=Display:CustFreeNotes_IT
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Accounts receivable > Setup > Advanced notes > Customers advanced notes setup through &mi=Display:CustFreeNotes_IT. Technical F&O printed-document notes, branding/images or purchasing-document sorting definition; not the graph's unrelated consumer transaction. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.050.100.110.100` Read Accounts receivable > Setup > Advanced notes > Customers advanced notes setup — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Choose actual Header/HeaderGrid versus Lines/LinesGrid before matching a note rule. Full identity includes company/customer context, header-versus-line, account code/relation, line item code/relation when applicable, restriction and document flags. Note text is not an immutable unique identifier. - 3. Header NewHeaderNote exposes CustVendFreeNotesHeader_CustVendCode Table0/Group1/All2, lookup-backed CustVendFreeNotesHeader_CustVendRelation and CustVendFreeNotesHeader_Restriction Internal0/External1. - 4. Customer header has SIX actual checkboxes: CustVendFreeNotesHeader_OnQuotation, OnConfirmation, OnPickingList, OnPackingSlip, OnInvoice and OnFreeTextInvoice. CustVendFreeNotesHeader_Text is multiline default text used when language-specific text is not found. - 5. Fresh Lines/NewLine independently exposes CustVendFreeNotesLines_CustVendCode and ItemCode, each Table0/Group1/All2, separate lookup-backed CustVendRelation/ItemRelation and Restriction Internal0/External1. - 6. Customer line has FIVE actual checkboxes OnQuotation/OnConfirmation/OnPickingList/OnPackingSlip/OnInvoice, plus CustVendFreeNotesLines_Text. Do not copy the header Free text invoice flag into line setters. - 7. LanguageTxt_Header and LanguageTxt_Lines actual Translations buttons are distinct observed child entry points, not inspected/applied translations. - 8. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.
- `99.20.050.100.110.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-customers-advanced-notes-setup version: "2.0-pilot" description: "Use when configuring, maintaining, or verifying Customers advanced notes setup in Finance." metadata: kind: "deliverable-skill" schemaVersion: "2.0-pilot" effectiveId: "d6689987c54408v0" microsoftId: "d6689987c54408v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Finance"] sourceEnvironment: "https://finance.sandbox.operations.dynamics.com" sourceProductVersion: "10.0.48 (10.0.2645.111)" sourcePlatformVersion: "Update72 (7.0.7996.102)" sourceVersionObservedAt: "2026-09-30T04:06:30Z" aliases: ["d6689987c54408v0", "Accounts receivable > Setup > Advanced notes > Customers advanced notes setup"] ---  # Accounts receivable > Setup > Advanced notes > Customers advanced notes setup  ## Description  Customers advanced notes setup maintains reusable customer-facing note content for the Italian localization. It supports organizations that need governed wording to be available for applicable customer documents instead of relying on manually retyped text. The setup should preserve the distinction between customer notes and the related vendor advanced-note configuration, while using the advanced-note groups established on the sibling page.  Before maintaining notes, confirm that the target legal entity uses the applicable Italian functionality, create the required note groups, and agree which business or compliance owner approves the wording. Define a lifecycle for translations, revisions, and retirement so obsolete language is not selected for new documents.  Validate with a representative customer document supported by the localization and confirm that the intended note is available in the expected context and language. Questions to ask include which wording is mandatory, what determines applicability, and who approves changes. Listen for indicators such as document-specific exceptions, multilingual content, duplicated free text, or regulatory wording maintained in external files.  ## Used by business processes  ## Source qualification  Detailed context-scoped source is supplied below. Existing execution/readiness authority is unchanged; unresolved owner/reference/application/lifecycle branches remain qualified.  ## Execution contract  Menu path: `Accounts receivable > Setup > Advanced notes > Customers advanced notes setup` Menu item: `&mi=Display:CustFreeNotes_IT`  ## Grounded source scope  Require caller-authorized `@company`, the named operation, complete requested identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Exact accepted menu, configuration/localization/feature gates, original metadata and richer/manual Description remain controlling. A shared form or label never makes customer/vendor/Project/demand contexts aliases or creates an owning graph edge.  Readonly wrappers, lookup-backed relations and child display inputs are not raw setters. Resolve only the correct context's reference with descriptive identity, fresh row resolution and independently observed application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source without historical Save; empty buffers/observed policy values are not defaults or persistence. No API/public-write capability is inferred from UI fields.  Read inspects existing context and values without New, reference application, Save, activation, printing or generation. Mentions of New controls below describe inspected layouts, not extra actions in Read. Candidate entry is source preparation only, not a business mutation/replay recipe. Future mutation requires separate exact-target/payload authorization, current editable required controls, a genuine commit contract and independently reselected full-identity/all-requested-value comparison with omitted-field before-images. Preserve warning/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Finance`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default. | | `@ruleScope` | required explicit Header or Lines | Choose Header/HeaderGrid versus Lines/LinesGrid before matching or entering; independent NewHeaderNote/NewLine. | | `@accountMode` | explicit enum | CustVendCode Table0/Group1/All2 in the requested header/line context; no default. | | `@accountExpected` | mode-qualified existing reference | CustVendRelation is lookup-backed. Actual Table header Account relation warning, not a universal Group/All rule. | | `@itemMode` | line-only explicit enum | CustVendFreeNotesLines_ItemCode Table0/Group1/All2; separate ItemRelation lookup contract. | | `@restriction` | explicit enum | Requested context Restriction Internal0/External1, never an observed External default. | | `@text` | caller-approved multiline string | Requested Header_Text or Lines_Text; default-language fallback wording is not an immutable unique key. | | `@documentFlags` | explicit context-qualified Boolean object | Header six OnQuotation/OnConfirmation/OnPickingList/OnPackingSlip/OnInvoice/OnFreeTextInvoice; line only first five. | | `@translationsExpected` | optional comparison scope | Distinct LanguageTxt_Header/LanguageTxt_Lines entry points, no applied translation contract. |  ## Specific source boundaries  Six header flags differ from five line flags. Table header Account relation warning is real; initial nominal-success NewLine rendered no entry. Choose Lines independently on a fresh context, never require a saved header or retry an invalid pending header. Account/item lookups, translations and actual document use remain unresolved branches.  ### Exact context-scoped Read  Operation key: `source:d6689987c54408v0:read`  Expected result: Identify and report the full scoped definition and actual requested values without changing configuration.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Choose actual Header/HeaderGrid versus Lines/LinesGrid before matching a note rule. Full identity includes company/customer context, header-versus-line, account code/relation, line item code/relation when applicable, restriction and document flags. Note text is not an immutable unique identifier. - 3. Header NewHeaderNote exposes CustVendFreeNotesHeader_CustVendCode Table0/Group1/All2, lookup-backed CustVendFreeNotesHeader_CustVendRelation and CustVendFreeNotesHeader_Restriction Internal0/External1. - 4. Customer header has SIX actual checkboxes: CustVendFreeNotesHeader_OnQuotation, OnConfirmation, OnPickingList, OnPackingSlip, OnInvoice and OnFreeTextInvoice. CustVendFreeNotesHeader_Text is multiline default text used when language-specific text is not found. - 5. Fresh Lines/NewLine independently exposes CustVendFreeNotesLines_CustVendCode and ItemCode, each Table0/Group1/All2, separate lookup-backed CustVendRelation/ItemRelation and Restriction Internal0/External1. - 6. Customer line has FIVE actual checkboxes OnQuotation/OnConfirmation/OnPickingList/OnPackingSlip/OnInvoice, plus CustVendFreeNotesLines_Text. Do not copy the header Free text invoice flag into line setters. - 7. LanguageTxt_Header and LanguageTxt_Lines actual Translations buttons are distinct observed child entry points, not inspected/applied translations. - 8. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.  ### Named header and supported entry source  Operation key: `source:d6689987c54408v0:createcandidate`  Expected result: Prepare only the source-supported named header or independent requested entry; report actual inputs and exact unresolved reference/application/commit scope, not saved persistence or downstream execution.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Pick requested rule scope/modes first, then resolve the matching account/item lookup contracts and set only caller-approved text/restriction/document flags. Do not set lookup-backed relation strings directly. - 3. The actual blank Table0 header produced Field Account relation must be filled in on tab navigation and again on the first NewLine attempt. Despite nominal tool success, no line row/entry controls appeared in that first attempt. Treat this as a precise Table-context requirement/blocked transition, not success. - 4. For a line-only request choose Lines before any Header New, then its actual NewLine. This independent entry has a positive contract without a saved header; do not retry failed NewLine or continue an invalid pending header. Preserve prior Account-relation warnings as evidence, not a recovery/replay recipe.

#### Inspect Accounts payable > Setup > Advanced notes > Vendors advanced notes groups (99.20.050.100.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: Accounts payable > Setup > Advanced notes > Vendors advanced notes groups
- Menu item: &mi=Display:VendNotesGroup_IT
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Accounts payable > Setup > Advanced notes > Vendors advanced notes groups through &mi=Display:VendNotesGroup_IT. Technical F&O printed-document notes, branding/images or purchasing-document sorting definition; not the graph's unrelated consumer transaction. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.050.100.120.100` Read Accounts payable > Setup > Advanced notes > Vendors advanced notes groups — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use exact vendor menu and OverviewGrid/FreeNotesGroup_GroupId, Name and Module; actual readonly grid/detail module is Vendor2/Options[]. Group ID alone across modules is not full identity. - 3. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.
- `99.20.050.100.120.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-vendors-advanced-notes-groups version: 2.0-grounded-source description: Use for precisely scoped Vendors advanced notes groups source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55061v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55061v0 ---  # Accounts payable > Setup > Advanced notes > Vendors advanced notes groups  ## Description  Vendors advanced notes groups define reusable categories for organizing advanced notes associated with vendor processes. Accounts payable or procurement administrators create groups so related notes can be selected, maintained, and governed consistently instead of relying on an unstructured list. Give each group a clear business purpose and description, distinguish groups by audience or use rather than by temporary supplier circumstances, and establish who may add or retire values. Coordinate the groups with Vendors advanced notes setup, where the note content and applicability are maintained. Validate every group with a representative advanced note and confirm that users can identify the intended category without ambiguity. Questions to ask include what kinds of supplier communication require controlled reusable notes, who owns wording and classification, and where the resulting note must be visible. Listen for indicators such as duplicate note categories, legal text mixed with operational instructions, free-form supplier messages copied repeatedly, unclear translation ownership, or groups whose names do not explain when they should be used.  ## Execution contract  Menu path: `Accounts payable > Setup > Advanced notes > Vendors advanced notes groups` Menu item: `&mi=Display:VendNotesGroup_IT`  ## Grounded source scope  Require caller-authorized `@company`, the named operation, complete requested identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Exact accepted menu, configuration/localization/feature gates, original metadata and richer/manual Description remain controlling. A shared form or label never makes customer/vendor/Project/demand contexts aliases or creates an owning graph edge.  Readonly wrappers, lookup-backed relations and child display inputs are not raw setters. Resolve only the correct context's reference with descriptive identity, fresh row resolution and independently observed application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source without historical Save; empty buffers/observed policy values are not defaults or persistence. No API/public-write capability is inferred from UI fields.  Read inspects existing context and values without New, reference application, Save, activation, printing or generation. Mentions of New controls below describe inspected layouts, not extra actions in Read. Candidate entry is source preparation only, not a business mutation/replay recipe. Future mutation requires separate exact-target/payload authorization, current editable required controls, a genuine commit contract and independently reselected full-identity/all-requested-value comparison with omitted-field before-images. Preserve warning/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Finance`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default. | | `@groupId` | required string | FreeNotesGroup_GroupId1; OverviewGrid/FreeNotesGroup_GroupId within exact Vendor2 context. | | `@name` | optional string | FreeNotesGroup_Name1; actual Name comparison. | | `@moduleExpected` | comparison only | Readonly Module/Module1 Vendor2/Options[] from independent VendNotesGroup_IT, not Customer1. |  ## Specific source boundaries  Independent vendor capture proves Vendor2, not borrowed Customer1. Keep readonly Module and own required group header; assignment/owner/lifecycle/persistence are not established by matching shared form names.  ### Exact context-scoped Read  Operation key: `source:d6689987c55061v0:read`  Expected result: Identify and report the full scoped definition and actual requested values without changing configuration.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use exact vendor menu and OverviewGrid/FreeNotesGroup_GroupId, Name and Module; actual readonly grid/detail module is Vendor2/Options[]. Group ID alone across modules is not full identity. - 3. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.  ### Named header and supported entry source  Operation key: `source:d6689987c55061v0:createcandidate`  Expected result: Prepare only the source-supported named header or independent requested entry; report actual inputs and exact unresolved reference/application/commit scope, not saved persistence or downstream execution.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual New exposes required FreeNotesGroup_GroupId1 and separate Name1. Preserve exact readonly Vendor2; do not author it as a setter or borrow customer module1.

#### Inspect Accounts payable > Setup > Advanced notes > Vendors advanced notes setup (99.20.050.100.130)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: Accounts payable > Setup > Advanced notes > Vendors advanced notes setup
- Menu item: &mi=Display:VendFreeNotes_IT
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Accounts payable > Setup > Advanced notes > Vendors advanced notes setup through &mi=Display:VendFreeNotes_IT. Technical F&O printed-document notes, branding/images or purchasing-document sorting definition; not the graph's unrelated consumer transaction. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.050.100.130.100` Read Accounts payable > Setup > Advanced notes > Vendors advanced notes setup — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open exact vendor menu; identify HeaderGrid versus LinesGrid rule using account mode/relation, item mode/relation for lines, restriction and actual purchase-order applicability. Shared FreeNotes_IT caption is not customer-context proof. - 3. Actual NewHeaderNote exposes CustVendFreeNotesHeader_CustVendCode Table0/Group1/All2, lookup-backed CustVendRelation, Restriction Internal0/External1 and multiline Text with language-specific fallback help. - 4. The only rendered vendor header Checkbox in this New response is CustVendFreeNotesHeader_OnPurchOrder. Inherited quotation/confirmation/picking/packing/invoice/free-text-invoice grid columns do NOT establish available vendor setters or actual values. - 5. After closing the unkeyed header and independently reopening exact vendor menu, Lines/NewLine exposes CustVendFreeNotesLines_CustVendCode and ItemCode Table0/Group1/All2, separate lookup-backed relations, Restriction Internal0/External1, Text and only CustVendFreeNotesLines_OnPurchOrder as rendered Checkbox. - 6. LanguageTxt_Header/LanguageTxt_Lines are observed but uninspected translation entry points; do not infer applied language records. - 7. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.
- `99.20.050.100.130.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-vendors-advanced-notes-setup version: 2.0-grounded-source description: Use for precisely scoped Vendors advanced notes setup source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c55062v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c55062v0 ---  # Accounts payable > Setup > Advanced notes > Vendors advanced notes setup  ## Description  Vendors advanced notes setup maintains reusable note definitions for vendor-related communication or processing. Accounts payable or procurement administrators use the page after advanced note groups have been established, selecting the appropriate group and maintaining clear approved text and applicability for each note. Separate stable policy, legal, or operational wording from transaction-specific comments so users can understand when a reusable note is appropriate. Define ownership, review dates, translations, and retirement procedures where those capabilities are present. Test each definition in its intended business context and language. Questions to ask include which supplier messages must be standardized, what event or document should make each note available, and who approves changes to sensitive wording. Listen for indicators such as users pasting old text into transactions, conflicting versions of legal language, notes appearing on the wrong supplier document, missing translations, or obsolete instructions remaining selectable after a process change.  ## Execution contract  Menu path: `Accounts payable > Setup > Advanced notes > Vendors advanced notes setup` Menu item: `&mi=Display:VendFreeNotes_IT`  ## Grounded source scope  Require caller-authorized `@company`, the named operation, complete requested identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Exact accepted menu, configuration/localization/feature gates, original metadata and richer/manual Description remain controlling. A shared form or label never makes customer/vendor/Project/demand contexts aliases or creates an owning graph edge.  Readonly wrappers, lookup-backed relations and child display inputs are not raw setters. Resolve only the correct context's reference with descriptive identity, fresh row resolution and independently observed application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source without historical Save; empty buffers/observed policy values are not defaults or persistence. No API/public-write capability is inferred from UI fields.  Read inspects existing context and values without New, reference application, Save, activation, printing or generation. Mentions of New controls below describe inspected layouts, not extra actions in Read. Candidate entry is source preparation only, not a business mutation/replay recipe. Future mutation requires separate exact-target/payload authorization, current editable required controls, a genuine commit contract and independently reselected full-identity/all-requested-value comparison with omitted-field before-images. Preserve warning/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Finance`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default. | | `@ruleScope` | required explicit Header or Lines | Independent Header/NewHeaderNote versus Lines/NewLine; exact VendFreeNotes_IT. | | `@accountMode` | explicit enum | Own header/line CustVendCode Table0/Group1/All2; not a customer-context alias. | | `@accountExpected` | mode-qualified existing reference | Lookup-backed CustVendRelation; no raw setter or borrowed customer validation. | | `@itemMode` | line-only explicit enum | ItemCode Table0/Group1/All2 and separate lookup-backed ItemRelation. | | `@restriction` | explicit enum | Internal0/External1 in requested rule scope. | | `@text` | caller-approved multiline string | Header_Text/Lines_Text; actual language fallback help does not verify translation use. | | `@onPurchOrder` | explicit Boolean | Only actual rendered header/line OnPurchOrder checkbox; inherited sales grid columns are not setter contracts. |  ## Specific source boundaries  Vendor source renders only OnPurchOrder on header and line. Do not copy inherited sales columns/customer flags or customer-specific validation. Header/line entry independent; exact reference/application, translations and owner/lifecycle/persistence remain scoped holds.  ### Exact context-scoped Read  Operation key: `source:d6689987c55062v0:read`  Expected result: Identify and report the full scoped definition and actual requested values without changing configuration.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open exact vendor menu; identify HeaderGrid versus LinesGrid rule using account mode/relation, item mode/relation for lines, restriction and actual purchase-order applicability. Shared FreeNotes_IT caption is not customer-context proof. - 3. Actual NewHeaderNote exposes CustVendFreeNotesHeader_CustVendCode Table0/Group1/All2, lookup-backed CustVendRelation, Restriction Internal0/External1 and multiline Text with language-specific fallback help. - 4. The only rendered vendor header Checkbox in this New response is CustVendFreeNotesHeader_OnPurchOrder. Inherited quotation/confirmation/picking/packing/invoice/free-text-invoice grid columns do NOT establish available vendor setters or actual values. - 5. After closing the unkeyed header and independently reopening exact vendor menu, Lines/NewLine exposes CustVendFreeNotesLines_CustVendCode and ItemCode Table0/Group1/All2, separate lookup-backed relations, Restriction Internal0/External1, Text and only CustVendFreeNotesLines_OnPurchOrder as rendered Checkbox. - 6. LanguageTxt_Header/LanguageTxt_Lines are observed but uninspected translation entry points; do not infer applied language records. - 7. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, Save, reference application, activation, printing or generation.  ### Named header and supported entry source  Operation key: `source:d6689987c55062v0:createcandidate`  Expected result: Prepare only the source-supported named header or independent requested entry; report actual inputs and exact unresolved reference/application/commit scope, not saved persistence or downstream execution.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Use requested vendor header/line mode-first scope, exact reference-resolution contracts and requested purchase-order/text/restriction values. Do not borrow customer flags, assume an actual module enum in this form when none is exposed, or require a saved header before the independently observed line entry.

#### Inspect Organization administration > Setup > Document branding > Branding details (99.20.050.100.140)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: Organization administration > Setup > Document branding > Branding details
- Menu item: &mi=Display:SysDocuBrandDetails
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Organization administration > Setup > Document branding > Branding details through &mi=Display:SysDocuBrandDetails. Technical F&O printed-document notes, branding/images or purchasing-document sorting definition; not the graph's unrelated consumer transaction. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.050.100.140.100` Read Organization administration > Setup > Document branding > Branding details — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. SysDocuBrandDetails/Grid navigation has Grid_BrandId, Grid_ReportName and Grid_DesignName; disambiguate requested brand/report/design context rather than treating BrandId alone as necessarily unique. - 3. Initial existing CCUS brand record and its colors are observations. New cleared Overview_BrandId and the color fields while the grid still displayed a CCUS row; do not mistake that residual grid presentation for the new record's identity. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `99.20.050.100.140.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-branding-details version: 2.0-grounded-source description: Use for precisely scoped Branding details source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c56725v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c56725v0 ---  # Organization administration > Setup > Document branding > Branding details  ## Description  Branding details maintain the individual artifacts or detail records used to apply a governed brand to generated documents. Document administrators configure these records after brand identities and required source assets have been agreed with communications and legal owners. The details should express the approved visual or textual identity without changing the underlying business data on the document.  Create separate details where brands, document contexts, legal entities, markets, or effective periods require different presentation. Use clear ownership and version control, and avoid overlapping definitions whose selection would be ambiguous. Validate each detail by associating it with a representative branding scenario and generating the affected document, checking placement, readability, localization, and fallback behavior. Review the setup whenever corporate identity or document templates change.  Questions to ask include which documents need distinct branding, how the applicable brand is selected, and who approves updates. Listen for indicators such as multiple legal identities, regional disclaimers, inconsistent logos or text, manual document editing, obsolete assets, or outputs that use an unintended fallback presentation.  ## Execution contract  Menu path: `Organization administration > Setup > Document branding > Branding details` Menu item: `&mi=Display:SysDocuBrandDetails`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Finance`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@brandContext` | required complete identity object | Grid_BrandId+Grid_ReportName+Grid_DesignName; disambiguate actual uniqueness, never assume brand alone. | | `@brandId` | required New header | Overview_BrandId with actual SysDocuBrands_SysTL lookup, not raw company alias. | | `@reportDesign` | explicit references / optional | Overview_ReportName/Overview_DesignName; dependency/application separately grounded. | | `@colorsExpected` | explicit comparison or requested picker references | AxpDocuBrandDocumentTable_PrimaryColor/SecondaryColor; no invented raw HEX setter. | | `@addressPresentation` | explicit requested object / optional | Readonly LogisticsLocationRecId reference; actual AddressCollapse/AddressDelimiter separate primitives. | | `@contactCopy` | explicit nonsecret object / optional | ContactInfo_Phone/PhoneLocal/TeleFax/Email/URL inputs, not similarly named external Links. | | `@notes` | three explicit optional strings | Notes_NotesLine1/2/3 independently, no template-fill default. | | `@imageReferencesExpected` | three explicit existing references / optional | Image1Name/2Name/3Name are lookup-backed names, not upload/binary setters. |  ## Specific source boundaries  Brand/report/design identity and five actual tabs. Readonly address reference, colors/image-name pickers and report/design dependencies do not authorize raw setters. Links are not contact input controls or external navigation. Header New clearing and residual CCUS grid row are distinct.  ### Exact context-scoped Read  Operation key: `source:d6689987c56725v0:read`  Expected result: Return the requested report/design-scoped branding details and approved presentation/reference values. Successful document generation, image placement and template selection are separate outcomes, not proved by reading or defining the header.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. SysDocuBrandDetails/Grid navigation has Grid_BrandId, Grid_ReportName and Grid_DesignName; disambiguate requested brand/report/design context rather than treating BrandId alone as necessarily unique. - 3. Initial existing CCUS brand record and its colors are observations. New cleared Overview_BrandId and the color fields while the grid still displayed a CCUS row; do not mistake that residual grid presentation for the new record's identity. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c56725v0:createcandidate`  Expected result: Return the requested report/design-scoped branding details and approved presentation/reference values. Successful document generation, image placement and template selection are separate outcomes, not proved by reading or defining the header.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual New shows required Overview_BrandId and separate lookup-capable Overview_ReportName/Overview_DesignName. Brand lookup opens SysDocuBrands_SysTL/Grid/Sel and SysGen_Description; it is a brand reference, not a raw legal-entity setter despite observed ID=CCUS. - 3. TabPageColor has lookup-capable AxpDocuBrandDocumentTable_PrimaryColor/SecondaryColor, labelled Foreground color.../Background color. Observed existing #999999/#CCCCCC are not approved colors or proof of a raw HEX setter. - 4. TabPageAddress has readonly lookup wrapper AxpDocuBrandDocumentTable_LogisticsLocationRecId, AddressCollapse checkbox and AddressDelimiter input. A location display name is not its raw reference value. - 5. TabPageContactInfo has ContactInfo_Phone, PhoneLocal, TeleFax, Email and URL inputs. Their similarly named Links are not editing controls and must not be used to place calls or open external addresses. - 6. TabPageNotes has three independent inputs Notes_NotesLine1/2/3. TabPageImages has lookup-capable AxpDocuBrandDocumentTable_Image1Name/2Name/3Name for primary/secondary/tertiary images, not file-upload or image-binary fields.

#### Inspect Organization administration > Setup > Document branding > Document images (99.20.050.100.150)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Finance
- Menu path: Organization administration > Setup > Document branding > Document images
- Menu item: &mi=Display:SysDocuBrandImages
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Organization administration > Setup > Document branding > Document images through &mi=Display:SysDocuBrandImages. Technical F&O printed-document notes, branding/images or purchasing-document sorting definition; not the graph's unrelated consumer transaction. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.050.100.150.100` Read Organization administration > Setup > Document branding > Document images — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open SysDocuBrandImages. Grid/Grid_Name and Grid_Description identify image definitions; Overview_Name is required and Overview_Description separate. ImageTab provides ChangeImageButton/RemoveImageButton. - 3. Navigate the exact requested image before operating on an existing asset; replacing/removing an image may affect consumers and is not equivalent to deleting the definition. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `99.20.050.100.150.110` Prepare: Named header and supported entry source — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-document-images version: 2.0-grounded-source description: Use for precisely scoped Document images source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c56727v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Finance aliases: - d6689987c56727v0 ---  # Organization administration > Setup > Document branding > Document images  ## Description  Document images provide a governed library of image assets that can be referenced by document-branding details. Document administrators maintain approved visual assets so generated documents can reuse consistent imagery instead of embedding uncontrolled copies. Typical governance concerns include recognizable naming, image quality, ownership, replacement, and alignment with the brand records that consume the asset.  Add only approved images and distinguish variants by purpose, brand, locale, or effective use where necessary. Avoid duplicates and do not overwrite an established asset with materially different meaning without assessing existing branding details. Validate an image through a representative generated document, checking scale, clarity, placement, accessibility, and output across supported formats. Retire obsolete assets under a controlled process so existing documents and templates are not unexpectedly affected.  Questions to ask include which outputs consume each asset, who approves visual changes, and how regional variants are governed. Listen for indicators such as copied logos in multiple places, low-resolution output, outdated branding, unclear asset ownership, inconsistent regional imagery, or manual corrections after document generation.  ## Execution contract  Menu path: `Organization administration > Setup > Document branding > Document images` Menu item: `&mi=Display:SysDocuBrandImages`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Finance`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@imageName` | required string | Overview_Name; Grid_Name exact library selector. | | `@description` | optional string | Overview_Description/Grid_Description. | | `@assetExpected` | comparison / optional | Existing image content identity and consumers; no file path/binary setter in captured SysGetFileFromUser dialog. |  ## Specific source boundaries  Named image header source is positive; actual asset-content upload remains unavailable. ChangeImage opens SysGetFileFromUser with visible Cancel and plain File no-match, not a supported file/path setter. Replacement/removal affects consumers and is not definition deletion.  ### Exact context-scoped Read  Operation key: `source:d6689987c56727v0:read`  Expected result: Distinguish a named image-library header from an actual uploaded, previewed, reusable asset. Only the latter would satisfy the asset-content portion of the business intent.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open SysDocuBrandImages. Grid/Grid_Name and Grid_Description identify image definitions; Overview_Name is required and Overview_Description separate. ImageTab provides ChangeImageButton/RemoveImageButton. - 3. Navigate the exact requested image before operating on an existing asset; replacing/removing an image may affect consumers and is not equivalent to deleting the definition. - 4. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Named header and supported entry source  Operation key: `source:d6689987c56727v0:createcandidate`  Expected result: Distinguish a named image-library header from an actual uploaded, previewed, reusable asset. Only the latter would satisfy the asset-content portion of the business intent.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. SystemDefinedNewButton invoked actual unkeyed header. ChangeImageButton opens SysGetFileFromUser/Select a file, with visible Cancel only. - 3. Exact File search returns plain successful no-match on SysGetFileFromUser. Actual Cancel exits the dialog without selecting or uploading a file. Name/description source can be retained, but do not claim a file chooser, path setter, accepted format/size, successful upload or validated image from this response.

#### Inspect Procurement and sourcing > Setup > Forms > Form sorting parameters (99.20.050.100.160)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Setup > Forms > Form sorting parameters
- Menu item: &mi=Display:PurchFormLetterSortingParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Read-only inspection of Procurement and sourcing > Setup > Forms > Form sorting parameters through &mi=Display:PurchFormLetterSortingParameters. Technical F&O printed-document notes, branding/images or purchasing-document sorting definition; not the graph's unrelated consumer transaction. Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.

Test cases:

- `99.20.050.100.160.100` Read Procurement and sourcing > Setup > Forms > Form sorting parameters — Read only. Source restrictions and parent/child/company identity are part of the contract. No generic CRUD, external status promotion or live execution.  Exact source contract: - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open the exact menu in caller company. Choose tabPageSetupRequisition, tabPageSetupReceiptsList or tabPageSetupPackingSlip for Requisition, Receipts list or Product receipt respectively; do not reuse one context's field set for another. - 3. Read GroupRequisition_Panel_ViewAvailable/ViewSelected, GroupReceiptsList_Panel_ViewAvailable/ViewSelected or GroupPackingSlip_Panel_ViewAvailable/ViewSelected. Available lists exposed33,18,36 rows respectively; all selected lists were empty in this observation. - 4. Each available list exposes Columns=[] and blank-key row values. Requisition repeats Amount in transaction currency at several row positions; Product receipt repeats Company. Resolve actual stable field identity before matching duplicate labels; ordinal positions are observations, not durable field IDs. - 5. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.
- `99.20.050.100.160.110` Prepare: Requested configuration source and application boundary — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-form-sorting-parameters-purchformlettersortingparameters version: "2.0-profile-compiled" description: "Use when configuring, maintaining, or verifying On the Form sorting parameters page, set up the sorting order for requisitions, receipt lists, packing slips, and invoices. in Supply Chain Management." metadata: kind: "deliverable-skill" schemaVersion: "2.0-profile-compiled" effectiveId: "d6689987c58217v0" microsoftId: "d6689987c58217v0" deliverableType: "Configuration" executionStatus: "blocked-evidence" publicationReadiness: "draft" statusReasonCodes: [] products: ["Supply Chain Management"] aliases: ["d6689987c58217v0", "Procurement and sourcing > Setup > Forms > Form sorting parameters", "PurchFormLetterSortingParameters", "mia-dlv-form-sorting-parameters-d6689987c58217v0"] ---  # Procurement and sourcing > Setup > Forms > Form sorting parameters  ## Description  On the Form sorting parameters page, set up the sorting order for requisitions, receipt lists, packing slips, and invoices.  ## Parameter-form contract  Menu path: `Procurement and sourcing > Setup > Forms > Form sorting parameters` Menu item: `PurchFormLetterSortingParameters` Canonical form profile: `docs/kb/d365fo/form-profiles/forms/PurchFormLetterSortingParameters.json` Parameter map: `docs/kb/d365fo/parameters/procurement-and-sourcing/purchformlettersortingparameters.json`  The parameter map is the grounding source for field identities, process links, allowed values, and reference evidence. Its fields are intentionally not duplicated in this Skill.  Runtime inputs are only the process-scoped approved field/value slice supplied by the user or project context. Captured samples are evidence, not defaults. Change only fields explicitly supplied in that approved slice; never infer, fill, or reset omitted fields.  ## Evidence status  Three current context-specific available/selected-list Read procedures are grounded below. Stable duplicate-label binding and Add/reorder/remove/application remain scoped write-contract holds; supported Read does not authorize them.  ## Procedure grounding  Current source grounds the detailed Read below. The historical parameter map remains context; no sorting write/commit contract is promoted.  ## Runtime guidance  - Parameter map: `docs/kb/d365fo/parameters/procurement-and-sourcing/purchformlettersortingparameters.json` - Parameter index: `docs/kb/d365fo/parameters/index.json` (`sha256:ce91b7493d68a737005f7551ed5f3feb2bec3479265d43e893fe7053db385251`) - Decision: `specs/mia-skill-forge/ards/ARD-0076-parameter-deliverables-shared-attribute-and-value-supersession.md`  <!-- BEGIN GENERATED PARAMETER INFLUENCES --> ## Parameter field influence graph  - Graph: `docs/kb/parameter-form-graphs/d6689987c58217v0.parameter-form.graph.json` - Captured fields: 3 - Resolved non-ordering L4 relationships: 3 - Curated number-sequence relationships: 0 - Review gaps: 0 - These links are informational influences and do not create execution prerequisites. <!-- END GENERATED PARAMETER INFLUENCES -->  ## Execution contract  Menu path: `Procurement and sourcing > Setup > Forms > Form sorting parameters` Menu item: `&mi=Display:PurchFormLetterSortingParameters`  ## Grounded source scope  Require caller-approved `@company`, the named operation, complete existing-record or requested new-definition identity and only its explicit inputs. Preserve omission versus intentional blank, false and zero. Accepted catalog Description and retained richer/fallback business copy are distinct; neither is rewritten. Keep existing metadata execution/readiness authority and all target configuration/localization/feature gates. Source authoring is not execution permission or an approved owning graph.  Read uses the exact accepted menu/context and freshly resolved unique full identity, including actual parent, period, report/design, module/reference or company discriminators. Missing or ambiguous identities remain explicit discrepancies, not a first-row choice or a new fixture. Filtering clears marks; specify the intended marking and inspect actual returned state rather than assume an Unmarked request was honored. Read/inspection does not commit, generate, apply references or trigger business effects.  Readonly ReferenceGroup wrappers and child display inputs/Links are not raw setters. HasLookup does not establish editability or compatibility. Resolve exact approved reference through its actual context-specific lookup and descriptive identity, fresh pagination/row resolution and actual parent application; unresolved application stays a precise requested-branch hold. Null/omitted editability is unknown. A named positive New header remains positive source even without historical Save; empty buffers/zeroes/current policy values are not defaults or persistence. Child entry, selected-record lifecycle, owner, domain and application gaps do not erase basic header source.  The candidate procedures below describe bounded source-supported preparation, not a write/replay recipe. Future mutation requires separate authorization for the exact target/payload, current editable required controls, genuine commit control and independently reselected full-identity/all-requested-value comparison plus omitted-field before-images. Client options use actual OK, task dialogs their actual Ok, image content has no supported upload contract, and parameter/number mappings do not acquire a generic Save guarantee. Preserve warnings/errors/uncertain effects and stop without retry, silent field removal, policy default, reference substitution or transport switch.  ## Retained target gates  - Products MS BPC: `Supply Chain Management` - Configuration keys MS BPC: `LogisticsBasic`  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | explicit authorized scope | Observed CCUS is not a default; preserve any wider actual setting scope. | | `@documentContext` | required exact enum | Requisition/tabPageSetupRequisition; Receipts list/tabPageSetupReceiptsList; Product receipt/tabPageSetupPackingSlip. | | `@criteriaExpected` | explicit ordering comparisons | Actual context-specific ViewAvailable/ViewSelected; duplicate blank-column labels require stable field identity, not row ordinal. | | `@proposedSorting` | explicit future change scope / optional | Only actual context Add observed; no Remove/Up/Down/ascending/descending or persistence contract. |  ## Specific source boundaries  Three actual document contexts, available/selected lists and duplicate blank-key labels. Existing write-contract hold applies only to Add/reorder/remove/application, not supported Read. No invented invoices context or stable field mapping from row positions.  ### Exact context-scoped Read  Operation key: `source:d6689987c58217v0:read`  Expected result: A context-qualified report of available criteria and actual selected ordering. A changed sort order is not established by inspecting the available list.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Open the exact menu in caller company. Choose tabPageSetupRequisition, tabPageSetupReceiptsList or tabPageSetupPackingSlip for Requisition, Receipts list or Product receipt respectively; do not reuse one context's field set for another. - 3. Read GroupRequisition_Panel_ViewAvailable/ViewSelected, GroupReceiptsList_Panel_ViewAvailable/ViewSelected or GroupPackingSlip_Panel_ViewAvailable/ViewSelected. Available lists exposed33,18,36 rows respectively; all selected lists were empty in this observation. - 4. Each available list exposes Columns=[] and blank-key row values. Requisition repeats Amount in transaction currency at several row positions; Product receipt repeats Company. Resolve actual stable field identity before matching duplicate labels; ordinal positions are observations, not durable field IDs. - 5. Return actual values and complete matched scope, or exact missing/ambiguous/different identity; leave configuration unchanged without New, reference application, Save, OK, generation or activation.  ### Requested configuration source and application boundary  Operation key: `source:d6689987c58217v0:configurecandidate`  Expected result: A context-qualified report of available criteria and actual selected ordering. A changed sort order is not established by inspecting the available list.  - 1. Bind only this operation's explicit inputs, exact accepted menu/context and caller-authorized scope; observe the readonly/reference/domain/commit boundaries above. No automatic policy or business execution. - 2. Actual context-specific GroupRequisition_Panel_Add, GroupReceiptsList_Panel_Add and GroupPackingSlip_Panel_Add are observed, but were not invoked because they alter existing parameter setup rather than an unkeyed new header. - 3. Require caller document context and approved ordered sorting criteria only for a requested change. Do not synthesize ascending/descending toggles, Remove/Up/Down controls, duplicate-label mappings or success after Add.

#### Inspect InventNotesGroup_IT configuration (99.20.050.100.170)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: InventNotesGroup_IT
- Functional area: Functional areas > Information technology > Applications > System administration

Inventory free-notes group, preserving InventNotesGroup_IT and Inventory=0; not a Sales/Purchase alias. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `99.20.050.100.170.100` Inspect only Inventory-context advanced-note groups. Confirm readonly Module/Module1 is Inventory (observed value 0), never customer/vendor context or a caller-default setter. — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@recordKey", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

#### Inspect VendFormLetterSortingParameters configuration (99.20.050.100.180)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: VendFormLetterSortingParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Actual purchase form-letter sorting Available/Selected inspection, leaving with Cancel. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `99.20.050.100.180.100` Inspect vendor invoice sorting without applying changes — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@expectedSortLabels" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

### Manage print management settings in bulk with Docentric in Dynamics 365 finance and operations apps (99.20.050.105)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Common
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

This scenario includes a Marketplace solution.

### Print documents to the print archive in finance and operations apps (99.20.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Find documents in Print archive with Docentric in Dynamics 365 finance and operations apps (99.20.050.205)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Common
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

This scenario includes a solution from the Marketplace.

### Install and manage document routing agents in Copilot Studio (99.20.050.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Information technology > Applications > System administration

### Print documents from Customer Engagement apps (99.20.050.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage printing from finance and operations apps (99.20.050.450)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Organization structure

Manage printing from finance and operations apps groups setup activities for this policy area.

#### Create and configure manage network printer in Dynamics 365 Finance (99.20.050.450.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Network printers
- Menu item: SysCorpNetPrinters
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Manage network printers setup surface to configure setup data for Manage printing from finance and operations apps.

Test cases:

- `99.20.050.450.310.100` View manage network printer — Validate view manage network printer using the profiled setup surface.
- `99.20.050.450.310.200` Record info — Validate record info using the profiled setup surface.
- `99.20.050.450.310.300` Read mode — Validate read mode using the profiled setup surface.
- `99.20.050.450.310.400` Revert — Validate revert using the profiled setup surface.
- `99.20.050.450.310.500` 0 — Validate 0 using the profiled setup surface.

## Configure and maintain electronically generated documents (99.20.060.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Administer to operate

### Set up electronic reporting using a template in Dynamics 365 Finance (99.20.060.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Set up an electronic reporting configuration on the Configurations page (99.20.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Organization administration > Workspaces > Electronic reporting > Reporting configurations
- Menu item: ERSolutionTable
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-configuration; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-er-configure-parameters; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-import-ger-configurations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-action-dependent-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-advanced-formula-editor; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-app-specific-parameters-configure-format; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-app-specific-parameters-set-up; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-automate-testing; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-backup-storage-templates; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-barcode-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-change-page-layout-properties-of-template; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-components-inspections; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-configure-data-import-batch; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-debug-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word-suppress-controls; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-zpl-labels; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-failure-handling; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-archive; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-email; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-file; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-powerbi; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-print; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-screen; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-export-import-replicate-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-extended-format-lookup; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-lookup-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-migration-cleanup; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-multiple-model-mappings; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-named-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-output-conversion-to-pdf; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-output-unfolding; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-parse-incoming-documents; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-quick-start1-new-solution; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-quick-start2-customize-report; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-quick-start3-customize-report; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-region-dependent-model-mapping; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-troubleshoot-perf-issues-in-configurations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/general-electronic-reporting-manage-configuration-lifecycle; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/generate-electronic-documents-update-application-data; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/modify-electronic-reporting-format-reapply-excel-template; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/relative-path-data-bindings-er-models-format; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-define-model-mapping-select-data-sources-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-configuration-word-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-domain-specific-data-model-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-reports-openxml-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-3; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-5; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-3; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-configuration-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-3; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-horizontal-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-horizontal-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-import-configuration-lifecycle-services; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-map-components-data-model-elements--2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-map-data-model-selected-data-sources-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-required-configurations-import-data; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-upgrade-format; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-upload-configuration-into-lifecycle-services; https://learn.microsoft.com/dynamics365/finance/dev-itpro/extend-tax-engine-configuration-for-slab-price; https://learn.microsoft.com/dynamics365/finance/dev-itpro/extend-tax-engine-configurations; https://learn.microsoft.com/dynamics365/finance/dev-itpro/tax-engine-applicability; https://learn.microsoft.com/dynamics365/finance/dev-itpro/tax-engine-import-configuration; https://learn.microsoft.com/dynamics365/finance/dev-itpro/tax-engine-integration; https://learn.microsoft.com/dynamics365/finance/general-ledger/tax-engine; https://learn.microsoft.com/dynamics365/finance/localizations/germany/customize-german-audit-file-configuration; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-electronic-ledger-accounting-statements; https://learn.microsoft.com/dynamics365/finance/localizations/india/tax-engine-create-tax-component; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00010-gst-gaf-files-required-format

On the Configurations page, perform the work that backs "Set up electronic reporting using a template in Dynamics 365 Finance".

Test cases:

- `99.20.060.100.100.200` View a Configurations record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.060.100.100.300` Update a Configurations record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.060.100.100.400` Delete a Configurations record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect ERArchivedJobs configuration (99.20.060.100.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: ERArchivedJobs
- Functional area: Functional areas > Information technology > Applications > System administration

Archived electronic-reporting job inspection, not executing or rerunning a job. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `99.20.060.100.110.100` Inspect archived electronic-reporting job status — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@jobCriteria", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

#### Review electronic reporting configuration providers in Dynamics 365 Finance (99.20.060.100.200)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Configuration provider table
- Menu item: &mi=Display:ERVendorTable
- Functional area: Functional areas > Information technology > Applications > System administration

Review provider names and internet addresses without changing data. During discovery, ask who owns custom formats, which organization publishes them, and how third-party content is distinguished. Listen for personal provider identities, duplicate names, obsolete domains, or unclear publishing ownership.

Test cases:

- `99.20.060.100.200.100` View electronic reporting configuration providers — Review the captured provider fields without changing data.

#### Review electronic reporting destinations in Dynamics 365 Finance (99.20.060.100.300)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Electronic reporting destination
- Menu item: &mi=Display:ERFormatDestination
- Functional area: Functional areas > Information technology > Applications > System administration

Review format references, file components, and captured routing settings without changing data. During discovery, ask who receives each output, which failures stop processing, and what evidence must be archived. Listen for manual file movement, silent delivery failures, company-specific inconsistencies, or unintended recipients.

Test cases:

- `99.20.060.100.300.100` View electronic reporting destinations — Review the captured destination reference, tabs, and file-destination columns without changing data.

#### Review electronic reporting jobs in Dynamics 365 Finance (99.20.060.100.400)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Electronic reporting jobs
- Menu item: &mi=Display:ERFormatMappingRunJobTable
- Functional area: Functional areas > Information technology > Applications > System administration

Review captured electronic reporting job status, timing, archive, file, and batch references without deleting records or opening uncaptured surfaces. During discovery, ask which jobs are time-critical, who responds to failures, and how long outputs and logs remain available. Listen for missing files, recurring retries, stalled work, or fragmented support investigation.

Test cases:

- `99.20.060.100.400.100` View electronic reporting jobs — Review the captured electronic reporting job columns without changing data or opening uncaptured details.

#### Review electronic reporting sources in Dynamics 365 Finance (99.20.060.100.500)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Electronic reporting source
- Menu item: &mi=Display:ERImportFormatSource
- Functional area: Functional areas > Information technology > Applications > System administration

Review format, source name, file mask, sort setting, and captured Settings indicator without changing data. During discovery, ask who produces files, how duplicates and late arrivals are handled, and what evidence is retained after import. Listen for manual renaming, incorrect ordering, duplicate records, or indistinguishable failed files.

Test cases:

- `99.20.060.100.500.100` View electronic reporting sources — Review the captured format and file-source fields without changing data.

#### Review electronic reporting file states and source logs in Dynamics 365 Finance (99.20.060.100.600)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > File states for the sources
- Menu item: &mi=Display:ERImportFormatFileSourceStateTable
- Functional area: Functional areas > Information technology > Applications > System administration

Review captured electronic-reporting file-source, file-status, and source-log information without changing data. During discovery, ask which import formats and source types require monitoring, who owns failed-file triage, and what log-retention rules apply. Listen for recurring status errors, unclear source ownership, missing failure evidence, or unapproved log deletion.

Test cases:

- `99.20.060.100.600.100` View electronic reporting file states and source logs — Test type: Read. Review only the exact captured tabs and grid columns; do not save or delete logs.

#### Review legal entity filters for electronic reporting formats in Dynamics 365 Finance (99.20.060.100.700)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Legal entity filter for formats
- Menu item: &mi=Display:ERFormatMappingLegalEntityFilterTable
- Functional area: Functional areas > Information technology > Applications > System administration

Review captured format, hierarchy, draft-use, and company values without changing the filter. During discovery, ask which legal entities may use each format, which hierarchy supplies membership, and who authorizes draft use. Listen for duplicated formats used only for access control, newly added companies missing outputs, overbroad filters, or draft formats exposed without approval.

Test cases:

- `99.20.060.100.700.100` View a legal entity filter for an electronic reporting format — Test type: Read. Review the exact captured grid columns without changing the filter.

### Modify an electronic reporting template in Dynamics 365 Finance (99.20.060.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Modify an electronic reporting configuration on the Configurations page (99.20.060.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Organization administration > Workspaces > Electronic reporting > Reporting configurations
- Menu item: ERSolutionTable
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-configuration; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-er-configure-parameters; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/electronic-reporting-import-ger-configurations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-action-dependent-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-advanced-formula-editor; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-app-specific-parameters-configure-format; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-app-specific-parameters-set-up; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-automate-testing; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-backup-storage-templates; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-barcode-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-change-page-layout-properties-of-template; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-components-inspections; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-configure-data-import-batch; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-debug-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word-suppress-controls; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-zpl-labels; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-failure-handling; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-archive; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-email; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-file; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-powerbi; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-print; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-screen; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-export-import-replicate-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-extended-format-lookup; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-lookup-data-sources; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-migration-cleanup; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-multiple-model-mappings; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-named-destinations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-output-conversion-to-pdf; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-output-unfolding; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-parse-incoming-documents; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-quick-start1-new-solution; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-quick-start2-customize-report; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-quick-start3-customize-report; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-region-dependent-model-mapping; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-troubleshoot-perf-issues-in-configurations; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/general-electronic-reporting-manage-configuration-lifecycle; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/generate-electronic-documents-update-application-data; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/modify-electronic-reporting-format-reapply-excel-template; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/relative-path-data-bindings-er-models-format; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-define-model-mapping-select-data-sources-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-configuration-word-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-domain-specific-data-model-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-reports-openxml-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-3; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-document-management-files-5; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-3; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-financial-dimensions-data-source-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-configuration-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-3; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-format-counting-summing-4; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-horizontal-1; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-horizontal-2; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-import-configuration-lifecycle-services; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-map-components-data-model-elements--2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-map-data-model-selected-data-sources-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-required-configurations-import-data; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-upgrade-format; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-upload-configuration-into-lifecycle-services; https://learn.microsoft.com/dynamics365/finance/dev-itpro/extend-tax-engine-configuration-for-slab-price; https://learn.microsoft.com/dynamics365/finance/dev-itpro/extend-tax-engine-configurations; https://learn.microsoft.com/dynamics365/finance/dev-itpro/tax-engine-applicability; https://learn.microsoft.com/dynamics365/finance/dev-itpro/tax-engine-import-configuration; https://learn.microsoft.com/dynamics365/finance/dev-itpro/tax-engine-integration; https://learn.microsoft.com/dynamics365/finance/general-ledger/tax-engine; https://learn.microsoft.com/dynamics365/finance/localizations/germany/customize-german-audit-file-configuration; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-electronic-ledger-accounting-statements; https://learn.microsoft.com/dynamics365/finance/localizations/india/tax-engine-create-tax-component; https://learn.microsoft.com/dynamics365/finance/localizations/malaysia/my-00010-gst-gaf-files-required-format

On the Configurations page, perform the work that backs "Modify an electronic reporting template in Dynamics 365 Finance".

Test cases:

- `99.20.060.200.100.200` View a Configurations record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.060.200.100.300` Update a Configurations record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.060.200.100.400` Delete a Configurations record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Review electronic reporting configuration debug logs in Dynamics 365 Finance (99.20.060.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Configurations debug logs
- Menu item: &mi=Display:ERConfigurationDebugLogs
- Functional area: Functional areas > Information technology > Applications > System administration

Review captured electronic reporting run and entry diagnostics without changing or deleting logs. During discovery, ask which failures require retained evidence, who investigates format issues, and how diagnostic data is secured. Listen for unexplained failures, screenshot-based support, excessive log growth, or premature evidence deletion.

Test cases:

- `99.20.060.200.200.100` View electronic reporting configuration debug logs — Review the captured run-log and run-log-entry grids without changing data.

#### Configure temporary storage for business document templates in Dynamics 365 Finance (99.20.060.200.300)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: General ledger
- Products: Finance
- Menu item: ERBDParameters
- Functional area: Functional areas > Information technology > Applications > System administration

Configure the existing SharePoint document type used as temporary storage for editing business document templates. Respect the documented company-specific document-type resolution and existing storage/access prerequisites; do not create types or change SharePoint integration.

Test cases:

- `99.20.060.200.300.100` Set the temporary SharePoint document type — ### Set the temporary SharePoint document type  Required inputs: - `@documentType`: existing document type with Class Attach file, Group File, Location SharePoint. - `@environment`: explicit target environment. - `@companyContext`: explicit company context; setting has cross-company effect.  Expected result: The reopened parameter resolves to the intended SharePoint document type, or the result explicitly records that persistence was not established.  - 1. Confirm that the intended SharePoint document type already exists and its storage is configured. Do not create a document type or change SharePoint integration within this parameter operation. - 2. With the existing Maintain Business document management parameters duty or equivalent existing access, go to Organization administration > Electronic reporting > Business document management > Business document parameters. - 3. On Attachments, select @documentType in SharePoint document type. Use the actual named field, not the cached noneditable link as a fabricated editor binding. - 4. Account for the documented company-specific document-type resolution: the chosen type can also be used in another company when no company-specific type exists. Do not describe this parameter as isolated by @companyContext. - 5. The public article specifies parameter assignment but no separate Save or confirmation command. Do not invent one. Independently reopen Business document parameters and read SharePoint document type; report persisted only when the exact selected type is retained, otherwise report not verified and stop. - 6. Online template editing, Office licensing, and opening an editable business document are separate dependent activities; do not perform them merely to verify this setting.

#### Configure access permissions for editing business document templates in Dynamics 365 Finance (99.20.060.200.400)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: General ledger
- Products: Finance
- Menu item: ERBDRowLevelSecurityAccessEditor
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain role-based template-editing access rules using explicit tag and configuration identities and the global configured-access setting. The permitted template set combines tag matches and explicit configuration rules. Preserve other roles and rules; role assignment and template editing are separate operations.

Test cases:

- `99.20.060.200.400.100` Configure template-editing access rules — ### Configure template-editing access rules  Required inputs: - `@applyConfiguredPermissions`: explicit boolean with reviewed cross-company effect. - `@securityRole`: existing exact role. - `@tagRules`: explicit array of {tagType,id}; empty array means no new tag rules. - `@configurationIds`: explicit array of exact existing ER configuration identities.  Expected result: The intended role rules and global apply setting are independently readable; actual end-user access is not asserted from rule storage alone.  - 1. Use an existing account with access to Configurator of access permissions (ERBDTemplatesSecurity duty or System administrator); do not grant a role to obtain access. - 2. Go to Organization administration > Electronic reporting > Business document management > Manage access permissions. Review the current Apply configured access permissions setting and existing role rules for all legal entities. - 3. Select Access permissions setting. In Settings of access permissions to edit templates, set Apply configured access permissions to @applyConfiguredPermissions and select OK. Changing this setting can change availability for every role; do not silently enable or disable it. - 4. Select Add. In Security roles select precisely @securityRole and select OK. If the role is already configured, select that existing role instead of duplicating it. - 5. For each missing requested @tagRules entry, on Access permissions per tags of configurations select New and set Tag type and ID to the explicit values. Preserve unrelated existing entries. Select Save to store the selected role's rules. - 6. For each missing requested configuration identity, on Access permissions per configurations select Add, mark only the intended entries in Select configuration, select OK, and then Save. - 7. Review Related information for the selected role. The permitted template set combines tag-derived templates and explicitly selected configurations; do not interpret the explicit list as excluding valid tag matches. - 8. Independently reopen the same page, reselect the role, compare both complete requested rule sets and the global setting with the saved request. Configuration IDs remain in rules even if a configuration is deleted; do not assume deleting a template revokes its rule. - 9. Testing a representative user's workspace is separate authorized security validation. Do not impersonate a user, grant ERBDManageTemplates, edit templates or alter any other role.

### Configure electronic messaging system features in finance and operations apps (99.20.060.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure electronic-message fields, statuses, processing actions, executable classes, web applications, and service endpoints used by regulatory messaging integrations.

#### Configure and maintain Additional fields in Dynamics 365 Finance (99.20.060.300.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Additional fields
- Menu item: &mi=Display:EMAdditionalFields
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Additional fields to perform the observed configuration task. Questions to ask include how teams use Additional fields, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.060.300.010.100` Create Additional fields — Prerequisites/setup: use an authorized user and representative Additional fields data. Validate the observed create behavior on Additional fields; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.010.200` View Additional fields — Prerequisites/setup: use an authorized user and representative Additional fields data. Validate the observed view behavior on Additional fields; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.010.300` Update Additional fields — Prerequisites/setup: use an authorized user and representative Additional fields data. Validate the observed update behavior on Additional fields; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.010.400` Delete Additional fields — Prerequisites/setup: use an authorized user and representative Additional fields data. Validate the observed delete behavior on Additional fields; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Electronic message processing in Dynamics 365 Finance (99.20.060.300.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Electronic message processing
- Menu item: &mi=Display:ElectronicMessageProcessing
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Electronic message processing to perform the observed configuration task. Questions to ask include which business conditions determine Company, who owns exceptions affecting Processing, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.060.300.020.100` View Electronic message processing — Prerequisites/setup: use an authorized user and representative Electronic message processing data. Validate the observed view behavior on Electronic message processing; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Executable class settings in Dynamics 365 Finance (99.20.060.300.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Executable class settings
- Menu item: &mi=Display:EMActionClass
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Executable class settings to perform the observed configuration task. Questions to ask include how teams use Executable class settings, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.060.300.030.100` Create Executable class settings — Prerequisites/setup: use an authorized user and representative Executable class settings data. Validate the observed create behavior on Executable class settings; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.030.200` View Executable class settings — Prerequisites/setup: use an authorized user and representative Executable class settings data. Validate the observed view behavior on Executable class settings; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.030.300` Update Executable class settings — Prerequisites/setup: use an authorized user and representative Executable class settings data. Validate the observed update behavior on Executable class settings; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.030.400` Delete Executable class settings — Prerequisites/setup: use an authorized user and representative Executable class settings data. Validate the observed delete behavior on Executable class settings; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Message item statuses in Dynamics 365 Finance (99.20.060.300.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Message item statuses
- Menu item: &mi=Display:ElectronicMessageItemStatus
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Message item statuses to perform the observed configuration task. Questions to ask include which business conditions determine Allow delete, who owns exceptions affecting Description, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.060.300.040.100` Create Message item statuses — Prerequisites/setup: use an authorized user and representative Message item statuses data. Validate the observed create behavior on Message item statuses; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.040.200` View Message item statuses — Prerequisites/setup: use an authorized user and representative Message item statuses data. Validate the observed view behavior on Message item statuses; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.040.300` Delete Message item statuses — Prerequisites/setup: use an authorized user and representative Message item statuses data. Validate the observed delete behavior on Message item statuses; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Message item types in Dynamics 365 Finance (99.20.060.300.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Message item types
- Menu item: &mi=Display:EMItemType
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Message item types to perform the observed configuration task. Questions to ask include how teams use Message item types, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.060.300.050.100` Create Message item types — Prerequisites/setup: use an authorized user and representative Message item types data. Validate the observed create behavior on Message item types; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.050.200` View Message item types — Prerequisites/setup: use an authorized user and representative Message item types data. Validate the observed view behavior on Message item types; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.050.300` Update Message item types — Prerequisites/setup: use an authorized user and representative Message item types data. Validate the observed update behavior on Message item types; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.050.400` Delete Message item types — Prerequisites/setup: use an authorized user and representative Message item types data. Validate the observed delete behavior on Message item types; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Message processing actions in Dynamics 365 Finance (99.20.060.300.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Message processing actions
- Menu item: &mi=Display:ElectronicMessageAction
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Message processing actions to perform the observed configuration task. Questions to ask include which business conditions determine Format mapping, who owns exceptions affecting Message item type, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.060.300.060.100` Create Message processing actions — Prerequisites/setup: use an authorized user and representative Message processing actions data. Validate the observed create behavior on Message processing actions; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.060.200` View Message processing actions — Prerequisites/setup: use an authorized user and representative Message processing actions data. Validate the observed view behavior on Message processing actions; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.060.300` Delete Message processing actions — Prerequisites/setup: use an authorized user and representative Message processing actions data. Validate the observed delete behavior on Message processing actions; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Message statuses in Dynamics 365 Finance (99.20.060.300.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Message statuses
- Menu item: &mi=Display:ElectronicMessageStatus
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Message statuses to perform the observed configuration task. Questions to ask include which business conditions determine Allow delete, who owns exceptions affecting Description, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.060.300.070.100` Create Message statuses — Prerequisites/setup: use an authorized user and representative Message statuses data. Validate the observed create behavior on Message statuses; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.070.200` View Message statuses — Prerequisites/setup: use an authorized user and representative Message statuses data. Validate the observed view behavior on Message statuses; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.070.300` Delete Message statuses — Prerequisites/setup: use an authorized user and representative Message statuses data. Validate the observed delete behavior on Message statuses; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Populate records actions in Dynamics 365 Finance (99.20.060.300.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Populate records actions
- Menu item: &mi=Display:EMActionPopulateRecord
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Populate records action to perform the observed configuration task. Questions to ask include how teams use Populate records actions, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.060.300.080.100` Create Populate records actions — Prerequisites/setup: use an authorized user and representative Populate records actions data. Validate the observed create behavior on Populate records action; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.080.200` View Populate records actions — Prerequisites/setup: use an authorized user and representative Populate records actions data. Validate the observed view behavior on Populate records action; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.080.300` Update Populate records actions — Prerequisites/setup: use an authorized user and representative Populate records actions data. Validate the observed update behavior on Populate records action; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.080.400` Delete Populate records actions — Prerequisites/setup: use an authorized user and representative Populate records actions data. Validate the observed delete behavior on Populate records action; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Web applications in Dynamics 365 Finance (99.20.060.300.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Web applications
- Menu item: &mi=Display:EMWebApplication
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Web applications to perform the observed configuration task. Questions to ask include how teams use Web applications, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.060.300.090.100` Create Web applications — Prerequisites/setup: use an authorized user and representative Web applications data. Validate the observed create behavior on Web applications; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.090.200` View Web applications — Prerequisites/setup: use an authorized user and representative Web applications data. Validate the observed view behavior on Web applications; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.090.300` Update Web applications — Prerequisites/setup: use an authorized user and representative Web applications data. Validate the observed update behavior on Web applications; the page must complete the action without unexpected validation or data loss.
- `99.20.060.300.090.400` Delete Web applications — Prerequisites/setup: use an authorized user and representative Web applications data. Validate the observed delete behavior on Web applications; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Web service settings in Dynamics 365 Finance (99.20.060.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Electronic messages > Web service settings
- Menu item: &mi=Display:EMWebService
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Use Web service settings to perform the observed configuration task. Questions to ask include which business conditions determine Company, who owns exceptions affecting Web service, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.060.300.100.100` View Web service settings — Prerequisites/setup: use an authorized user and representative Web service settings data. Validate the observed view behavior on Web service settings; the page must complete the action without unexpected validation or data loss.

#### Create and maintain electronic document property types in Dynamics 365 Finance (99.20.060.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Setup > Electronic document property types
- Menu item: &mi=Display:EInvoicePropertyTypeTable
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Create electronic document property types using captured classification, sorting, description, and applicability columns. Ask which electronic-document requirement each property supports, who owns the value, and how ordering is governed. Listen for rejected invoices, duplicated properties, or inconsistent output blocks.

Test cases:

- `99.20.060.300.200.100` Create an electronic document property type — Create a property type using only captured grid columns.
- `99.20.060.300.200.200` View an electronic document property type — Review a supplied property type without changing it.
- `99.20.060.300.200.300` Reach the delete boundary for an electronic document property type — Invoke the captured Delete action for a supplied property type.

#### Manage electronic document property applicability in Dynamics 365 Finance (99.20.060.300.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Setup > Electronic document property types
- Menu item: &mi=Display:EInvoicePropertyTypeTable
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Open the captured Applicability setup action for an electronic document property type. Ask which document contexts and parties each type supports and who approves the scope. Listen for properties appearing on unrelated documents. The destination controls are not captured.

Test cases:

- `99.20.060.300.300.100` Open property-type applicability — Invoke the captured Applicability action for a supplied property type.

## Configure and manage offline mode for apps (99.20.070.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Commerce; Power Apps
- Functional area: Business process catalog > Administer to operate

### Enable offline mode for model-driven apps in Power Apps (99.20.070.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Manage offline mode for the point of sale in Dynamics 365 Commerce (99.20.070.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > Store management

#### Configure POS offline behavior on the POS functionality profiles page (99.20.070.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > POS profiles > Functionality profiles
- Menu item: RetailFunctionalityProfile
- Functional area: Functional areas > Customer experience > Commerce > Store management
- References: https://learn.microsoft.com/dynamics365/commerce/Notifications-POS; https://learn.microsoft.com/dynamics365/commerce/customer-orders-overview; https://learn.microsoft.com/dynamics365/commerce/extended-logon; https://learn.microsoft.com/dynamics365/commerce/localizations/france/emea-fra-cash-registers; https://learn.microsoft.com/dynamics365/commerce/tasks/configure-functionality-profile-sales-representative

On the POS functionality profiles page, perform the work that backs "Manage offline mode for the point of sale in Dynamics 365 Commerce".

Test cases:

- `99.20.070.200.100.100` Create a POS functionality profiles record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.070.200.100.200` View a POS functionality profiles record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.070.200.100.300` Update a POS functionality profiles record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.070.200.100.400` Delete a POS functionality profiles record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect RetailOfflineTerminalStatusDashBoard configuration (99.20.070.200.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: RetailOfflineTerminalStatusDashBoard
- Functional area: Functional areas > Customer experience > Commerce > Store management

Specified POS register offline state and diagnostics; no synchronization or transition. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `99.20.070.200.110.100` Inspect register offline state for a specified store and register — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Resolve store/register context and TerminalId; do not identify a register by description or timestamp.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations.", "Criteria controls are identified, but filter application semantics are not certified; do not infer Enter/click behavior." ]  Prohibited actions: ["DownloadSessionMenuItemButton"]
- `99.20.070.200.110.110` Inspect offline backlog and database diagnostics — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Resolve store/register context and TerminalId; do not identify a register by description or timestamp.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations.", "Criteria controls are identified, but filter application semantics are not certified; do not infer Enter/click behavior." ]  Prohibited actions: ["DownloadSessionMenuItemButton"]

#### Define and review offline profiles in Dynamics 365 Commerce (99.20.070.200.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > POS profiles > Offline profiles
- Menu item: RetailOfflineProfile
- Functional area: Functional areas > Customer experience > Commerce > Store management

Give an offline profile a clear name and description and review its device-behavior settings. Keep register assignment, synchronization, connectivity tests and store operations separate from profile definition.

Test cases:

- `99.20.070.200.200.100` View an offline profile and device settings — Review a named offline profile and its device-behavior settings before store rollout. Distinguish reconnect timing, retry and upload limits from separate switching and synchronization flags.
- `99.20.070.200.200.200` Create an offline profile header — Create a clearly named offline-profile header with an optional description, then verify that same definition independently. Keep device configuration and register assignment as separate approved work.

## Configure and manage mobile apps and devices (99.20.080.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Finance; Supply Chain Management; Human Resources; Project Operations
- Functional area: Business process catalog > Administer to operate

### Configure and manage the expense mobile app in finance and operations apps (99.20.080.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure and manage the field service mobile app in Dynamics 365 Field Service (99.20.080.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure and manage the time entry mobile app in finance and operations apps (99.20.080.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure and manage time clocks in finance and operations apps (99.20.080.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Human Resources
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create and configure a time-and-attendance approval group in finance and operations apps (99.20.080.400.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Groups > Approval groups
- Menu item: JmgGroupApprove
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured time-and-attendance approval group definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.100.100` View time-and-attendance approval group — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.

#### Inspect JmgGroupSigningTable configuration (99.20.080.400.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: JmgGroupSigningTable
- Functional area: Functional areas > Information technology > Applications > System administration

Time-and-attendance collective registration setup, not an employee absence transaction. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `99.20.080.400.110.100` Inspect collective-registration responsibility, activity and timing — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use retained RecId for the existing registration; activity/date indexes allow duplicates.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["JmgSignIn_Group_Start", "JmgSignIn_Group_Stop", "JmgGroupSigningLine"]

#### Create and configure a time-and-attendance calculation group in finance and operations apps (99.20.080.400.200)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Groups > Calculation groups
- Menu item: JmgGroupCalc
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured time-and-attendance calculation group definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.200.100` View time-and-attendance calculation group — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.
- `99.20.080.400.200.110` Prepare: Scoped definition entry — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-calculation-groups-d6689987c56068v0 version: 2.0-grounded-source description: Use for precisely scoped calculation groups UI definition-source procedures. metadata: kind: deliverable-skill schemaVersion: 2.0-grounded-source microsoftId: d6689987c56068v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Human Resources aliases: - d6689987c56068v0 ---  # Calculation groups  ## Description  Calculation groups organize workers whose Time and Attendance registrations are calculated and corrected together in Dynamics 365 Supply Chain Management. Administrators typically align a group with a team, shift, or work unit and identify the supervisor responsible for validating registrations against work time profiles. During calculation, authorized users can review errors, adjust a worker's profile for the day, handle switch codes, correct absence or production feedback, and add a missing clock-out before the records proceed to approval. The grouping should create clear ownership and a practical daily workload while keeping calculation separate from final approval where required. Test normal shifts and common exceptions across each group. Questions to ask include who resolves registration errors, which corrections require evidence, and when a profile override is acceptable. Listen for indicators such as repeated missing clock-outs, unexplained profile changes, corrections made after approval, workers assigned to the wrong supervisor, or payroll delays caused by unresolved calculation errors.  ## Execution contract  Menu path: `Time and attendance > Setup > Groups > Calculation groups` Menu item: `&mi=Display:JmgGroupCalc`  ## Definition-source boundaries  Use the explicit caller-approved `@company`, operation and complete identity. These UI source procedures do not activate a new transport, change native permission or supply live execution approval. No API Create/Update/Delete route, entity payload or alias is inferred. Preserve false, zero, intentionally empty values and omission distinctly. Request only the basic definition or separately named optional continuation that the caller actually intends; do not silently drop requested fields when their branch lacks support.  Before any existing-record action navigate to and verify the exact parent. Where the actual grid requires row marking, supply marking=Marked; filtering clears marks, so reselect the intended row after a filter. HasLookup=true requires the actual reference lookup and parent application, not raw text or the first result. On JmgPayTable_SysTL and ProjPeriodTable_SysTL, filter Grid/Sel, compare SysGen_Description, mark the intended approved row and use an actual visible confirmation, otherwise the first-column submission or documented originating parent control. Do not invent OK. Closing cancels and does not bind a reference.  A positive New with no rendered row does not establish a writable setter or successful insertion. Null editability/requiredness stays unknown; require an actual writable requested field before assignment, without declaring a universal Create ban. Displayed readonly/link values never become setters through a child or alternate transport. An action's IsEditable=false property is not itself proof of enabled=false: inspect actual current native availability and retain the actual response. Stop a disabled, uncertain or unsupported requested branch before dependent entry/Save; no retry or business fixture.  For a complete separately authorized definition write, use the actual named SystemDefinedSaveButton only when enabled, inspect its real validation result, then SystemDefinedRefreshButton and independently reopen the same complete company/key. Compare every requested value and preserve unrequested before-images; row count, visibility and a displayed current value alone are not persistence proof. Future Save/reopen steps are procedures, not claims of performed business execution or a source prerequisite to capture a fixture.  No registration calculation/approval, payroll transfer/export, worker assignment, rate-change job or compensation processing follows from definition maintenance. Keep approved setup ownership and canonical L5-L7 as a separate review dependency; a consumer, shared lookup or similarly named domain is not primary ownership.  ## Explicit inputs  | Input | Type/scope | Binding | | --- | --- | --- | | `@company` | string | Explicit target company. | | `@calculationGroup` | string | Exact JmgGroupCalc_Group, not BOMCalcGroup or a calculation run. | | `@description` | string / optional | Requested JmgGroupCalc_Description; writable entry must be grounded. |  Read and maintain only nonsecret group-definition identity/description. Current exact New state has no rendered row and the required group key has null editability. The bounded Password search was plain no-match, not proof that all password policy is absent or that a password is mandatory. Do not invent General_Password or read/echo/log secrets. If a separate later proven operation needs a secret, use an approved protected runtime channel only; it is not an input/default for this definition source. BOMCalcGroup and its cost-calculation L5 are a different surface, not this group's primary owner.  ### Exact definition Read  Operation key: `source:d6689987c56068v0:read`  Expected result: The exact requested company/definition and supported requested nonsecret values are compared without mutation; differences, missing targets and uncertain parent scoping are explicit.  - 1. Use only the explicit inputs mapped above for this requested scope and the exact accepted menu. Respect existing runtime/native authority and the definition boundaries; observed CCUS and buffer values are not defaults. - 2. Open accepted JmgGroupCalc, filter/select JmgGroupCalc_Group with required explicit marking and verify JmgGroupCalc_Description. - 3. Read only requested nonsecret group-definition values. Do not calculate payroll or registrations. - 4. Compare the exact requested identity and nonsecret values; report missing, ambiguous or different values. No New, Save, lifecycle or calculation action is required for Read.  ### Scoped definition entry  Operation key: `source:d6689987c56068v0:createcandidate`  Expected result: A Time and Attendance calculation-group definition, not a BOM calculation group, calculation run or payroll result.  - 1. Use only the explicit inputs mapped above for this requested scope and the exact accepted menu. Respect existing runtime/native authority and the definition boundaries; observed CCUS and buffer values are not defaults. - 2. Keep positive New and caller-approved group/description. Exact group control is required=true, editability/lookup null; resolve actual writable entry before executable setters. - 3. Current source has no General tab/password control and bounded Password search returned plain no-match text. Do not invent a secret setter or infer universal absence. - 4. Any later proven password input is runtime-secret only and must not enter source, defaults, provenance or ordinary output. - 5. For a future supported group write, Save/Refresh/reopen verifies nonsecret definition identity/description only.  ## Scoped canonical source binding  Existing approved same-process Setup `99.20.080.400` / `d6689987c10857v0` supplies only the named definition/inspection contracts below. This binding takes precedence over earlier generic owner uncertainty ONLY for these exact selectors. Prior source holds remain historical evidence and stay current for wider unsupported entry/reference/child/domain/lifecycle/commit scope. Existing metadata/readiness and all prior source selectors remain unchanged; no business or runtime certification follows.  Inputs: `@expectedValues` contains only explicitly requested native-field comparisons. Preserve omission/blank/false/zero and actual raw/formatted values. No source entry is execution approval. `@identity` is exactly the retained `@calculationGroup` when this selector uses a root identity; if both are supplied they must agree, never default or overwrite. For child contexts `@parentIdentity`/`@childIdentity` identify the complete verified parent and child, not an unkeyed launch. Existing category/activity, profile-group/relation applicability and calendar relation/date/reference scopes remain controlling; a single key never replaces those composite contexts.  ### View time-and-attendance calculation group  Operation key: `99.20.080.400.200.100`  Expected result: Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction. This is an authored source contract, not evidence that the operation was run.  - 1. From the Dynamics 365 home page (Default dashboard), click Modules in authorized @company. - 2. Expand Time and attendance. - 3. Expand Setup. - 4. Expand Groups. - 5. Click Calculation groups using exact accepted Display:JmgGroupCalc; verify the actual captured form without an alias. - 6. Filter actual Grid on JmgGroupCalc_Group for full exact @identity in authorized @company. Follow fresh pagination and report missing/ambiguous identity without first-row substitution or creating a fixture. - 7. Select and mark only the freshly resolved unique Grid row for @identity, explicitly using marking=Marked with native selection. Do not reuse a captured index; filtering clears marks. - 8. Read actual JmgGroupCalc_Group on the same selected definition in @company. Compare only the explicitly requested expected Calculation group; omission, blank, false and0 are distinct. Do not assign the value. - 9. Read actual JmgGroupCalc_Description on the same selected definition in @company. Compare only the explicitly requested expected Description; omission, blank, false and0 are distinct. Do not assign the value. - 10. Confirm this Read made no definition/reference/worker/payroll/registration/device changes. Do not use a job or generated calendar to validate a definition.

#### Create and configure a flex group in finance and operations apps (99.20.080.400.300)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Groups > Flex groups
- Menu item: JmgFlexGroup
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured flex group definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.300.100` View flex group — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.
- `99.20.080.400.300.200` Create basic flex-group header without adjustment or pay-type policies — Create an explicitly approved flex-group identity and required Description with all three adjustment/pay-type policies explicitly approved as false. This is a narrow no-policy header case, not a universal rule for creating a flex group. Requests enabling policies, balances, factors or pay references use their separately qualified source scope.

#### Create and configure a indirect-activity category in finance and operations apps (99.20.080.400.400)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Indirect activity categories
- Menu item: JmgIpcCategory
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured indirect-activity category definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.400.100` View indirect-activity category — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.
- `99.20.080.400.400.200` Create basic indirect-activity category header — Create only the explicitly approved basic definition header; broader balance formats, factors, pay policies, references, dated calendar use and optional child processing have their own source/disposition. No captured default is adopted as caller policy.

#### Manage indirect-activity definitions in finance and operations apps (99.20.080.400.450)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Indirect activity categories
- Menu item: JmgIpcCategory
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the distinct captured child definition surface launched from its explicitly identified parent. This Read adds no child, reference, rate or operational record.

Test cases:

- `99.20.080.400.450.100` View indirect-activity definitions — Read the exact selected parent/child definitions, preserving composite identity and applicability. No child New, reference application, Save or execution.

#### Create and configure a profile-calendar override in finance and operations apps (99.20.080.400.500)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Time profiles > Profile calendar
- Menu item: JmgProfileCalendar
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured profile-calendar override definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.500.100` View profile-calendar override — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.

#### Create and configure a profile group in finance and operations apps (99.20.080.400.600)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Time profiles > Profile groups
- Menu item: JmgProfileGroup
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured profile group definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.600.100` View profile group — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.

#### Manage profile-group relations in finance and operations apps (99.20.080.400.650)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Time profiles > Profile groups
- Menu item: JmgProfileGroup
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the distinct captured child definition surface launched from its explicitly identified parent. This Read adds no child, reference, rate or operational record.

Test cases:

- `99.20.080.400.650.100` View profile-group relations — Read the exact selected parent/child definitions, preserving composite identity and applicability. No child New, reference application, Save or execution.

#### Create and configure a profile type in finance and operations apps (99.20.080.400.700)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Time profiles > Profile types
- Menu item: JmgProfileTypeTable
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured profile type definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.700.100` View profile type — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.

#### Create and configure a special-day definition in finance and operations apps (99.20.080.400.800)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Time profiles > Special days
- Menu item: JmgSpecialDayTable
- Functional area: Functional areas > Information technology > Applications > System administration

Maintain the captured special-day definition definition in the approved time-clock setup context. Operational registrations, payroll/balance calculation and device transactions remain separate.

Test cases:

- `99.20.080.400.800.100` View special-day definition — Read only the caller's exact approved definition and requested native fields; no New, reference application, Save, calculation or transaction.

#### Configure time-and-attendance job-number setup in finance and operations apps (99.20.080.400.900)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Human resources
- Products: Human Resources
- Menu path: Time and attendance > Setup > Wizards > TIme and attendance configuration wizard
- Menu item: JmgAssignJobsWizard
- Functional area: Functional areas > Information technology > Applications > System administration

Inspect the captured setup proposal and prerequisites before its apply boundary. Generating job/system activity identities remains separate and unpromoted.

Test cases:

- `99.20.080.400.900.100` View proposed time-and-attendance job setup — Inspect only the actual pre-application wizard pages and cancel at System. Do not loop Next to Finish or treat all writes as deferred until Finish.

### Configure and manage the manufacturing execution device in finance and operations apps (99.20.080.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Information technology > Applications > System administration

#### Mixed reality > Common > Dynamics 365 Guides > All Guides (99.20.080.500.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Functional area: Functional areas > Information technology > Applications > System administration

Exact source-grounded definition owner; child cases distinguish typed Read from input preparation and do not infer a UI route.

Test cases:

- `99.20.080.500.100.100` Typed Read: Review one exact typed definition — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. Use the exact identity, fields and negative boundaries below; a source capture is not a certification of a future runtime result.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-all-guides version: 2.0-typed-source description: Use for exact Guides definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c58818v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c58818v0 ---  # Mixed reality > Common > Dynamics 365 Guides > All Guides  ## Description  Review the exact Guides definition identity and its explicitly requested typed inputs in the accepted Mixed reality > Common > Dynamics 365 Guides > All Guides context. This is a source-review alternative; the accepted catalog Description remains blank in the retained row binding.  ## Execution contract  Menu path: `Mixed reality > Common > Dynamics 365 Guides > All Guides` Menu item: `&mi=Display:AllGuides`  ## Typed entity source alternative  Exact discovered entity set `Guides` / AOT `MRGuideEntity`. Accepted catalog menu `&mi=Display:AllGuides` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management` - Configuration keys MS BPC: `MixedRealityGuide`  This root is global. Its complete key is `IntegrationKey`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `IntegrationKey` / `@IntegrationKey` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=100 | complete primary key | | `GuideID` / `@GuideID` | Type="Guid"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true | explicit requested assignment/comparison | | `Name` / `@Name` | Type="String"; IsRequired=true; MaxLength=100 | explicit requested assignment/comparison | | `SchemaVersion` / `@SchemaVersion` | Type="Int"; IsRequired=true | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c58818v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `IntegrationKey`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `Guides` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `IntegrationKey`, `GuideID`, `Name`, `SchemaVersion`, `LastModifiedOn`, `CreatedOn` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read exact global IntegrationKey required String<=100/read-only-update/editable-create from Guides/MRGuideEntity. - 2. GuideID is a separately required Guid/read-only-update/editable-create; Name required String<=100; SchemaVersion required Int with no returned supported-version/range contract. Do not generate a random GUID, infer version0 or treat GuideID as the primary key. - 3. A future header/reference candidate carries only the explicit approved IntegrationKey, real GuideID, Name and supported SchemaVersion after the external identity/version contract is resolved. It does NOT author mixed-reality guide content or provision a Dataverse environment. - 4. CreatedOn is readonly-update/editable-create and LastModifiedOn DateTime has no returned write flag; do not synthesize provenance timestamps. Relationships is empty, not proof of a formal external-reference lookup.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c58818v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `IntegrationKey`, `GuideID`, `Name`, `SchemaVersion`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  External GuideID provenance, supported schema version, synchronization/ownership and public create/update route remain unverified; separate GuideParameters integration subject stays unmatched.  Use the fresh exact identity/key/company/projection contract and field validation in case 99.20.080.500.100.110 before constructing a typed Read. The pinned futureQueryShape is illustrative, not runnable parameter syntax; do not execute it unchanged or infer absent metadata flags.
- `99.20.080.500.100.110` Prepare: Prepare explicit typed inputs without dispatch — Repository authoring only; no business operation was executed. Historical dispatch-disabled state is provenance, not an authoring approval gate. This case produces the specifically evidenced input/entry contract, not a successful persisted Create/Update. Concrete unresolved reference, public-write or commit semantics remain explicit below.  Complete immutable source contract (LF cell line endings; exact raw bytes and hash remain in ops.json):  --- name: mia-dlv-all-guides version: 2.0-typed-source description: Use for exact Guides definition-source review and explicitly supplied typed input preparation, retaining separate UI and runtime authority. metadata: kind: deliverable-skill schemaVersion: 2.0-typed-source microsoftId: d6689987c58818v0 deliverableType: Configuration executionStatus: blocked-evidence publicationReadiness: draft statusReasonCodes: [] products: - Supply Chain Management aliases: - d6689987c58818v0 ---  # Mixed reality > Common > Dynamics 365 Guides > All Guides  ## Description  Review the exact Guides definition identity and its explicitly requested typed inputs in the accepted Mixed reality > Common > Dynamics 365 Guides > All Guides context. This is a source-review alternative; the accepted catalog Description remains blank in the retained row binding.  ## Execution contract  Menu path: `Mixed reality > Common > Dynamics 365 Guides > All Guides` Menu item: `&mi=Display:AllGuides`  ## Typed entity source alternative  Exact discovered entity set `Guides` / AOT `MRGuideEntity`. Accepted catalog menu `&mi=Display:AllGuides` is preserved as context, not a proved entity-to-UI alias or verified accessible route. Existing supported Create/Update/Delete, manuals, selectors, variables and readiness gates are not replaced. This source alternative does not enable an API route or substitute it for existing UI transport. Separate authority/transport review precedes any record access; public write contracts and native permissions are independent of metadata flags. No new BPC owner, process rows or graph edge is assigned.  Preserve requested product, configuration, localization and feature gates:  - Products MS BPC: `Supply Chain Management` - Configuration keys MS BPC: `MixedRealityGuide`  This root is global. Its complete key is `IntegrationKey`; do not invent `dataAreaId`, use captured currentCompany as an identity segment or assume a company-scoped row. A tool connection/company context is not a new global record key. A similarly named Company field remains a field, not legal-entity key scope.  ### Typed key and requested-field contract  Input names below are SOURCE bindings, not discovered UI control IDs. Preserve omission versus intentionally blank/null/false/zero. Missing required/editable flags remain unknown, not false; IsReadOnly=true with IsEditableOnCreate=true preserves a create-only identity, not an update setter or a public-write grant. MaxLength0 is not a known business limit. A missing enum map is an unresolved domain, not NoYes.  | Exact field/input | Returned type and constraints | Identity | |---|---|---| | `IntegrationKey` / `@IntegrationKey` | Type="String"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true; MaxLength=100 | complete primary key | | `GuideID` / `@GuideID` | Type="Guid"; IsRequired=true; IsReadOnly=true; IsEditableOnCreate=true | explicit requested assignment/comparison | | `Name` / `@Name` | Type="String"; IsRequired=true; MaxLength=100 | explicit requested assignment/comparison | | `SchemaVersion` / `@SchemaVersion` | Type="Int"; IsRequired=true | explicit requested assignment/comparison |  ### Review one exact typed definition  Operation key: `source:d6689987c58818v0:typed-read`  Expected result: A separately authorized source-review plan resolves the full typed identity and compares only the caller-requested configuration projection, reporting missing/ambiguous/inaccessible outcomes without broadening. This operation is not an enabled API dispatcher or proof of values/persistence.  - 1. Obtain explicit approved definition intent, scope and every complete primary-key input: `IntegrationKey`. Check the exact input types, lengths and returned enum domains; do not synthesize missing keys or choose first enum values. - 2. Reconcile the separately reviewed query transport with exact discovered entity set `Guides` and its current field contract. Retain the accepted menu independently; do not invent UI control IDs or use this as a route around a restricted form. - 3. Prepare a bounded equality predicate over ALL key inputs and project ONLY `IntegrationKey`, `GuideID`, `Name`, `SchemaVersion`, `LastModifiedOn`, `CreatedOn` with explicit table/column aliases. For an authorized future data_find_entities_sql call, encode caller literals with the actual tool contract rather than unescaped concatenation. No SELECT *, broadening after a miss, secret/opaque-content projection or implicit cross-company access. - 4. Respect global versus company-specific identity above. Only after separate record-read authority, resolve the exact full identity and allowed requested fields; report zero, multiple, inaccessible or mismatching results explicitly, never select the first row or create a missing parameter singleton. - 5. Compare each explicitly requested value without coercing types, substituting names for internal references, assuming omitted flags, or treating labels as keys. Keep source field limits separate from valid business reference/domain rules. - 6. Return the exact identity, bounded requested comparisons and unresolved reference/domain/transport constraints. A definition comparison does not imply activation, synchronization, account provisioning, policy application, operational validity or write permission.  ### Subject-specific source procedure  - 1. Read exact global IntegrationKey required String<=100/read-only-update/editable-create from Guides/MRGuideEntity. - 2. GuideID is a separately required Guid/read-only-update/editable-create; Name required String<=100; SchemaVersion required Int with no returned supported-version/range contract. Do not generate a random GUID, infer version0 or treat GuideID as the primary key. - 3. A future header/reference candidate carries only the explicit approved IntegrationKey, real GuideID, Name and supported SchemaVersion after the external identity/version contract is resolved. It does NOT author mixed-reality guide content or provision a Dataverse environment. - 4. CreatedOn is readonly-update/editable-create and LastModifiedOn DateTime has no returned write flag; do not synthesize provenance timestamps. Relationships is empty, not proof of a formal external-reference lookup.  ### Prepare explicit typed inputs without dispatch  Operation key: `source:d6689987c58818v0:prepare-typed-inputs`  Expected result: An omission-aware typed key/input worksheet ready for separate route/reference/owner review, with existing supported Create retained and no callable CUD shell, transport activation or record mutation.  - 1. Preserve every complete key and explicit caller assignment. The bounded basic-header field map is `IntegrationKey`, `GuideID`, `Name`, `SchemaVersion`; each maps only to the same exact entity field, not a guessed UI control. Include a field only when explicitly supplied or independently proved required; never fill a reference/domain gap with blank/null/zero. - 2. Resolve the subject-specific references, requiredness, allocation and policy constraints below before treating a worksheet as a permitted payload. Keep create-only identity flags intact and do not rekey an existing record. An empty Relationships map does not prove a resolver or absence of dependencies. - 3. Retain only the requested supported enum values and exact typed strings/numbers; do not include activation, secret/opaque content, membership, initialization or business-action fields to make the header appear complete. - 4. A future separately reviewed and authorized write route requires current public field membership/permissions, exact-key collision and before-image checks, no overwrite or blind uncertain retry, then independent full requested-field comparison on the same identity. These are prospective safeguards, not historical persistence evidence or permission granted by this source.  These are concrete payload field/input mappings for a future separately authorized and reviewed basic-header route, not a claim that every business-required field, reference, write permission or persistence contract is complete. Preserve existing supported Create; omit unrequested fields rather than send defaults/nulls. Read-before-write the exact key, do not overwrite collisions or blindly retry uncertain mutations; independently re-read that identity and compare every requested assignment after a future permitted write. This packet did not execute those steps.  ## Typed source continuation constraints  External GuideID provenance, supported schema version, synchronization/ownership and public create/update route remain unverified; separate GuideParameters integration subject stays unmatched.  Fresh exact metadata and typed Read shape (supersedes only older field observations, never grants execution authority): { "scope": { "entitySetName": "Guides", "entityName": "Guide", "aotName": "MRGuideEntity", "rootTableIsGlobal": true, "rootTableIdIsNotBusinessIdentity": 12688, "observedCompany": "CCUS", "requiredFields": [ "IntegrationKey", "GuideID", "Name", "SchemaVersion" ], "missingEnumDomains": [], "interpretation": "Absent flags are unknown, not false. MaxLength 0/2147483647 are literal observed metadata, not approved payload sizes. No returned domain is invented. RootTableId is never a reference resolver. Public inherited write acceptance was not fetched." }, "readCandidate": { "kind": "read-candidate", "enabled": false, "executed": false, "actualExplicitKeyFields": [ "IntegrationKey" ], "keyTypes": { "IntegrationKey": { "Type": "String", "Label": "Integration Key", "IsRequired": true, "IsReadOnly": true, "IsEditableOnCreate": true, "MaxLength": 100 } }, "exactIdentityBindings": { "companyIdParameterFromInput": null, "nonCompanyPredicates": [ { "field": "IntegrationKey", "input": "@IntegrationKey", "constraintSource": "fieldContract.fields.IntegrationKey.observed" } ], "everyKeyComponentRequiredForIdentity": true }, "projection": [ "IntegrationKey", "GuideID", "Name", "SchemaVersion" ], "excludedSecretFields": [], "futureQueryTool": "CXGFOMCP-data_find_entities_sql", "queryInvoked": false, "futureQueryShape": "SELECT TOP 2 e.IntegrationKey AS [IntegrationKey], e.GuideID AS [GuideID], e.Name AS [Name], e.SchemaVersion AS [SchemaVersion] FROM Guides e WHERE e.IntegrationKey = @IntegrationKey", "futureQueryShapeIsExecutable": false, "placeholderPolicy": "Illustrative typed input markers only, not a parameter API or runnable SQL. Construct literal syntax only after separate authorization and current contract validation. Company-specific dataAreaId is bound through companyId; do not silently omit other keys. For Cross-company only, SELECT dataAreaId and filter its exact value. String/date/guid/enum literals require transport-specific validation.", "companyContext": "Global identity: no synthetic dataAreaId key; captured CCUS is metadata-session context only.", "resultHandling": "No match, denied access, multiple matches or incomplete identity remain explicit; never pick a first row or broaden the scope.", "gates": "Separate read authority, native access and verified source binding required. No business records were read for this research." }, "mutationResearch": { "candidateOnly": true, "enabled": false, "essentialMissingInputs": [ "Explicit IntegrationKey and required GuideID Guid, Name and SchemaVersion Int.", "Authoritative mixed-reality integration identifiers/version source and approved timestamps if requested.", "Reviewed integration-owner authority/write contract; no guide launch, sync, import or content modification inferred." ], "independentlyVerifiedPublicWriteContract": false, "mandatoryFieldsFromFreshMetadata": [ "IntegrationKey", "GuideID", "Name", "SchemaVersion" ], "fullKeyFieldsRequiredEvenWithoutIsRequiredFlag": [ "IntegrationKey" ], "note": "Metadata-backed source/input drafting is not approval, dispatch, persistence evidence, readiness, native authority or a supported CRUD implementation." } }

### Configure and manage warehouse mobile device in Dynamics 365 Supply Chain Management (99.20.080.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Warehouse management
- Products: Supply Chain Management
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure and manage the asset management mobile app in finance and operations apps (99.20.080.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Information technology > Applications > System administration

## Configure and manage store devices (99.20.085.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Commerce
- Functional area: Business process catalog > Administer to operate

### Create and maintain point of sale devices in Dynamics 365 Commerce (99.20.085.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > Store management

#### Create and maintain point of sale devices on the POS registers page (99.20.085.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > POS setup > Registers
- Menu item: RetailTerminalTable
- Functional area: Functional areas > Customer experience > Commerce > Store management
- References: https://learn.microsoft.com/dynamics365/commerce/define-maintain-channel-clients-registers-hw-stations; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/CDX-Best-Practices; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/CDX-Troubleshooting; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/implementation-considerations-cdx; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/implementation-considerations-devices; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/pos-offline-functionality; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-peripheral-simulator; https://learn.microsoft.com/dynamics365/commerce/shift-drawer-management

On the POS registers page, perform the work that backs "Create and maintain point of sale devices in Dynamics 365 Commerce".

Test cases:

- `99.20.085.100.100.100` Create a POS registers record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.085.100.100.200` View a POS registers record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.085.100.100.300` Update a POS registers record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.085.100.100.400` Delete a POS registers record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Create and maintain fiscal integrations in Dynamics 365 Commerce (99.20.085.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Information technology > Applications > System administration

#### Set up fiscal integration registration on the Fiscal registration process page (99.20.085.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Channel setup > Fiscal integration > Fiscal registration process
- Menu item: RetailFiscalIntegrationRegistrationProcess
- Functional area: Functional areas > Information technology > Applications > System administration

On the Fiscal registration process page, perform the work that backs "Create and maintain fiscal integrations in Dynamics 365 Commerce".

Test cases:

- `99.20.085.200.100.100` Create a Fiscal registration process record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.085.200.100.200` View a Fiscal registration process record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.085.200.100.300` Update a Fiscal registration process record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.085.200.100.400` Delete a Fiscal registration process record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

## Configure and management office apps and add-ins (99.20.090.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Field Service; Finance; Customer Service; Microsoft 365; Sales; Teams; Microsoft 365 Copilot
- Functional area: Business process catalog > Administer to operate

### Configure the Dynamics 365 Add-in for Outlook in Microsoft 365 (99.20.090.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Microsoft 365
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure the Office Add-In for Customer Engagement apps and Dataverse (99.20.090.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create and configure document template in Dynamics 365 Finance (99.20.090.200.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Office integration > Document templates
- Menu item: DocuTemplate
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured Document templates setup surface to configure setup data for Configure the Office Add-In for Customer Engagement apps and Dataverse.

Test cases:

- `99.20.090.200.310.100` Create document template — Validate create document template using the profiled setup surface.
- `99.20.090.200.310.200` Record info — Validate record info using the profiled setup surface.
- `99.20.090.200.310.300` Read mode — Validate read mode using the profiled setup surface.
- `99.20.090.200.310.400` Revert — Validate revert using the profiled setup surface.
- `99.20.090.200.310.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure excel workbook designer in Dynamics 365 Finance (99.20.090.200.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Office integration > Excel workbook designer
- Menu item: ExportToExcelWorkbookDesigner
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured Excel workbook designer setup surface to configure setup data for Configure the Office Add-In for Customer Engagement apps and Dataverse.

Test cases:

- `99.20.090.200.320.100` View excel workbook designer — Validate view excel workbook designer using the profiled setup surface.
- `99.20.090.200.320.200` Record info — Validate record info using the profiled setup surface.
- `99.20.090.200.320.300` Revert — Validate revert using the profiled setup surface.
- `99.20.090.200.320.400` Create workbook — Validate create workbook using the profiled setup surface.
- `99.20.090.200.320.500` Create blank workbook — Validate create blank workbook using the profiled setup surface.

### Configure the Office Add-In for Finance and Operations apps (99.20.090.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Review Office app parameters in Dynamics 365 Finance (99.20.090.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Office app parameters
- Menu item: &mi=Display:OfficeAppParametersPage
- Functional area: Functional areas > Information technology > Applications > System administration

Review the exact captured App parameters grid and registered-applet/resource sections. During discovery, ask which captured app record and column values are expected; do not initialize or save because the resulting configuration state is not captured. During discovery, ask how App ID, Publish batch limit, and Name should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of App ID, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.20.090.300.100.100` View Office app parameter details — Test type: Read. Review only the exact captured Office app parameter columns and tabs.

### Configure and manage the Teams app for leave and absence in Microsoft Teams (99.20.090.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Information technology > Applications > System administration

### Install the Dynamics 365 app in Teams in Microsoft Teams (99.20.090.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Teams
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure the Microsoft 365 Apps update channel for Microsoft 365 Copilot in the Microsoft 365 Apps admin center (99.20.090.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365-apps/updates/change-update-channels
https://learn.microsoft.com/microsoft-365/copilot/copilot-setup-assign-licenses

Administrators move devices to an update channel that supports Microsoft 365 Copilot, such as Current Channel or Monthly Enterprise Channel, by using Cloud Update profiles in the Microsoft 365 Apps admin center, Microsoft Intune, or Group Policy. Devices then receive the Microsoft 365 Apps builds that include Copilot features.

### Pin Copilot Chat and the Copilot app for Copilot Chat in the Microsoft 365 admin center (99.20.090.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-admin-center
https://learn.microsoft.com/copilot/manage

Administrators use the Pin Copilot Chat setting in the Microsoft 365 admin center to control whether Copilot Chat is pinned in supported Microsoft 365 apps such as Teams and Outlook, and can pin the Microsoft Copilot app to the Windows taskbar. Pinning gives users quick, consistent access to Copilot Chat.

### Configure Copilot entry points in Microsoft Edge and Windows for Copilot Chat (99.20.090.800)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/copilot/manage-copilot-chat

Administrators use Microsoft Edge policies to control Copilot Chat in the Edge sidebar, including whether it can use page content, and use Windows policy or Microsoft Intune to remap the Copilot key to open the Microsoft Copilot app. Users then reach Copilot Chat with enterprise data protection from the browser and the keyboard.

### Configure Copilot Pages and Notebooks policies for Microsoft 365 Copilot in the Microsoft 365 Apps admin center (99.20.090.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/loop/cpcn-admin-configuration
https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-admin-center

Administrators use the Create and view Copilot Pages and Copilot Notebooks setting in Cloud Policy, in the Microsoft 365 Apps admin center, to allow or block these experiences for all users or for specific groups. Turning off creation doesn't delete existing pages and notebooks.

### Deploy Microsoft 365 Apps desktop clients to devices (99.20.090.910)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365-apps/deploy/plan-microsoft-365-apps

IT administrators install Word, Excel, PowerPoint, Outlook, and the other Microsoft 365 Apps on Windows devices from the cloud with Microsoft Intune, the Office Deployment Tool, or Configuration Manager, or let users install them. A planned deployment sets the installation method, update channel, and packages so devices receive consistent, current apps.

### Manage Office policies with Cloud Policy service in the Microsoft 365 Apps admin center (99.20.090.920)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365-apps/admin-center/overview-cloud-policy

Administrators use the Cloud Policy service in the Microsoft 365 Apps admin center to apply user-based policy settings to Microsoft 365 Apps on Windows, macOS, iOS, and Android, and to Office for the web. Settings follow users when they sign in, even on devices that aren't domain joined or otherwise managed.

### Deploy Office add-ins with Integrated apps in the Microsoft 365 admin center (99.20.090.930)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/admin/manage/manage-deployment-of-add-ins

Administrators use Integrated apps in the Microsoft 365 admin center to deploy Office Add-ins from Microsoft Marketplace or from a custom manifest to everyone, to specific users or groups, or only to themselves. Deployed add-ins appear in apps such as Word, Excel, PowerPoint, and Outlook without users installing them.

## Administer reporting and analytics (99.20.100.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Field Service; Finance; Supply Chain Management; Commerce; Customer Service; Human Resources; Power Apps; Project Operations; Sales
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/use/copilot-analytics-report

Reporting administrators maintain the shared reporting and analytics capabilities used by the business. They consider data relationships, operational ownership and the consistency of information presented across systems. Technical administration is distinguished from choosing business performance targets or interpreting a particular result. The outcome supports dependable reporting services and clear responsibility for discrepancies.

### Configure Power BI for finance and operations apps (99.20.100.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create and configure deploy Power BI report file in Dynamics 365 Finance (99.20.100.100.710)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Deploy Power BI files
- Menu item: PowerBIPbixDeploy
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured Deploy Power BI report files surface to create and configure deploy Power BI report file in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `99.20.100.100.710.100` View deploy Power BI report file — Prerequisite: open the cached Deploy Power BI report files page and perform one profile-supported objective: View deploy Power BI report file. Do not infer continuation beyond captured controls.

#### Create and configure powerBI.com configuration in Dynamics 365 Finance (99.20.100.100.720)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > PowerBI.com configuration
- Menu item: PowerBIConfiguration
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured PowerBI.com configuration surface to create and configure powerBI.com configuration in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `99.20.100.100.720.100` View powerBI.com configuration — Prerequisite: open the cached PowerBI.com configuration page and perform one profile-supported objective: View powerBI.com configuration. Do not infer continuation beyond captured controls.
- `99.20.100.100.720.200` Configure the environment PowerBI.com connection — ### Configure the environment PowerBI.com connection  Required inputs: - `@applicationId`: nonempty string supplied by the application's Entra owner. - `@applicationKey`: secret supplied through approved secret input; never log. - `@enabled`: explicit boolean. - `@companyFilter`: optional explicit boolean; only with Company.ID content convention.  Expected result: The nonsecret saved connection settings match the explicit request. Authentication/rendering and the secret's validity remain unverified until separately tested.  - 1. Use the existing System administration > Setup > PowerBI.com configuration page. Confirm the intended environment and existing tenant/application context before editing; capture only nonsecret before-values. - 2. Select Edit. Set Enabled to the explicitly requested value. For the documented enable operation the requested value must be Yes; do not enable as a side effect of a read. - 3. In Application ID enter @applicationId. The public article uses Application ID while the cached list calls its identifier Client ID; resolve that semantic field uniquely at execution and never mint a control ID or set both unrelated fields. - 4. Enter @applicationKey in Application key through the secret-safe channel. Do not copy the key into evidence, catalog text, logs, or read-back output. - 5. Only if @companyFilter was explicitly requested, set the company-filter setting accordingly. Enabling requires content with a table Company and column ID; do not invent arbitrary table/column defaults or alter tenant endpoints. - 6. Select Save once. A validation error or indeterminate response is not a successful commit and must not trigger blind replay. - 7. Independently reopen the same environment's configuration and compare the nonsecret application identifier, Enabled and any requested filter setting. Preserve unchanged tenant and endpoint values. Report secret replacement only to the extent the UI supports masked-state verification; never disclose or claim read-back of a secret. - 8. Get started, user consent, pinning and rendering are separate user-authorized integration validation. Do not register an Entra application, change tenant consent policy, accept consent, or pin content as an implicit configuration step.

### Configure Power BI for customer engagement apps (99.20.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure the bring your own database (BYOD) in finance and operations apps (99.20.100.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Refresh the entity store in Dynamics 365 Finance (99.20.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Refresh the entity store on the AssetTransactionMeasure page (99.20.100.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: System administration > Setup > Entity store
- Menu item: BIMeasurementDeployManagementEntityStoreMenuItem
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/author-distribute-power-bi-reports; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/power-bi-integration-entity-store

On the AssetTransactionMeasure page, perform the work that backs "Refresh the entity store in Dynamics 365 Finance".

Test cases:

- `99.20.100.400.100.200` View a AssetTransactionMeasure record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.100.400.100.300` Update a AssetTransactionMeasure record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain assetTransactionMeasure in Dynamics 365 Finance (99.20.100.400.210)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: System administration > Setup > Entity store
- Menu item: EntityStore
- Functional area: Functional areas > Information technology > Applications > System administration

Use the cached AssetTransactionMeasure page to create, review, and maintain assetTransactionMeasure setup for Finance. Ask which business policy owns this setup, which values users must standardize, who can approve changes, and how downstream channels or transactions consume the configured value. Listen for duplicate manual lists, unclear ownership, inconsistent descriptions, missing tax or posting context, or values that are changed directly in production without review.

Test cases:

- `99.20.100.400.210.100` View assetTransactionMeasure — Prerequisite: open AssetTransactionMeasure from the captured menu path and use one concrete objective: View assetTransactionMeasure. Stay within cached profile controls and stop at any uninspected dialog boundary.
- `99.20.100.400.210.200` Update assetTransactionMeasure — Prerequisite: open AssetTransactionMeasure from the captured menu path and use one concrete objective: Update assetTransactionMeasure. Stay within cached profile controls and stop at any uninspected dialog boundary.

### Configure Azure Synapse Link for the Dataverse in Microsoft Dataverse (99.20.100.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure financial reporter in Dynamics 365 Finance (99.20.100.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Configure the financial reporter on the Financial reporting setup page (99.20.100.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Financial reporting > Financial reporting setup
- Menu item: FinancialReportingSetup
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/design-financial-reports; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/financial-reporting-user-identity-requirements

On the Financial reporting setup page, perform the work that backs "Configure financial reporter in Dynamics 365 Finance".

Test cases:

- `99.20.100.600.100.200` View a Financial reporting setup record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.100.600.100.300` Update a Financial reporting setup record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Manage SSRS reports and services references in Dynamics 365 Finance (99.20.100.650)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu item: $mi=LTMReport
- Functional area: Functional areas > Information technology > Applications > System administration

When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.

#### Manage SSRS report and service references on the 12 Month Rolling Single Column Income Statement - Default page (99.20.100.650.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: FinancialReports
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-ssrsreport-services; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/reset-financial-reporting-datamart-after-restore; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/advanced-formatting-options-financial-reporting; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/column-definitions-financial-reports; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/design-financial-report-definitions; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/financial-report-components; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/financial-reporting-tree-definitions; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/generate-financial-report; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/modify-row-definition-cells-financial-reporting; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/organize-components-report-designer; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/report-designer-interface; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/row-definitions-financial-reporting; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/user-preferences-financial-report-designer; https://learn.microsoft.com/dynamics365/finance/dev-itpro/financial-reporting-currency-capability; https://learn.microsoft.com/dynamics365/finance/general-ledger/Retained-earnings-enhancements; https://learn.microsoft.com/dynamics365/finance/general-ledger/configure-power; https://learn.microsoft.com/dynamics365/finance/general-ledger/fin-reports-best; https://learn.microsoft.com/dynamics365/finance/general-ledger/financial-reporting-getting-started; https://learn.microsoft.com/dynamics365/finance/general-ledger/income-statement-financial-report; https://learn.microsoft.com/dynamics365/finance/general-ledger/postings-audit-report; https://learn.microsoft.com/dynamics365/finance/general-ledger/view-financial-reports

On the 12 Month Rolling Single Column Income Statement - Default page, perform the work that backs "Manage SSRS reports and services references in Dynamics 365 Finance".

Test cases:

- `99.20.100.650.010.100` Create a 12 Month Rolling Single Column Income Statement - Default record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.100.650.010.200` View a 12 Month Rolling Single Column Income Statement - Default record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.100.650.010.300` Update a 12 Month Rolling Single Column Income Statement - Default record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Configure SSRS Reports / Services references for LATAM (99.20.100.650.100)

- Work item type: System process
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > SSRS Reports / Services references
- Menu item: $mi=LTMReport
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-ssrsreport-services">https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-ssrsreport-services</a> </div>

Test cases:

- `99.20.100.650.100.100` Manage a SSRS report / service reference as an ER Configuration — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.
- `99.20.100.650.100.200` Manage a SSRS report / service reference as a Service — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.
- `99.20.100.650.100.300` Manage an SSRS report / service reference as a Dynamic Ax Report — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.

#### Configure specific parameters for SSRS Reports / Services references records (99.20.100.650.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > SSRS Reports / Services references
- Menu item: $mi=LTMReport
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-ssrsreport-services

Test cases:

- `99.20.100.650.200.100` Create a parameter for an SSRS report / service reference — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.
- `99.20.100.650.200.200` Edit a parameter for an SSRS report / service reference — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.
- `99.20.100.650.200.300` Delete a parameter for an SSRS report / service reference — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.

#### Configure SSRS Reports / Services references additional settings for LATAM Chile (99.20.100.650.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > SSRS Reports / Services references
- Menu item: $mi=LTMReport
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-ssrsreport-services

Test cases:

- `99.20.100.650.300.100` Enable SSRS Reports / Services references for a Chilean report — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.
- `99.20.100.650.300.200` Disable SSRS Reports / Services references for a Chilean report — When you configure the SSRS Reports/Services references page, a relation is established between the output of a report and the specified execution format.

### Manage SSRS reports and services references with Invoicing 365 in Dynamics 365 Finance (99.20.100.660)

- Work item type: Scenario
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu item: $mi=LTMReport
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### Configure SSRS Reports / Services references for Invoicing 365 (99.20.100.660.100)

- Work item type: System process
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > SSRS Reports / Services references
- Menu item: $mi=LTMReport
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `99.20.100.660.100.100` Manage a SSRS report / service reference as an ER Configuration for Invoicing 365 — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

#### Configure SSRS Reports / Services Invoicing 365 document formats setup (99.20.100.660.200)

- Work item type: System process
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > LATAM > SSRS Reports / Services references
- Menu item: $mi=LTMReport
- ISV solution: Invoicing 365 (Globalix 365)
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://marketplace.microsoft.com/en-us/product/artware.invoicing_365_e_invoice_for_globalization?tab=Overview

Test cases:

- `99.20.100.660.200.100` Add a SSRS Reports / Services Invoicing 365 document format setup — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.
- `99.20.100.660.200.200` Edit a SSRS Reports / Services Invoicing 365 document format setup — Invoicing 365 is a multi-country, multi-product electronic tax document platform developed by AW Global for Dynamics 365 customers in Latin America. It centralizes the issuance, registration, and fiscal compliance of electronic tax documents across LATAM—regardless of the country, tax authority, local technology provider, data exchange protocol, or document volume involved.

### Reset the data mart for financial reporter in Dynamics 365 Finance (99.20.100.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Reset the financial reporter data mart on the Financial reporting setup page (99.20.100.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Financial reporting > Financial reporting setup
- Menu item: FinancialReportingSetup
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/design-financial-reports; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/analytics/financial-reporting-user-identity-requirements

On the Financial reporting setup page, perform the work that backs "Reset the data mart for financial reporter in Dynamics 365 Finance".

Test cases:

- `99.20.100.700.100.200` View a Financial reporting setup record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.100.700.100.300` Update a Financial reporting setup record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Configure business performance analytics (BPA) in finance and operations apps (99.20.100.800)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management; Commerce; Human Resources; Project Operations
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure Azure Data Lake sync for finance and operations apps (99.20.100.900)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

### Reconcile conversation reporting with the CRM in Dynamics 365 Contact Center (99.20.100.910)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

In Dynamics 365 Contact Center, reporting owners compare conversation reporting with the related CRM information. They identify inconsistent definitions or records and the responsibility for resolving them before relying on cross-system totals. The outcome supports dependable reporting services and clear responsibility for discrepancies.

#### Review the identifiers that relate conversations to records in Dynamics 365 Contact Center (99.20.100.910.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center

A reporting analyst reviews the relationships between conversations and service records when reconciling customer engagement measures with case outcomes. In Dynamics 365 Contact Center, the conversation information includes the related Record, Customer, Channel, Status, Handle time, and Closed on. The related service record provides its number, customer, and status. These details help distinguish the unit being counted from the customer or issue to which it relates. Several conversations may need business interpretation against one issue rather than a simple assumption that counts should match. Unlinked conversations need an explicit reporting treatment so they do not disappear from the analysis. Reconciliation findings should not change who owns resolution of the underlying service issue. The outcome is a clearer basis for comparing conversation volume and effort with CRM results. Questions to ask include which measures should reconcile, how repeat and unlinked conversations are counted, and who resolves differences between service and engagement reporting. Listen for indicators such as unexplained count differences, missing conversations excluded from reports, and handling measures compared with case outcomes without a clear relationship.

Test cases:

- `99.20.100.910.010.010` View the conversation columns used to reconcile with records in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. At least one conversation record is required.
- `99.20.100.910.010.020` View the record columns used to reconcile with conversations in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing record is required.

### Configure Azure Synapse Link for finance and operations apps (99.20.100.950)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

## Configure and manage search (99.20.110.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Commerce; Customer Service; Sales
- Functional area: Business process catalog > Administer to operate

### Configure search in Dynamics 365 customer engagement apps (99.20.110.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Enable cloud powered search in Dynamics 365 Commerce (99.20.110.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Information technology > Applications > System administration

#### Enable cloud-powered search on the Commerce shared parameters page (99.20.110.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Menu path: Retail and Commerce > Headquarters setup > Commerce shared parameters
- Menu item: RetailSharedParameters
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/commerce/dev-itpro/manage-azure-maps; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/manage-bing-maps; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-device-activation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-configuration-installation; https://learn.microsoft.com/dynamics365/commerce/dev-itpro/retail-store-scale-unit-download-install

On the Commerce shared parameters page, perform the work that backs "Enable cloud powered search in Dynamics 365 Commerce".

Test cases:

- `99.20.110.200.100.200` View a Commerce shared parameters record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.110.200.100.300` Update a Commerce shared parameters record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Integrate a search provider with Dynamics 365 Commerce (99.20.110.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Information technology > Applications > System administration

## Configure and manage portals (99.20.120.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Field Service; Commerce; Power Pages
- Functional area: Business process catalog > Administer to operate

### Configure the Field Service customer portal in Dynamics 365 Field Service (99.20.120.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure a vendor collaboration portal in Power Pages (99.20.120.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Power Pages
- Functional area: Functional areas > Information technology > Applications > System administration

### Configure the Commerce B2B portal in Dynamics 365 Commerce (99.20.120.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > B2B eCommerce

### Configure the Commerce B2C e-commerce portal in Dynamics 365 Commerce (99.20.120.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Retail and Commerce
- Products: Commerce
- Functional area: Functional areas > Customer experience > Commerce > B2C eCommerce

## Manage organizational structure (99.20.130.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service; Finance
- Functional area: Business process catalog > Administer to operate

### Create legal entities in Finance and Operations apps (99.20.130.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create a legal entity on the Legal entities page (99.20.130.100.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: OMLegalEntities
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/get-started/tasks/change-banner-or-logo; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/plan-organizational-hierarchy; https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/create-legal-entity; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-oioubl-electronic-invoicing; https://learn.microsoft.com/dynamics365/finance/localizations/denmark/set-up-payment-slip-format; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-eur-payment-slip-report-giro; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-company-bank-accounts-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-company-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-payment-slip-format-project-invoices; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-details; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-experience; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-e-reporting-preparation; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-establishments-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/emea-fra-registration-numbers-setup-for-france; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00003-naf-codes-siret-numbers; https://learn.microsoft.com/dynamics365/finance/localizations/germany/emea-deu-print-separate-label-credit-memo-originating-sales; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00010-enter-tax-registration-ids-mexican-legal-entities; https://learn.microsoft.com/dynamics365/finance/localizations/japan/jp-00027-form-26-depreciable-tax-declaration; https://learn.microsoft.com/dynamics365/finance/localizations/japan/setup-japan-consumption-tax-report; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector

On the Legal entities page, perform the work that backs "Create legal entities in Finance and Operations apps".

Test cases:

- `99.20.130.100.010.100` Create a Legal entities record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.130.100.010.200` View a Legal entities record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.130.100.010.300` Update a Legal entities record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.130.100.010.400` Delete a Legal entities record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Manage legal entities´ LATAM tax and legal attributes (99.20.130.100.100)

- Work item type: System process
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Organizations > Legal entities
- Menu item: $mi=OMLegalEntities
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/en-us/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing legal entity tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

Test cases:

- `99.20.130.100.100.100` Add a legal entity´s LATAM tax and legal attributes — Managing legal entity tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `99.20.130.100.100.200` Edit a legal entity´s LATAM tax and legal attributes — Managing legal entity tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

### Create business units in customer engagement apps (99.20.130.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Create teams in customer engagement apps (99.20.130.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Sales; Customer Service; Field Service
- Functional area: Functional areas > Information technology > Applications > System administration

### Create teams in finance and operations apps (99.20.130.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Functional area: Functional areas > Information technology > Applications > System administration

#### Create a team on the Teams page (99.20.130.400.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: System administration
- Products: Finance
- Menu path: Organization administration > Organizations > Teams
- Menu item: OMTeam
- Functional area: Functional areas > Information technology > Applications > System administration

On the Teams page, perform the work that backs "Create teams in finance and operations apps".

Test cases:

- `99.20.130.400.100.100` Create a Teams record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.130.400.100.200` View a Teams record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.130.400.100.300` Update a Teams record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.130.400.100.400` Delete a Teams record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Manage visualization using hierarchy in Dynamics 365 Sales (99.20.130.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Sales
- Functional area: Functional areas > Information technology > Applications > System administration
- References: Overview of hierarchy visualization | Microsoft Learn
[https://learn.microsoft.com/en-us/dynamics365/sales/hierarchy-visualization]

#### Create and configure a visual hierarchy in Dynamics 365 Sales (99.20.130.500.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: App settings
- Products: Sales
- Menu path: Sales Hub > App Settings > General Settings > Visual hierarchy
- Menu item: msdyn_hierarchyconfiguration
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/en-us/dynamics365/sales/create-activate-hierarchy-visualizations

Create, inspect, and rename a single-table Account visual hierarchy definition in the Designer. Configure the parent relationship, view, tile form, and details form as part of initial creation. This is hierarchy configuration, not customer account maintenance or hierarchy security.

Test cases:

- `99.20.130.500.010.010` Create a draft Account visual hierarchy — Test type: Functional. Prerequisites: Approved create authority; unique @hierarchyName; Visual hierarchy design access in Dynamics 365 Sales; Account views and forms for visual hierarchies in Dynamics 365 Sales.
- `99.20.130.500.010.020` View a saved visual hierarchy definition — Test type: Functional. Prerequisites: A saved @hierarchyName draft exists from the create case; Visual hierarchy design access in Dynamics 365 Sales.
- `99.20.130.500.010.030` Update the visual hierarchy name — Test type: Functional. Prerequisites: The saved draft from the create case exists and is writable; @updatedHierarchyName is unique; design access is authorized.

#### Maintain tile display settings for a visual hierarchy in Dynamics 365 Sales (99.20.130.500.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: App settings
- Products: Sales
- Menu path: Sales Hub > App Settings > General Settings > Visual hierarchy
- Menu item: msdyn_hierarchyconfiguration
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/en-us/dynamics365/sales/create-activate-hierarchy-visualizations

Inspect and update the Account node's Tile display option settings in the visual hierarchy Designer. The captured surface contains Show picture, Show quick actions for this table, Show branch if empty, Width, Height, and Select color. The tested write changes Width only; other settings are inspected, not changed.

Test cases:

- `99.20.130.500.020.010` View Account tile display settings — Test type: Functional. Prerequisites: A saved Account hierarchy draft exists; use @hierarchyName or rebind it to @updatedHierarchyName after the rename case.
- `99.20.130.500.020.020` Update Account tile width — Test type: Functional. Prerequisites: A saved writable Account hierarchy draft exists; rebind @hierarchyName after the rename case. Approved test values @widthBefore=210 and @widthAfter=220. Capture the current value before writing.

## Configure and manage surveys (99.20.140.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Administer to operate

### Configure the Questionnaire system feature in finance and operations apps (99.20.140.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance; Supply Chain Management
- Functional area: Functional areas > Operations > Service operations > Service planning

Configure questionnaire answers, questions, schedules, planning classifications, reference types, and distribution groups for reusable surveys in finance and operations apps.

#### Configure and maintain Answer groups in Dynamics 365 Supply Chain Management (99.20.140.100.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Design > Answer groups
- Menu item: &mi=Display:KMAnswerCollection
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Answer groups to perform the observed configuration task. Questions to ask include which business conditions determine Description, who owns exceptions affecting Answer group, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.010.100` Create Answer groups — Prerequisites/setup: use an authorized user and representative Answer groups data. Validate the observed create behavior on Answer groups; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.010.200` View Answer groups — Prerequisites/setup: use an authorized user and representative Answer groups data. Validate the observed view behavior on Answer groups; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.010.300` Update Answer groups — Prerequisites/setup: use an authorized user and representative Answer groups data. Validate the observed update behavior on Answer groups; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.010.400` Delete Answer groups — Prerequisites/setup: use an authorized user and representative Answer groups data. Validate the observed delete behavior on Answer groups; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Questionnaires in Dynamics 365 Supply Chain Management (99.20.140.100.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Design > Questionnaires
- Menu item: &mi=Display:KMCollection
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Questionnaires to perform the observed configuration task. Questions to ask include which business conditions determine Description, who owns exceptions affecting Type of questionnaire, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.020.100` Create Questionnaires — Prerequisites/setup: use an authorized user and representative Questionnaires data. Validate the observed create behavior on Questionnaires; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.020.200` View Questionnaires — Prerequisites/setup: use an authorized user and representative Questionnaires data. Validate the observed view behavior on Questionnaires; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.020.300` Update Questionnaires — Prerequisites/setup: use an authorized user and representative Questionnaires data. Validate the observed update behavior on Questionnaires; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.020.400` Delete Questionnaires — Prerequisites/setup: use an authorized user and representative Questionnaires data. Validate the observed delete behavior on Questionnaires; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Questions in Dynamics 365 Supply Chain Management (99.20.140.100.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Design > Questions
- Menu item: &mi=Display:KMQuestion
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Questions to perform the observed configuration task. Questions to ask include which business conditions determine Input type, who owns exceptions affecting Answer group, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.030.100` Create Questions — Prerequisites/setup: use an authorized user and representative Questions data. Validate the observed create behavior on Questions; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.030.200` View Questions — Prerequisites/setup: use an authorized user and representative Questions data. Validate the observed view behavior on Questions; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.030.300` Update Questions — Prerequisites/setup: use an authorized user and representative Questions data. Validate the observed update behavior on Questions; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.030.400` Delete Questions — Prerequisites/setup: use an authorized user and representative Questions data. Validate the observed delete behavior on Questions; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Planned answer session in Dynamics 365 Supply Chain Management (99.20.140.100.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Distribute > Planned answer session
- Menu item: &mi=Display:KMKnowledgeCollectorPlanning
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Planned answer session to perform the observed configuration task. Questions to ask include which business conditions determine Questionnaire, who owns exceptions affecting Answer, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.040.100` Create Planned answer session — Prerequisites/setup: use an authorized user and representative Planned answer session data. Validate the observed create behavior on Planned answer session; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.040.200` View Planned answer session — Prerequisites/setup: use an authorized user and representative Planned answer session data. Validate the observed view behavior on Planned answer session; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.040.300` Update Planned answer session — Prerequisites/setup: use an authorized user and representative Planned answer session data. Validate the observed update behavior on Planned answer session; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.040.400` Delete Planned answer session — Prerequisites/setup: use an authorized user and representative Planned answer session data. Validate the observed delete behavior on Planned answer session; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Planning types in Dynamics 365 Supply Chain Management (99.20.140.100.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Distribute > Planning types
- Menu item: &mi=Display:KMKnowledgeCollectorPlanningType
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Planning types to perform the observed configuration task. Questions to ask include which business conditions determine Description, who owns exceptions affecting Type, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.050.100` Create Planning types — Prerequisites/setup: use an authorized user and representative Planning types data. Validate the observed create behavior on Planning types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.050.200` View Planning types — Prerequisites/setup: use an authorized user and representative Planning types data. Validate the observed view behavior on Planning types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.050.300` Update Planning types — Prerequisites/setup: use an authorized user and representative Planning types data. Validate the observed update behavior on Planning types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.050.400` Delete Planning types — Prerequisites/setup: use an authorized user and representative Planning types data. Validate the observed delete behavior on Planning types; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Questionnaire schedules in Dynamics 365 Supply Chain Management (99.20.140.100.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Distribute > Questionnaire schedules
- Menu item: &mi=Display:KMKnowledgeCollectorPlanningTable
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Questionnaire schedules to perform the observed configuration task. Questions to ask include which business conditions determine Date, who owns exceptions affecting Description, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.060.100` Create Questionnaire schedules — Prerequisites/setup: use an authorized user and representative Questionnaire schedules data. Validate the observed create behavior on Questionnaire schedules; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.060.200` View Questionnaire schedules — Prerequisites/setup: use an authorized user and representative Questionnaire schedules data. Validate the observed view behavior on Questionnaire schedules; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.060.300` Update Questionnaire schedules — Prerequisites/setup: use an authorized user and representative Questionnaire schedules data. Validate the observed update behavior on Questionnaire schedules; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.060.400` Delete Questionnaire schedules — Prerequisites/setup: use an authorized user and representative Questionnaire schedules data. Validate the observed delete behavior on Questionnaire schedules; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Questionnaire user groups in Dynamics 365 Supply Chain Management (99.20.140.100.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Distribute > Questionnaire user groups
- Menu item: &mi=Display:HRMVirtualNetworkGroupQuestionnaire
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Questionnaire user groups to perform the observed configuration task. Questions to ask include which business conditions determine Description, who owns exceptions affecting Group, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.070.100` Create Questionnaire user groups — Prerequisites/setup: use an authorized user and representative Questionnaire user groups data. Validate the observed create behavior on Questionnaire user groups; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.070.200` View Questionnaire user groups — Prerequisites/setup: use an authorized user and representative Questionnaire user groups data. Validate the observed view behavior on Questionnaire user groups; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.070.300` Update Questionnaire user groups — Prerequisites/setup: use an authorized user and representative Questionnaire user groups data. Validate the observed update behavior on Questionnaire user groups; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.070.400` Delete Questionnaire user groups — Prerequisites/setup: use an authorized user and representative Questionnaire user groups data. Validate the observed delete behavior on Questionnaire user groups; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Reference types in Dynamics 365 Supply Chain Management (99.20.140.100.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Supply Chain Management
- Menu path: Questionnaire > Distribute > Reference types
- Menu item: &mi=Display:KMConnectionTypeQuestionnaire
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Reference types to perform the observed configuration task. Questions to ask include which business conditions determine Table name, who owns exceptions affecting Description, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.080.100` Create Reference types — Prerequisites/setup: use an authorized user and representative Reference types data. Validate the observed create behavior on Reference types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.080.200` View Reference types — Prerequisites/setup: use an authorized user and representative Reference types data. Validate the observed view behavior on Reference types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.080.300` Update Reference types — Prerequisites/setup: use an authorized user and representative Reference types data. Validate the observed update behavior on Reference types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.080.400` Delete Reference types — Prerequisites/setup: use an authorized user and representative Reference types data. Validate the observed delete behavior on Reference types; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Question types in Dynamics 365 Finance (99.20.140.100.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Finance
- Menu path: Questionnaire > Setup > Question types
- Menu item: &mi=Display:KMQuestionType
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Question types to perform the observed configuration task. Questions to ask include which business conditions determine Description, who owns exceptions affecting Type, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.090.100` Create Question types — Prerequisites/setup: use an authorized user and representative Question types data. Validate the observed create behavior on Question types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.090.200` View Question types — Prerequisites/setup: use an authorized user and representative Question types data. Validate the observed view behavior on Question types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.090.300` Update Question types — Prerequisites/setup: use an authorized user and representative Question types data. Validate the observed update behavior on Question types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.090.400` Delete Question types — Prerequisites/setup: use an authorized user and representative Question types data. Validate the observed delete behavior on Question types; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Questionnaire types in Dynamics 365 Finance (99.20.140.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Finance
- Menu path: Questionnaire > Setup > Questionnaire types
- Menu item: &mi=Display:KMCollectionType
- Functional area: Functional areas > Operations > Service operations > Service planning

Use Questionnaire types to perform the observed configuration task. Questions to ask include which business conditions determine Description, who owns exceptions affecting Type of questionnaire, and how changes affect downstream operations or reporting.

Test cases:

- `99.20.140.100.100.100` Create Questionnaire types — Prerequisites/setup: use an authorized user and representative Questionnaire types data. Validate the observed create behavior on Questionnaire types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.100.200` View Questionnaire types — Prerequisites/setup: use an authorized user and representative Questionnaire types data. Validate the observed view behavior on Questionnaire types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.100.300` Update Questionnaire types — Prerequisites/setup: use an authorized user and representative Questionnaire types data. Validate the observed update behavior on Questionnaire types; the page must complete the action without unexpected validation or data loss.
- `99.20.140.100.100.400` Delete Questionnaire types — Prerequisites/setup: use an authorized user and representative Questionnaire types data. Validate the observed delete behavior on Questionnaire types; the page must complete the action without unexpected validation or data loss.

#### Maintain questionnaire parameters in Dynamics 365 Finance (99.20.140.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Questionnaire
- Products: Finance
- Menu path: Questionnaire > Setup > Questionnaire parameters
- Menu item: &mi=Display:KMKnowledgeCollectorParameters
- Functional area: Functional areas > Operations > Service operations > Service planning

Maintain the captured questionnaire number-sequence and anonymous-results parameters. During discovery, ask how Number sequence code and Allow anonymous results should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Number sequence code, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `99.20.140.100.200.100` Update questionnaire parameters — Expand General, enter only supplied values in the two captured controls, click Save, and stop at the captured boundary.

## Configure and manage IoT devices (99.20.150.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Administer to operate

## Configure and manage copilot capabilities (99.20.200.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Service; Microsoft 365 Copilot; Power Apps; Power Automate; Sales
- Functional area: Business process catalog > Administer to operate

### Connect Copilot Cowork to business data with Microsoft plugins (99.20.200.100)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-manage-plugins

Administrators deploy Microsoft plugins for Copilot Cowork, such as Dynamics 365 Sales, Dynamics 365 Customer Service, Dynamics 365 ERP, Fabric IQ, and Business Applications in Work IQ, from the Microsoft 365 admin center. Cowork can then query customer, service, financial, and analytics data from these systems while it carries out multistep work.

### Configure web search for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.200.200)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/copilot/manage

Administrators create the Allow web search in Copilot policy in Cloud Policy, for the whole tenant or for specific groups, to control whether Microsoft 365 Copilot and Copilot Chat can ground responses in web content from Bing. When web search is off, Copilot responds without sending web queries to Bing.

### Configure image generation and Vision for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.200.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-admin-center

Administrators use Copilot settings in the Microsoft 365 admin center to allow or prevent Copilot image generation and to turn screen and camera sharing (Vision) on or off for users. These controls decide which visual capabilities are available in Microsoft 365 Copilot experiences.

### Configure Copilot in admin centers for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.200.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-admin-center

Administrators use the Microsoft Copilot in admin centers setting in the Microsoft 365 admin center to manage whether eligible admins can use Copilot in supported admin centers. Admins who are allowed can use Copilot assistance while they operate Microsoft 365 services.

### Configure Azure DevOps data access for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.200.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-admin-center

Administrators use the Azure DevOps data in Microsoft 365 Copilot setting in the Microsoft 365 admin center to choose which users or groups can use the Azure DevOps integration. Allowed users can bring Azure DevOps data into Copilot through the remote Azure DevOps MCP server after the admin reviews the data-sharing terms.

### Deploy Copilot connectors for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.200.600)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/connectors/deployment-overview

Administrators deploy Microsoft 365 Copilot connectors from the connectors gallery in the Microsoft 365 admin center to bring content from external systems, such as ServiceNow or Salesforce, into Copilot and Microsoft Search. They set authentication, access permissions, schema, and crawl schedule, and can roll out to a subset of users first.

### Set up People Skills for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.200.700)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/people-skills-setup

Administrators set up People Skills from Copilot settings in the Microsoft 365 admin center, using the built-in library of more than 16,000 skills or an imported custom library. They choose whether to allow AI skills inferencing and sharing with Viva Insights, and later manage the library and sharing controls.

### Configure personalization and memory for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.200.800)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/copilot-personalization-memory

Administrators manage the Enhanced personalization control, which is on by default, to decide whether users can use Copilot memory features such as saved memories, chat history, and custom instructions. They also plan for memory retention and use eDiscovery to search, export, or delete memory data for data subject requests.

### Enable Copilot Cowork for users with spending policies in the Microsoft 365 admin center (99.20.200.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/copilot/cowork/cowork-access

Administrators grant access to Copilot Cowork by including users or security groups in a spending policy that selects Cowork in Cost Management in the Microsoft 365 admin center. Because policy scope is the access grant, administrators keep a user out of Cowork by excluding them from every policy that selects it, not by lowering credit limits.

### Configure discovery and access requests for Copilot Cowork in the Microsoft 365 admin center (99.20.200.910)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/discovery-setting-ai-experiences
https://learn.microsoft.com/microsoft-365/copilot/usage-based-billing-copilot-credits-monitor-spending

Administrators control whether users can discover and request Copilot Cowork before usage-based billing is set up for them. They review credit requests in Cost Management in the Microsoft 365 admin center and approve them by adding users to a spending policy that selects Cowork.

### Configure browser use for Copilot Cowork in the Microsoft 365 admin center (99.20.200.920)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-local-browser

Administrators turn on the Cowork browsing setting, which is off by default, in Copilot settings in the Microsoft 365 admin center and can limit it to specific security groups or users. Copilot Cowork can then complete browser tasks in the user's own Microsoft Edge, which keeps applying the organization's Edge policies, site restrictions, and data loss prevention.

### Configure Copilot feature settings for Power Apps in the Power Platform admin center (99.20.200.930)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/settings-features

Administrators use environment feature settings in the Power Platform admin center to control Copilot preview features for app makers, the AI chat experience for users of canvas and model-driven apps, the Copilot answer component, and AI prompts. These settings decide which Copilot capabilities each environment offers.

### Configure Copilot tenant settings for Power Platform in the Power Platform admin center (99.20.200.940)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Power Apps
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-platform/admin/tenant-settings

Administrators review tenant settings in the Power Platform admin center that govern Copilot across Power Platform, such as Copilot in Power Apps preview features, Copilot feedback, publishing Copilot Studio agents with AI features, Copilot Studio authors, and the hosted browser for computer use. These settings apply across all environments in the tenant.

### Configure Copilot for Power Automate cloud flows in the Power Platform admin center (99.20.200.950)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Power Automate
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/power-automate/faq-copilot-cloud-flows

Copilot in Power Automate cloud flows is on by default in regions with local AI capacity, and in other regions administrators turn it on by allowing data movement across regions in the Power Platform admin center. Administrators turn it off by removing that consent or, where it is on by default, by contacting Microsoft Support.

### Configure Copilot for Dynamics 365 Sales in Sales Hub (99.20.200.960)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/sales/enable-setup-copilot

Administrators allow data movement across regions in the Power Platform admin center where needed and then turn Copilot on or off in Sales Hub app settings, either for all sales apps or for individual apps. Turning on auditing for leads, opportunities, and accounts lets Copilot show recent changes to those records.

### Enable Copilot AI features for the Dynamics 365 Sales agent (99.20.200.970)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Sales
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoft-sales-copilot/suggested-replies

Tenant administrators turn on Copilot AI features for the Sales agent in its administrator settings for the whole organization or for selected security groups, and CRM administrators can turn them on for specific environments. Administrators also consent to data movement where required and can opt in to preview features.

### Configure Copilot features for Dynamics 365 Customer Service in the Copilot Service admin center (99.20.200.980)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/configure-copilot-features

Administrators enable AI-powered Copilot features for an environment in the Power Platform admin center, opt in through the Copilot Service admin center, and choose the Copilot immersive or side pane experience. They assign Copilot features to service representatives through experience profiles in Copilot Service workspace.

### Configure Copilot capabilities for Dynamics 365 Business Central (99.20.200.990)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Business Central
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/business-central/enable-ai

Administrators use the Copilot & agent capabilities page in Dynamics 365 Business Central to allow data movement across geographies where needed and to activate or deactivate individual Copilot and agent features. They grant users access to each capability through permission sets.

## Configure and manage Microsoft Teams integrations (99.20.210.000)

- Work item type: Process
- Type: Setup
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot; Teams
- Functional area: Business process catalog > Administer to operate

### Configure Copilot meeting policies for Microsoft 365 Copilot in the Teams admin center (99.20.210.100)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoftteams/copilot-teams-transcription

Teams administrators set the transcription policy and the Copilot setting in meeting policies in the Teams admin center to decide how Copilot works in meetings and events. Values such as On with saved transcript required, the default, determine whether Copilot is available only during a meeting or also afterward.

### Configure Facilitator for Microsoft 365 Copilot in the Teams admin center (99.20.210.200)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoftteams/facilitator-teams

Teams administrators allow the Facilitator agent for all users or for selected groups in the Teams admin center and confirm that Loop experiences in Teams are turned on. Facilitator then helps licensed users keep meetings on track with shared AI notes, agendas, and timers, including in Teams Rooms.

### Pin the Copilot app for Microsoft 365 Copilot in the Teams admin center (99.20.210.300)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoftteams/teams-app-setup-policies

Teams administrators use app setup policies in the Teams admin center to install and pin the Copilot app and agents, set their order in the Teams app bar, and control whether users can upload custom apps. Copilot is pinned by default for licensed users, and setup policies manage its placement for everyone else.

### Configure a custom dictionary for Microsoft 365 Copilot in the Microsoft 365 admin center (99.20.210.400)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoftteams/copilot-custom-dictionary
https://learn.microsoft.com/microsoft-365/copilot/configure-copilot-admin-center

Administrators upload a custom dictionary of organization-specific terms, acronyms, and product names in Copilot settings in the Microsoft 365 admin center. The dictionary improves how Teams transcribes these terms in meetings and events organized by users with a Copilot license.

### Configure meeting and messaging policies in the Teams admin center (99.20.210.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Products: Teams
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/microsoftteams/meeting-policies-overview
https://learn.microsoft.com/microsoftteams/messaging-policies-in-teams

Teams administrators use meeting policies and messaging policies in the Teams admin center to control features such as recording, transcription, lobby bypass, and chat options for users and groups. Users get the global policy unless an administrator assigns them a custom policy.

## Configure and manage geofencing and geolocation settings (99.20.220.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Administer to operate

## Configure and manage agents (99.20.230.000)

- Work item type: Process
- Status: 65 - Deprecated (final)
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Alt. sequence: 99.70.000.000
- Functional area: Business process catalog > Administer to operate

## Define address and location policies (99.20.300.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup

Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.

### Define address books in finance and operations apps (99.20.300.050)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Organization structure

Define address books that organize party and organization address records for controlled use across finance and operations apps.

#### Create and configure address book in Dynamics 365 Finance (99.20.300.050.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Address books
- Menu item: DirAddressBook
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Address books setup surface to configure setup data for Define address books in finance and operations apps.

Test cases:

- `99.20.300.050.310.100` Create address book — Validate create address book using the profiled setup surface.
- `99.20.300.050.310.200` Record info — Validate record info using the profiled setup surface.
- `99.20.300.050.310.300` Read mode — Validate read mode using the profiled setup surface.
- `99.20.300.050.310.400` Revert — Validate revert using the profiled setup surface.
- `99.20.300.050.310.500` 0 — Validate 0 using the profiled setup surface.

### Manage country/regions in Dynamics 365 Finance (99.20.300.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu item: $mi=LogisticsAddressFormatTabPageCountry
- Functional area: Functional areas > Information technology > Applications > System administration

#### Manage country/regions on the Address setup page (99.20.300.100.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup
- Menu item: LogisticsAddressCounty
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-import-create-postal-codes-manually

On the Address setup page (Country/region tab), perform the work that backs "Manage country/regions in Dynamics 365 Finance".

Test cases:

- `99.20.300.100.010.100` Create a Country/region record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.100.010.200` View a Country/region record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.100.010.300` Update a Country/region record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.100.010.400` Delete a Country/region record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure country/regions (99.20.300.100.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > Country/region
- Menu item: $mi=LogisticsAddressFormatTabPageCountry
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup">https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup</a> </div>

Test cases:

- `99.20.300.100.100.100` Add a country/region — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.100.100.200` Edit a country/region — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.100.100.300` Remove a country/region — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.

#### Configure country/regions foreign status (99.20.300.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > Country/region > LATAM > LATAM
- Menu item: $mi=LogisticsAddressFormatTabPageCountryLTMCountryMenuButtonLTMCountryExtension
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

Test cases:

- `99.20.300.100.200.100` Manage a country/region foreign status — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

#### Configure the tax application for country/regions (99.20.300.100.300)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > Country/region > LATAM > Tax application
- Menu item: $mi=LogisticsAddressFormatTabPageCountryLTMCountryMenuButtonLTMTaxApplicationRelation
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

Test cases:

- `99.20.300.100.300.100` Create a tax application record for a country/region — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.100.300.200` Edit a tax application record for a country/region — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.100.300.300` Delete a tax application record for a country/region — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

#### Create and configure address setup in Dynamics 365 Finance (99.20.300.100.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Addresses > Address setup (Address format lines)
- Menu item: LogisticsAddressFormat
- Functional area: Functional areas > Information technology > Applications > System administration

Use the captured Address setup surface to create and configure address setup in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `99.20.300.100.810.100` Create address setup — Prerequisite: open the cached Address setup page and perform one profile-supported objective: Create address setup. Do not infer continuation beyond captured controls.
- `99.20.300.100.810.200` Add — Prerequisite: open the cached Address setup page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `99.20.300.100.810.300` Update addresses — Prerequisite: open the cached Address setup page and perform one profile-supported objective: Update addresses. Do not infer continuation beyond captured controls.
- `99.20.300.100.810.400` Remove — Prerequisite: open the cached Address setup page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `99.20.300.100.810.500` Up — Prerequisite: open the cached Address setup page and perform one profile-supported objective: Up. Do not infer continuation beyond captured controls.

### Manage states in Dynamics 365 Finance (99.20.300.200)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu item: $mi=LogisticsAddressFormatTabPageState
- Functional area: Functional areas > Information technology > Applications > System administration

#### Manage states on the Address setup page (99.20.300.200.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup
- Menu item: LogisticsAddressCounty
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-import-create-postal-codes-manually

On the Address setup page (State/province tab), perform the work that backs "Manage states in Dynamics 365 Finance".

Test cases:

- `99.20.300.200.010.100` Create a State/province record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.200.010.200` View a State/province record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.200.010.300` Update a State/province record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.200.010.400` Delete a State/province record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure states (99.20.300.200.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > State/province
- Menu item: $mi=LogisticsAddressFormatTabPageState
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup">https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup</a> </div>

Test cases:

- `99.20.300.200.100.100` Add a states — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.200.100.200` Edit a state — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.200.100.300` Remove a state — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.

#### Configure the tax application for states (99.20.300.200.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > State/province > LATAM > Tax application
- Menu item: $mi=LogisticsAddressFormatTabPageStateLTMStateMenuButtonLTMTaxApplicationRelationState
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

Test cases:

- `99.20.300.200.200.100` Create a tax application record for a state — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.200.200.200` Edit a tax application record for a state — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.200.200.300` Delete a tax application record for a state — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

### Manage counties in Dynamics 365 Finance (99.20.300.300)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu item: $mi=LogisticsAddressFormatTabPageCounty
- Functional area: Functional areas > Information technology > Applications > System administration

#### Manage counties on the Address setup page (99.20.300.300.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup
- Menu item: LogisticsAddressCounty
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-import-create-postal-codes-manually

On the Address setup page (County tab), perform the work that backs "Manage counties in Dynamics 365 Finance".

Test cases:

- `99.20.300.300.010.100` Create a County record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.300.010.200` View a County record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.300.010.300` Update a County record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.300.010.400` Delete a County record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure counties (99.20.300.300.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > County
- Menu item: $mi=LogisticsAddressFormatTabPageCounty
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup">https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup</a> </div>

Test cases:

- `99.20.300.300.100.100` Add a county — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.300.100.200` Edit a county — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.300.100.300` Remove a county — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.

#### Configure the tax application for counties (99.20.300.300.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > County > LATAM > Tax application
- Menu item: $mi=LogisticsAddressFormatTabPageCountyLTMAddressCountyMenuButtonLTMTaxApplicationRelationCounty
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

Test cases:

- `99.20.300.300.200.100` Create a tax application record for a county — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.300.200.200` Edit a tax application record for a county — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.300.200.300` Delete a tax application record for a county — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

### Manage cities in Dynamics 365 Finance (99.20.300.400)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu item: $mi=LogisticsAddressFormatTabPageCity
- Functional area: Functional areas > Information technology > Applications > System administration

#### Manage cities on the Address setup page (99.20.300.400.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup
- Menu item: LogisticsAddressCounty
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-import-create-postal-codes-manually

On the Address setup page (City tab), perform the work that backs "Manage cities in Dynamics 365 Finance".

Test cases:

- `99.20.300.400.010.100` Create a City record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.400.010.200` View a City record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.400.010.300` Update a City record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.400.010.400` Delete a City record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure cities (99.20.300.400.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > City
- Menu item: $mi=LogisticsAddressFormatTabPageCity
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup">https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup</a> </div>

Test cases:

- `99.20.300.400.100.100` Add a city — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.400.100.200` Edit a city — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.400.100.300` Remove a city — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.

#### Configure the tax application for cities (99.20.300.400.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > City > LATAM > Tax application
- Menu item: $mi=LogisticsAddressFormatTabPageCityLTMAddressCityMenuButtonLTMTaxApplicationRelationCity
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

Test cases:

- `99.20.300.400.200.100` Create a tax application record for a city — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.400.200.200` Edit a tax application record for a city — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.400.200.300` Delete a tax application record for a city — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

### Manage districts in Dynamics 365 Finance (99.20.300.500)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu item: $mi=LogisticsAddressFormatTabPageDistrict
- Functional area: Functional areas > Information technology > Applications > System administration

#### Manage districts on the Address setup page (99.20.300.500.010)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup
- Menu item: LogisticsAddressCounty
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-nfe-certs; https://learn.microsoft.com/dynamics365/finance/localizations/brazil/latam-bra-tax-attributes; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-import-create-postal-codes-manually

On the Address setup page (District tab), perform the work that backs "Manage districts in Dynamics 365 Finance".

Test cases:

- `99.20.300.500.010.100` Create a District record — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.500.010.200` View a District record — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.500.010.300` Update a District record — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `99.20.300.500.010.400` Delete a District record — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Configure districts (99.20.300.500.100)

- Work item type: System process
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > District
- Menu item: $mi=LogisticsAddressFormatTabPageDistrict
- Functional area: Functional areas > Information technology > Applications > System administration
- References: <div><a href="https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup">https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/global-address-book-address-setup</a> </div>

Test cases:

- `99.20.300.500.100.100` Add a district — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.500.100.200` Edit a district — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.
- `99.20.300.500.100.300` Remove a district — Global regions where your organization operates might have different address format types. You must be able to adjust to the appropriate address format when a postal address is shown for each region. You can use the Address setup page to set up the postal address formats that are required for your organization.

#### Configure the tax application for districts prefixes (99.20.300.500.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Organization administration > Global address book > Addresses > Address setup > District > LATAM > Tax application
- Menu item: $mi=LogisticsAddressFormatTabPageDistrictLTMAddressCountyMenuButtonCopy1LTMTaxApplicationRelation1
- Functional area: Functional areas > Information technology > Applications > System administration
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-address-setup

Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

Test cases:

- `99.20.300.500.200.100` Create a tax application record for a district — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.500.200.200` Edit a tax application record for a district — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.
- `99.20.300.500.200.300` Delete a tax application record for a district — Each Latin American country/region has a tax identification ID to identify its taxpayers. This process associates the tax identification ID with each country or region, state or province, and county by using the LATAM extension from the Address setup page.

### Configure global address books in finance and operations apps (99.20.300.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configure global address-book translations, ownership, name formats, registrations, and relationship classifications used consistently across finance and operations apps.

#### Configure and maintain Translations in Dynamics 365 Finance (99.20.300.600.010)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Addresses > Translations
- Menu item: &mi=Display:DirTranslation
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Translations to perform the observed configuration task. Questions to ask include how teams use Translations, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.010.100` View Translations — Prerequisites/setup: use an authorized user and representative Translations data. Validate the observed view behavior on Translations; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.010.200` Update Translations — Prerequisites/setup: use an authorized user and representative Translations data. Validate the observed update behavior on Translations; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Confirm location owners in Dynamics 365 Finance (99.20.300.600.020)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Global address book > Confirm location owners
- Menu item: &mi=Display:LogisticsUnownedSinglePartyLocations
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Confirm location owners to perform the observed configuration task. Questions to ask include how teams use Confirm location owners, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.020.100` View Confirm location owners — Prerequisites/setup: use an authorized user and representative Confirm location owners data. Validate the observed view behavior on Confirm location owners; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Global address book in Dynamics 365 Finance (99.20.300.600.030)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Global address book
- Menu item: &mi=Display:GlobalAddressBookListPage
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Party to perform the observed configuration task. Questions to ask include how teams use Global address book, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.030.100` Create Global address book — Prerequisites/setup: use an authorized user and representative Global address book data. Validate the observed create behavior on Party; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.030.200` View Global address book — Prerequisites/setup: use an authorized user and representative Global address book data. Validate the observed view behavior on Party; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.030.300` Update Global address book — Prerequisites/setup: use an authorized user and representative Global address book data. Validate the observed update behavior on Party; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Name sequences in Dynamics 365 Finance (99.20.300.600.040)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Name sequences
- Menu item: &mi=Display:DirNameSequence
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Name sequences to perform the observed configuration task. Questions to ask include how teams use Name sequences, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.040.100` Create Name sequences — Prerequisites/setup: use an authorized user and representative Name sequences data. Validate the observed create behavior on Name sequences; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.040.200` View Name sequences — Prerequisites/setup: use an authorized user and representative Name sequences data. Validate the observed view behavior on Name sequences; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.040.300` Update Name sequences — Prerequisites/setup: use an authorized user and representative Name sequences data. Validate the observed update behavior on Name sequences; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.040.400` Delete Name sequences — Prerequisites/setup: use an authorized user and representative Name sequences data. Validate the observed delete behavior on Name sequences; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Name title and suffix in Dynamics 365 Finance (99.20.300.600.050)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Name title and suffix
- Menu item: &mi=Display:DirNameAffix
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Name title and suffix to perform the observed configuration task. Questions to ask include how teams use Name title and suffix, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.050.100` Create Name title and suffix — Prerequisites/setup: use an authorized user and representative Name title and suffix data. Validate the observed create behavior on Name title and suffix; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.050.200` View Name title and suffix — Prerequisites/setup: use an authorized user and representative Name title and suffix data. Validate the observed view behavior on Name title and suffix; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.050.300` Update Name title and suffix — Prerequisites/setup: use an authorized user and representative Name title and suffix data. Validate the observed update behavior on Name title and suffix; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.050.400` Delete Name title and suffix — Prerequisites/setup: use an authorized user and representative Name title and suffix data. Validate the observed delete behavior on Name title and suffix; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Issuing agencies in Dynamics 365 Finance (99.20.300.600.060)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Registration types > Issuing agencies
- Menu item: &mi=Display:RegNumIssuerTable
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Issuing agencies to perform the observed configuration task. Questions to ask include how teams use Issuing agencies, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.060.100` Create Issuing agencies — Prerequisites/setup: use an authorized user and representative Issuing agencies data. Validate the observed create behavior on Issuing agencies; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.060.200` View Issuing agencies — From the Dynamics 365 home page, open Organization administration > Global address book > Registration types > Issuing agencies. Select the existing agency whose Issuing agency matches @issuingAgency. If the approved identity is absent or ambiguous, resolve it before continuing. Review the captured fields against the approved existing configuration without changing records.
- `99.20.300.600.060.300` Update Issuing agencies — Prerequisites/setup: use an authorized user and representative Issuing agencies data. Validate the observed update behavior on Issuing agencies; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.060.400` Delete Issuing agencies — Prerequisites/setup: use an authorized user and representative Issuing agencies data. Validate the observed delete behavior on Issuing agencies; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Registration categories in Dynamics 365 Finance (99.20.300.600.070)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Registration types > Registration categories
- Menu item: &mi=Display:TaxRegistrationLegislationTypes
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Registration categories to perform the observed configuration task. Questions to ask include how teams use Registration categories, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.070.100` Create Registration categories — Prerequisites/setup: use an authorized user and representative Registration categories data. Validate the observed create behavior on Registration categories; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.070.200` View Registration categories — From the Dynamics 365 home page, open Organization administration > Global address book > Registration types > Registration categories. Select the existing assignment whose Registration type and Registration category match @registrationType and @registrationCategory. Resolve missing or ambiguous matches before continuing. Review the captured fields against the approved existing configuration without changing records.
- `99.20.300.600.070.300` Update Registration categories — Prerequisites/setup: use an authorized user and representative Registration categories data. Validate the observed update behavior on Registration categories; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.070.400` Delete Registration categories — Prerequisites/setup: use an authorized user and representative Registration categories data. Validate the observed delete behavior on Registration categories; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Registration types in Dynamics 365 Finance (99.20.300.600.080)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Registration types > Registration types
- Menu item: &mi=Display:TaxRegistrationType
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Registration types to perform the observed configuration task. Questions to ask include how teams use Registration types, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.080.100` Create Registration types — Prerequisites/setup: use an authorized user and representative Registration types data. Validate the observed create behavior on Registration types; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.080.200` View Registration types — From the Dynamics 365 home page, open Organization administration > Global address book > Registration types > Registration types. Select the existing registration type whose Name matches @registrationTypeName. Resolve a missing or ambiguous identity before continuing. Review the captured fields against the approved existing configuration without changing records.
- `99.20.300.600.080.300` Update Registration types — Prerequisites/setup: use an authorized user and representative Registration types data. Validate the observed update behavior on Registration types; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.080.400` Delete Registration types — Prerequisites/setup: use an authorized user and representative Registration types data. Validate the observed delete behavior on Registration types; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Relationship types in Dynamics 365 Finance (99.20.300.600.090)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Relationship Types
- Menu item: &mi=Display:DirRelationshipTypeTable
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Relationship types to perform the observed configuration task. Questions to ask include how teams use Relationship types, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.090.100` Create Relationship types — Prerequisites/setup: use an authorized user and representative Relationship types data. Validate the observed create behavior on Relationship types; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.090.200` View Relationship types — Prerequisites/setup: use an authorized user and representative Relationship types data. Validate the observed view behavior on Relationship types; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.090.300` Update Relationship types — Prerequisites/setup: use an authorized user and representative Relationship types data. Validate the observed update behavior on Relationship types; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.090.400` Delete Relationship types — Prerequisites/setup: use an authorized user and representative Relationship types data. Validate the observed delete behavior on Relationship types; the page must complete the action without unexpected validation or data loss.

#### Configure and maintain Translations in Dynamics 365 Finance (99.20.300.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Translations
- Menu item: &mi=Display:DirTranslation_LogisticsLocationRole
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use Translations to perform the observed configuration task. Questions to ask include how teams use Translations, which roles may change this setup, and what downstream behavior or audit evidence must be protected.

Test cases:

- `99.20.300.600.100.100` View Translations — Prerequisites/setup: use an authorized user and representative Translations data. Validate the observed view behavior on Translations; the page must complete the action without unexpected validation or data loss.
- `99.20.300.600.100.200` Update Translations — Prerequisites/setup: use an authorized user and representative Translations data. Validate the observed update behavior on Translations; the page must complete the action without unexpected validation or data loss.

#### Create and configure address book in Dynamics 365 Finance (99.20.300.600.910)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration >  Global address book > Address books
- Menu item: DirAddressBook
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the cached Address books profile to maintain the address book setup or verification surface. Use only captured controls, fields, tabs, and stop boundaries from the profile.

Test cases:

- `99.20.300.600.910.100` Create address book — Perform the profile-supported operation 'Create address book' for Address books. Do not infer continuation beyond captured controls.
- `99.20.300.600.910.200` View address book — Perform the profile-supported operation 'View address book' for Address books. Do not infer continuation beyond captured controls.
- `99.20.300.600.910.300` Add — Perform the profile-supported operation 'Add' for Address books. Do not infer continuation beyond captured controls.
- `99.20.300.600.910.400` Delete address book — Perform the profile-supported operation 'Delete address book' for Address books. Do not infer continuation beyond captured controls.

## Configure and manage calendars (99.20.310.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Business process catalog > Administer to operate

Configure and manage calendars defines setup capabilities within Administer system features.

### Configure and manage calendars in finance and operations apps (99.20.310.050)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Functional area: Functional areas > Human resources > Human resources

Configure and manage calendars in finance and operations apps contains configuration tasks for this system feature.

#### Create and configure period template in Dynamics 365 Supply Chain Management (99.20.310.050.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Supply Chain Management
- Menu path: Organization administration > Setup > Calendars > Period templates
- Menu item: WorkPeriodTemplate
- Functional area: Functional areas > Human resources > Human resources

Use the captured Period templates setup surface to configure setup data for Configure and manage calendars in finance and operations apps.

Test cases:

- `99.20.310.050.310.100` Create period template — Validate create period template using the profiled setup surface.
- `99.20.310.050.310.200` Record info — Validate record info using the profiled setup surface.
- `99.20.310.050.310.300` Read mode — Validate read mode using the profiled setup surface.
- `99.20.310.050.310.400` Revert — Validate revert using the profiled setup surface.
- `99.20.310.050.310.500` 0 — Validate 0 using the profiled setup surface.

#### Create and configure working time calendar in Dynamics 365 Human Resources (99.20.310.050.320)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Payroll
- Products: Human Resources
- Menu path: Payroll > Setup > Scheduling > Calendars
- Menu item: WorkCalendarTable
- Functional area: Functional areas > Human resources > Human resources

Use the captured Working time calendars setup surface to configure setup data for Configure and manage calendars in finance and operations apps.

Test cases:

- `99.20.310.050.320.100` View working time calendar — Validate view working time calendar using the profiled setup surface.
- `99.20.310.050.320.200` Working times — Validate working times using the profiled setup surface.
- `99.20.310.050.320.300` Copy calendar — Validate copy calendar using the profiled setup surface.

## Configure and manage electronic signatures (99.20.320.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Functional area: Business process catalog > Administer to operate

Configure and manage electronic signatures defines setup capabilities within Administer system features.

### Configure and manage electronic signatures in finance and operations apps (99.20.320.050)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Organization structure

Configure and manage electronic signatures in finance and operations apps contains configuration tasks for this system feature.

#### Create and configure signing limit policy in Dynamics 365 Finance (99.20.320.050.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Signing limits > Signing limit policies
- Menu item: HRPLimitPolicyListPage
- Functional area: Functional areas > Finance > Accounting > Organization structure

Use the captured Signing limit policies setup surface to configure setup data for Configure and manage electronic signatures in finance and operations apps.

Test cases:

- `99.20.320.050.310.100` Create signing limit policy — Validate create signing limit policy using the profiled setup surface.
- `99.20.320.050.310.200` View signing limit policy — Validate view signing limit policy using the profiled setup surface.
- `99.20.320.050.310.300` Retire policy — Validate retire policy using the profiled setup surface.
- `99.20.320.050.310.400` Parameters — Validate parameters using the profiled setup surface.

## Administer communication channels (99.20.900.000)

- Work item type: Process
- Type: Setup
- Status: 10 - New
- Products: Contact Center
- Functional area: Business process catalog > Administer to operate
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/administer-to-operate-introduction

Channel administrators maintain the technical entry points through which conversations reach the service platform. They coordinate channel connections, published numbers, chat entry points and embedding with the relevant service owners. Technical enablement is distinguished from the operating policies used to route or answer a request. The outcome is maintained communication infrastructure with understandable administrative boundaries.

### Connect published phone numbers to dedicated workstreams in Dynamics 365 Contact Center (99.20.900.100)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-teams-phone-in-voice-channel
https://learn.microsoft.com/en-us/dynamics365/contact-center/use/voice-dca-application
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-acs-resource
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-block-number
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-bring-your-own-number
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-connect-existing-resource
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-connect-new-resource
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-contextual-transfer-external-ivr
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-disconnect-from-acs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-faqs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-inbound-calling
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-manage-phone-numbers
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-music
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-outbound-calling
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-pva-bots
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-supported-languages
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-sync-from-acs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-trial-phone-numbers
https://learn.microsoft.com/en-us/dynamics365/customer-service/implement/voice-channel-best-practices
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-call-customer

In Dynamics 365 Contact Center, channel administrators associate published telephone entry points with the intended workstreams. They coordinate technical connections with service ownership rather than assuming number publication defines the routing policy. The outcome is maintained communication infrastructure with understandable administrative boundaries.

#### Create and configure a voice workstream in Dynamics 365 Contact Center (99.20.900.100.010)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel

A contact center administrator configures a voice workstream when inbound calls need a defined handling and distribution context. In Dynamics 365 Contact Center, the workstream information includes Name, Channel, Direction, and Mode. The mode distinguishes Simplified and Legacy configuration. Distribution choices include Push or Pick, while capacity can be unit-based or profile-based. Capacity required, Default queue, and Fallback language provide further operating context. The administrator relates these choices to the intended service demand and representative working model. A separate workstream should reflect a meaningful handling need rather than merely duplicate an organizational team name. Unclear capacity assumptions or conflicting distribution expectations need agreement with the service owner before the setup is relied on. The workstream then provides context for the separate tasks that associate numbers and review queue routing. Questions to ask include what requires distinct call handling, how representatives are expected to receive work, and how call workload should be reflected in capacity planning. Listen for indicators such as duplicate workstreams with no different purpose, capacity choices inconsistent with the representative model, and fallback-language decisions with no accountable owner.

Test cases:

- `99.20.900.100.010.010` View the settings of the voice workstream in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing voice workstream is required.
- `99.20.900.100.010.020` Create a voice workstream in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. Creating a workstream needs separate execution approval, administrator access and a disposable name.

#### Assign the default queue and routing for a voice workstream in Dynamics 365 Contact Center (99.20.900.100.020)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/enable-entities-for-queues

A contact center administrator reviews a voice workstream's default queue when establishing which team should receive its calls. In Dynamics 365 Contact Center, the workstream context includes Default queue and a routing relationship. The administrator compares that destination with the purpose of the published service number. A queue suited to general voice service may not be suitable for a specialized or language-specific need. The default destination should be understood separately from any more specific routing rules. A queue without an accountable receiving team needs attention before callers are directed toward it. Reviewing the destination does not itself prove that calls have been assigned successfully. The outcome supports the queue and routing owners in completing an appropriate voice-handling arrangement. Questions to ask include what should happen when more specific routing does not identify a destination, who maintains the receiving team's coverage, and how routing changes are communicated to service operations. Listen for indicators such as voice calls associated with a messaging destination, queues with no responsible team, and fallback arrangements that nobody reviews after organizational changes.

Test cases:

- `99.20.900.100.020.010` View the default queue of a voice workstream in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. An existing voice workstream is required.

#### Review the voice channel settings of a phone number in Dynamics 365 Contact Center (99.20.900.100.030)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-teams-phone-in-voice-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-inbound-calling
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-manage-phone-numbers
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-outbound-calling
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/voice-channel-call-customer

A contact center administrator reviews the voice settings for a published phone number before relying on the intended caller experience. In Dynamics 365 Contact Center, the settings connect a number with its workstream and operating hours. Recording, transcription, and recording-consent choices describe important parts of that experience. Queue-position and average-wait announcements provide further caller communication options. Anonymous caller identification and post-call survey choices also need consideration for the number's purpose. The administrator relates these choices to service policy rather than copying another number's setup without review. Incorrect workstream associations or unclear recording policy should be resolved with the service and compliance owners. The outcome is an agreed number-level configuration basis for subsequent caller-experience validation. Questions to ask include how each number's audience affects recording and announcements, who maintains its operating hours, and what callers should understand before recording begins. Listen for indicators such as published numbers tied to the wrong service, recording choices with no consent policy owner, and wait announcements that do not match the promised customer experience.

Test cases:

- `99.20.900.100.030.010` View the voice setting of a phone number in Dynamics 365 Contact Center — Test design only; no business writes are authorized by this file. A voice setting exists for the number.

#### Enable the voice channel in Dynamics 365 Contact Center (99.20.900.100.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/administer/configure-teams-phone-in-voice-channel
https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/provision-channels
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-acs-resource
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-faqs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-install
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/voice-channel-pva-bots

A platform administrator enables voice capability when the organization is ready to provision the voice channel for contact center use. In Dynamics 365 Contact Center, the Manage channels experience includes the voice enablement option and Voice and SMS Terms. The administrator needs the appropriate organizational authority and licensing context before proceeding. Accepting service terms and enabling the channel are provisioning decisions, not the same as connecting a published number to a workstream. After provisioning, the channel state needs review so an incomplete setup is not mistaken for usable voice service. A reported provisioning error should be passed to the platform owner with enough detail to investigate. The administrator should not treat repeated changes to enablement as a substitute for understanding the error. The outcome supports the separate work of number configuration, routing, and service validation. Questions to ask include who accepts the service terms, how provisioning completion is judged, and who owns resolution when the channel remains unavailable. Listen for indicators such as voice setup assumed complete because an option was selected, provisioning errors with no assigned owner, and number rollout commitments made before the channel state is understood.

Test cases:

- `99.20.900.100.040.010` Enable the voice channel from Manage channels in Dynamics 365 Contact Center — Prerequisite: licensing for voice and the System Administrator role on the root business unit. Design only; do not save.
- `99.20.900.100.040.020` Verify voice channel provisioning outcome in Dynamics 365 Contact Center — Prerequisite: the voice channel was saved in the target environment. Design only; do not turn the channel off.

### Configure customer chat engagement in Dynamics 365 Contact Center (99.20.900.500)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/card-support-in-channels
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/embed-chat-widget-portal
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/migrate-config-data-for-live-chat
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/develop-live-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/call-options-visual-engagement

In Dynamics 365 Contact Center, channel administrators maintain the technical chat entry experience offered to customers. The configuration is coordinated with service policy but does not determine the answer to an individual request. The outcome is maintained communication infrastructure with understandable administrative boundaries.

#### Create the chat channel and link it to a workstream in Dynamics 365 Contact Center (99.20.900.500.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/agent-display-name

A contact center administrator creates a modern chat channel when customer chat needs an identified language and workstream association. In Dynamics 365 Contact Center, the channel-creation experience collects the channel name, language, and workstream details. The administrator considers how this entry point fits the intended service audience. An existing chat workstream may also need a deliberate decision about introducing the modern widget experience. Representative display-name settings determine how the person handling the chat is presented to customers. Full name, first name, last name, and nickname represent different identity-presentation choices for the widget. Those presentation decisions should align with service policy rather than being treated as an incidental default. The outcome provides a configured channel context for subsequent widget content and customer-engagement setup. Questions to ask include how customers should recognize the person helping them, what requires a separate language or workstream, and who approves presentation changes when an existing widget is modernized. Listen for indicators such as inconsistent representative names, duplicate chat entry points with unclear purpose, and workstream changes made without considering the customer audience.

Test cases:

- `99.20.900.500.010.010` Create a modern chat channel linked to a workstream in Dynamics 365 Contact Center — Prerequisite: the chat channel is enabled and a workstream is planned. Design only; do not create the channel.
- `99.20.900.500.010.020` Set the representative display name on the chat widget in Dynamics 365 Contact Center — Prerequisite: an existing chat widget on a workstream. Design only; do not save.
- `99.20.900.500.010.030` Add the modern widget to an existing chat workstream in Dynamics 365 Contact Center — Prerequisite: a workstream whose Channel is Chat. Design only; do not save.

#### Collect feedback before a chat conversation starts in Dynamics 365 Contact Center (99.20.900.500.020)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-pre-chat-survey

A chat administrator configures pre-conversation questions when information from the customer is needed before service dialogue begins. In Dynamics 365 Contact Center, the chat channel experience includes a pre-conversation survey and question text. The administrator relates each question to a specific service or consent purpose. Collecting useful context should be balanced against the effort imposed before the customer reaches help. A consent question is different from an ordinary request for background information and needs appropriate wording. The survey setup includes a user-consent answer type and a choice about requiring a response. These setup choices should be reviewed with the owner of the business and privacy policy rather than used as a substitute for that policy. The outcome supports a more informed conversation start and an understood treatment of customers who cannot provide the requested information. Questions to ask include which answers change how service begins, who approves consent wording, and what happens when a customer cannot or will not answer before asking for help. Listen for indicators such as unnecessary questions delaying access to service, consent mixed with routine feedback, and information collected that no representative uses.

Test cases:

- `99.20.900.500.020.010` Add a survey question to the chat widget in Dynamics 365 Contact Center — Prerequisite: a chat workstream. Design only; do not save.
- `99.20.900.500.020.020` Add a user consent question in Dynamics 365 Contact Center — Design only; do not save. Up to 10 questions are allowed.

#### Present the pre-chat intro page and disclaimer in Dynamics 365 Contact Center (99.20.900.500.030)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget

A chat administrator prepares the introductory page when customers need a clear welcome before starting a modern chat. In Dynamics 365 Contact Center, the intro-page experience includes a greeting title and an optional legal disclaimer. The greeting should help customers understand the service they are entering. The disclaimer serves a different purpose and needs suitable business or legal ownership. The administrator considers the wording together so the opening experience is helpful without obscuring important conditions. An intro page should not be assumed to provide consent collection simply because it displays legal text. Unclear or outdated wording should be referred to its owner before publication. The outcome is an agreed starting message for the separate work of completing and validating the chat widget. Questions to ask include what customers need to understand before entering chat, who approves the legal wording, and how changes in service scope are reflected in the introductory message. Listen for indicators such as greetings promising unavailable help, legal text copied without review, and customers starting a conversation with mistaken expectations about the service.

Test cases:

- `99.20.900.500.030.010` Set the intro page greeting in Dynamics 365 Contact Center — The modern chat channel setup and its Intro page must be available, with greeting title and subtitle text prepared. Design only; do not save.
- `99.20.900.500.030.020` Set the legal disclaimer in Dynamics 365 Contact Center — The Intro page of the modern chat channel setup must be available, with disclaimer text prepared. Design only; do not save.

#### Detect visitor location to route and localize chat in Dynamics 365 Contact Center (99.20.900.500.040)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/geo-location-provider

A chat administrator configures customer location detection when geographic context is useful to the service experience. In Dynamics 365 Contact Center, location setup separates a geo-location provider from the widget behavior that uses it. Provider setup has its own credential and protected-access considerations. The chat channel's Behaviors settings identify the provider used for customer location detection. Browser consent is part of the customer context and should not be assumed merely because detection is configured. Location information should have a defined business purpose rather than be collected without an owner. An unavailable or declined location needs an agreed alternative for continuing service. The handoff is an understood location capability for the service and routing owners, not proof that location-based routing has been implemented. Questions to ask include which service decisions need geographic context, how customers are supported when location is unavailable, and who governs the use and retention of that information. Listen for indicators such as location collected but unused, uncertain consent handling, and service decisions that fail when the browser does not provide a location.

Test cases:

- `99.20.900.500.040.010` Create a geo location provider record in Dynamics 365 Contact Center — Prerequisites: a Bing Maps API key and permissions on secure columns. Design only; do not save.
- `99.20.900.500.040.020` Turn on customer location detection for a chat widget in Dynamics 365 Contact Center — An existing chat widget on a workstream and a geo location provider are required. Design only; do not save.

#### Send custom automated chat messages in Dynamics 365 Contact Center (99.20.900.500.050)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-automated-message

A chat administrator maintains automated messages when customers need consistent information at defined points in the conversation. In Dynamics 365 Contact Center, message setup distinguishes channel-level wording from a message on a particular channel instance. Localized text provides the wording for a shared channel message. An instance-specific message is associated with a trigger and can override the shared wording for that instance. The administrator considers whether the exception serves a real audience need or creates an unnecessary difference. Message wording should align with the service action that prompts it. Conflicting shared and local messages need review with the owner of the customer experience. The outcome is a clearer message arrangement for subsequent validation of the intended conversation events. Questions to ask include what customers need to understand at each event, who approves local departures from shared wording, and how translations are kept aligned when the common message changes. Listen for indicators such as old text surviving in one channel instance, different promises for the same service event, and automated wording with no accountable content owner.

Test cases:

- `99.20.900.500.050.010` Edit a channel-level automated message in Dynamics 365 Contact Center — An existing channel-level automated message is required; its scope covers all instances of that channel. Design only; do not save.
- `99.20.900.500.050.020` Add a custom message to a chat channel instance in Dynamics 365 Contact Center — An existing chat channel instance is required, with a message trigger and automated message text prepared. The custom message is specific to that instance rather than the channel-level message. Design only; do not save.

#### Tell waiting chat customers their position and wait time in Dynamics 365 Contact Center (99.20.900.500.060)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/average-wait-time
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/show-queue

A chat administrator configures waiting information when customers need a clearer understanding of their place in the service queue. In Dynamics 365 Contact Center, the chat Behaviors settings include customer wait-time information. The intended experience includes people ahead in the queue and average waiting time. Related automated-message wording gives context to the customer's position. The administrator considers how those messages fit the service promise and the likely changes in waiting demand. An average should not be treated as a guaranteed time for an individual customer. Unexpected or misleading waiting information needs follow-up with the queue and communication owners. The outcome is an agreed waiting-message setup for later review of the actual customer experience. Questions to ask include how customers use waiting estimates to decide what to do next, who investigates misleading figures, and what communication is needed when waits become unusually long. Listen for indicators such as customers treating an estimate as a promise, unexplained changes in queue position, and waiting messages that conflict with published service expectations.

Test cases:

- `99.20.900.500.060.010` Turn on position in queue and average wait time for chat in Dynamics 365 Contact Center — An existing chat workstream and its channel settings must be available for the queue position and average wait time options. Design only; do not save.
- `99.20.900.500.060.020` Review the queue position messages for chat in Dynamics 365 Contact Center — The automated messages Customer's position in queue and Customer is next in line must be available for review. Design only; do not save.

#### Apply the chat widget appearance and branding in Dynamics 365 Contact Center (99.20.900.500.070)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/embed-chat-widget-portal
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/develop-live-chat-widget

A chat administrator applies widget branding when the customer entry point needs to reflect the organization's service identity. In Dynamics 365 Contact Center, the modern widget options include brand color and chat-button icon. Header text, a widget icon, size, and representative display-name choices shape the conversation presentation. The classic widget has a separate title, subtitle, theme-color, and logo context. The administrator considers which widget experience is in use before carrying choices between designs. Branding should support recognition and usability rather than obscure the action customers need to take. Unclear asset ownership or inconsistent naming needs agreement with the service and brand owners. The outcome is a coherent presentation basis for website integration and customer-experience review. Questions to ask include how customers distinguish this service from other website help, who approves visual assets and representative naming, and how display choices are reviewed across different customer devices. Listen for indicators such as outdated logos, chat entry points that look unrelated to the organization, and widget sizing that obscures useful conversation content.

Test cases:

- `99.20.900.500.070.010` Apply the brand color and chat button icon in Dynamics 365 Contact Center — Prerequisite: a modern chat channel being created or edited; a custom icon must be a publicly hosted .png or .svg file. Design only; do not save.
- `99.20.900.500.070.020` Apply header text, logo, widget size and display name in Dynamics 365 Contact Center — Prerequisite: the modern widget setup is open. Design only; do not save.
- `99.20.900.500.070.030` Apply classic widget title, subtitle, theme color and logo in Dynamics 365 Contact Center — Prerequisite: a classic chat channel is used. Design only; do not save.

#### Restrict the chat widget to approved domains in Dynamics 365 Contact Center (99.20.900.500.080)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/embed-chat-widget-portal
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/set-up-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/develop-live-chat-widget

A chat administrator defines approved website domains when the widget should be associated with an agreed set of customer sites. In Dynamics 365 Contact Center, the widget setup includes a setting to show the widget only on provided domains. The administrator relates the intended domain list to the sites owned by the business. Modern and classic widget contexts need separate consideration when reviewing that setting. Domain restrictions should be distinguished from authenticating a customer or authorizing access to account information. A new customer portal or website move needs coordination with the owner of the domain configuration. Unclear site ownership or an unexpected embedding location should be resolved before the widget is relied on. The handoff supports controlled website placement and subsequent testing on approved and nonapproved locations. Questions to ask include which sites should offer this service, who approves new hosting domains, and how site migrations are coordinated without losing customer access to chat. Listen for indicators such as widgets appearing on unintended sites, legitimate portals omitted after a domain change, and domain configuration being mistaken for customer identity protection.

Test cases:

- `99.20.900.500.080.010` Enter the approved domain on the modern chat widget in Dynamics 365 Contact Center — Prerequisite: a modern chat widget being created or edited. Design only; do not save.
- `99.20.900.500.080.020` Review the approved domain setting on the classic chat widget in Dynamics 365 Contact Center — A classic chat channel must exist. Design only; do not save.

#### Embed the chat widget in the customer website in Dynamics 365 Contact Center (99.20.900.500.090)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/contact-center/implement/system-requirements-contact-center
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/embed-chat-widget-portal

A website or portal administrator embeds the chat widget when a configured service channel needs to become accessible from a customer site. In Dynamics 365 Contact Center, the channel experience provides the widget snippet for website integration. The website owner places it in the appropriate site content through the organization's deployment process. For a Power Pages site using the Portal Management experience, the Chat Widget Code content snippet provides the integration point. Portal content maintenance and ordinary website source maintenance are separate integration contexts. The administrator coordinates placement with the owner of the intended customer pages. A visible widget should still be reviewed for opening, sizing, keyboard use, and closing rather than treated as a complete conversation test. The outcome is an integrated entry point ready for customer-experience and service-continuity review. Questions to ask include where customers need help in the site journey, who owns deployment and rollback of widget changes, and how problems are separated between website integration and channel setup. Listen for indicators such as snippets copied into unmanaged pages, inconsistent widgets across the same site, and support teams unable to identify who deployed the current version.

Test cases:

- `99.20.900.500.090.010` Embed the chat widget code in a website in Dynamics 365 Contact Center — Prerequisite: a configured chat channel and access to the website HTML source. Design only; do not publish.
- `99.20.900.500.090.020` Embed the chat widget code in a Power Apps portal in Dynamics 365 Contact Center — Prerequisite: the copied widget snippet and access to the Portal Management app. Design only; do not save.
- `99.20.900.500.090.030` Verify the customer experience of the embedded chat widget in Dynamics 365 Contact Center — Prerequisite: the widget is embedded on a test page in a supported browser. Design only.

#### Enable voice and video calls on a chat widget in Dynamics 365 Contact Center (99.20.900.500.100)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/azure/communication-services/concepts/analytics/logs/voice-and-video-logs
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/develop-live-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/call-options-visual-engagement

A chat administrator enables voice and video options when the service model includes richer discussion during an existing chat. In Dynamics 365 Contact Center, the widget setup places this choice among User features. The administrator relates the option to the situations in which spoken or visual assistance benefits customers. Enabling the widget feature is separate from a representative starting a call. Browser permissions and the customer's ability to use audio or video also need an agreed support approach. Representatives need to understand when a richer interaction is appropriate rather than offer it automatically for every concern. Unclear privacy expectations or unsupported customer devices should be referred to the service owner before rollout. The outcome is a feature decision that informs representative guidance and subsequent call-experience validation. Questions to ask include which problems justify moving beyond text, how customers choose between audio and visual discussion, and what alternative is offered when their device cannot support the interaction. Listen for indicators such as video offered without a useful service purpose, customers blocked by permissions, and representatives confusing an enabled feature with a successfully connected call.

Test cases:

- `99.20.900.500.100.010` Turn on voice and video calls for a chat widget in Dynamics 365 Contact Center — An existing chat workstream and its chat widget settings are required. Design only; do not save.

#### Enable reconnection to a previous chat in Dynamics 365 Contact Center (99.20.900.500.110)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-reconnect-chat
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/persistent-chat

A chat administrator configures reconnection when customers should be able to return to a recent conversation after an interruption. In Dynamics 365 Contact Center, the Chat widget settings include Reconnect to previous chat and a time limit. A redirect destination provides a separate decision for reconnection after the permitted period has expired. The administrator considers how long returning to the earlier interaction remains useful for the service model. A reconnection promise should account for who can continue the work when the original representative is unavailable. Reconnection is distinct from an indefinite history of all previous conversations. An unclear timeout experience needs agreement with the service and website owners. The outcome is an understood return path for interrupted customers and a defined next destination when that path no longer applies. Questions to ask include what interruptions customers commonly experience, who owns a returning issue when the previous representative is unavailable, and how the timeout destination helps customers continue seeking service. Listen for indicators such as customers repeatedly starting over, redirect pages that provide no useful next action, and a time limit chosen without considering the typical interruption.

Test cases:

- `99.20.900.500.110.010` Turn on Reconnect to previous chat in Dynamics 365 Contact Center — An existing chat widget is required, with a reconnection time limit and Portal URL prepared. Design only; do not save.
- `99.20.900.500.110.020` Set the redirect URL for reconnection timeouts in Dynamics 365 Contact Center — An existing chat widget is required; a Redirect URL is optional for the reconnection timeout setup. Design only; do not save.

#### Configure a persistent chat workstream in Dynamics 365 Contact Center (99.20.900.500.120)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/configure-reconnect-chat
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/notification-templates
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/persistent-chat

A chat administrator configures persistent conversations when customers need to continue the same service discussion across sessions. In Dynamics 365 Contact Center, the workstream setup distinguishes making chats persistent from retaining the same representative for the whole conversation. Authentication setup needs to be considered alongside conversation persistence. The administrator relates continuity choices to the customer's expected pattern of returning to service. Representative availability and ownership need consideration before continuity is treated as a guaranteed personal assignment. Returning-conversation notifications provide a separate part of the representative experience. Unclear reassignment responsibility or inconsistent authentication arrangements need resolution before the service model is relied on. The outcome is an agreed persistence and notification approach for subsequent customer and representative testing. Questions to ask include how customers resume unresolved discussions, who takes responsibility when the original representative is absent, and how returning work is distinguished from a new service request. Listen for indicators such as long-running issues fragmented into new chats, returning messages unnoticed by representatives, and customers expecting personal continuity that the staffing model cannot support.

Test cases:

- `99.20.900.500.120.010` Review persistent chat workstream settings in Dynamics 365 Contact Center — Prerequisite: chat authentication settings are configured. Design only; do not save.
- `99.20.900.500.120.020` Review the returning conversation notification in Dynamics 365 Contact Center — Prerequisite: a notification template based on Chat - incoming authenticated - default exists or is planned. Design only; do not save.

#### Show previous conversations to persistent chat customers in Dynamics 365 Contact Center (99.20.900.500.130)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/create-workstreams
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/notification-templates
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/persistent-chat

A chat administrator configures previous-conversation visibility when returning customers should be able to review earlier messages. In Dynamics 365 Contact Center, the persistent chat channel settings include Show previous conversations and History duration in months. The administrator considers how much history is useful for continuing the customer's issue. Customer-visible history is a different decision from how long the organization retains records internally. The intended audience and identity context need consideration before earlier messages are shown. A history period that is too short may leave customers unable to find the discussion they need. A period that exposes unnecessary earlier detail needs review with the service and privacy owners. The outcome is an agreed customer-history window for later validation of the persistent chat experience. Questions to ask include which earlier messages customers need to continue service, who approves the visible history period, and how shared or changed customer access is handled. Listen for indicators such as customers unable to find earlier commitments, visible history confused with legal retention, and no owner for deciding which past conversations should remain accessible.

Test cases:

- `99.20.900.500.130.010` Review the previous conversations setting in Dynamics 365 Contact Center — Prerequisite: the chat channel is enabled for persistent chat. Design only; do not save.

### Embed chat in the customer mobile app in Dynamics 365 Contact Center (99.20.900.900)

- Work item type: Scenario
- Type: Setup
- Status: 10 - New
- Module: Operations
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/render-live-chat-widget-mobile

In Dynamics 365 Contact Center, application and channel owners embed the chat experience in the customer mobile application. They consider the relationship between the entry point, available context and service ownership without assuming recognition establishes authentication. The outcome is maintained communication infrastructure with understandable administrative boundaries.

#### Embed chat in the customer mobile app in Dynamics 365 Contact Center (99.20.900.900.010)

- Work item type: System process
- Type: Transactional
- Status: 10 - New
- Products: Contact Center
- Functional area: Functional areas > Customer experience > Contact center
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/add-chat-widget
https://learn.microsoft.com/en-us/dynamics365/customer-service/administer/embed-chat-widget-portal
https://learn.microsoft.com/en-us/dynamics365/customer-service/develop/render-live-chat-widget-mobile

A mobile service owner coordinates chat integration when customers need help inside an Android or iOS application. Dynamics 365 Contact Center messaging SDKs provide the application-integration approach. A contact center administrator prepares the chat channel and push-notification arrangement, while a developer owns application integration. Push-notification preparation involves a chat workstream and an Azure Notification Hub. Authenticated persistent chat is the recommended integration approach for continuity across customer sessions. A mobile WebView is a separate fallback that needs consideration of its reduced performance and feature coverage. Missing push support or uncertain application ownership should be resolved before the mobile service is treated as complete. The outcome is a coordinated channel-and-application integration plan for validating customer continuity and notification behavior. Questions to ask include how customers continue a discussion after leaving the app, who supports notification failures across application and channel teams, and which user needs make a WebView fallback unacceptable. Listen for indicators such as messages missed while the app is closed, SDK and channel changes released independently, and fallback choices made without understanding lost features.

Test cases:

- `99.20.900.900.010.010` Prepare a chat channel with push notifications for a mobile app in Dynamics 365 Contact Center — Prerequisite: an Azure Notification Hub and a chat workstream. Design only; do not save.
- `99.20.900.900.010.020` Integrate the Contact Center messaging SDKs in a mobile app in Dynamics 365 Contact Center — An Android or iOS app project is required. Authenticated, persistent chat is recommended for the SDKs. The out-of-the-box interface is styled in code rather than in the admin center.
- `99.20.900.900.010.030` Render the chat widget in a mobile WebView in Dynamics 365 Contact Center — Prerequisite: the SDKs do not meet requirements; WebView has reduced performance and missing features. Design only.
