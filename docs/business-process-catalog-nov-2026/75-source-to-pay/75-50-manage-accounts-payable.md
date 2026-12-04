# Manage accounts payable (75.50.000.000)

End-to-end process: **Source to pay** (75.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Finance; Project Operations; Supply Chain Management; Microsoft Copilot Studio
- APQC: 9.6 Process accounts payable and expense reimbursements
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/procure-to-pay-process-vendor-invoices-overview

A vendor invoice is generated upon receiving products or services as per a purchase order. It consists of a header and item or service lines, marking the last step in the purchase process. Some invoices may not correspond to purchase orders, like ongoing service bills. There are various methods to enter vendor invoices, including, vendor invoice approval journal, vendor invoice journal for non-purchase order invoices, and using the vendor invoice pool for expense accrual.

Additionally, you can create vendor invoices based on confirmed purchase orders using the Open vendor invoices and Pending vendor invoices pages.

The vendor invoices business process area should be defined and incorporated into the overall implementation. This phase typically occurs at the beginning of a project's lifecycle and involves establishing project goals, defining project scope, and developing a detailed project plan. The setup and configuration of your products and base pricing along with the general procurement process should be in place before the vendor invoice process.


## Process supplier invoices (75.50.020.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Finance; Microsoft Copilot Studio
- APQC: 9.6.1.3 Audit invoices and key data in AP system
- Functional area: Business process catalog > Source to pay

### Record supplier invoices in Dynamics 365 Finance (75.50.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal; Accounts payable > Invoices > Pending vendor invoices; Accounts payable > Invoices > Vendor invoice excl; Accounts payable > Periodic tasks > Invoice automation; Data management workspace; Production control > Subcontracted services
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6899v0

Record vendor invoices by using the approval journal

#### Record supplier invoices using approval journal (75.50.020.100.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal
- Alt. sequence: 75.40.050.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Invoices > Invoice journal; Enter invoices in the approval journal for review; Click Save.

Test cases:

- `75.50.020.100.100.100` Create invoice in approval journal — From the main menu, navigate to Accounts payable > Invoices > Invoice journal; Add vendor, invoice number, amount, and dimensions; Click Save.
- `75.50.020.100.100.200` Post invoice from approval journal — From the main menu, navigate to Accounts payable > Invoices > Invoice journal; Validate and post invoice after approval; Click Save.

#### Record supplier invoices using pending vendor invoice page (75.50.020.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Pending vendor invoices
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Invoices > Pending vendor invoices; Enter invoices for matching and posting; Click Save.

Test cases:

- `75.50.020.100.175.100` Create pending vendor invoice — From the main menu, navigate to Accounts payable > Invoices > Pending vendor invoices; Enter invoice details and attach PO reference; Click Save.
- `75.50.020.100.175.125` Add LATAM information to a pending vendor invoice — Enter LATAM-specific information when posting purchase invoices in Dynamics 365 Finance
- `75.50.020.100.175.150` Define document references using a source voucher — Enter LATAM-specific information when posting purchase invoices in Dynamics 365 Finance
- `75.50.020.100.175.200` Post pending vendor invoice — From the main menu, navigate to Accounts payable > Invoices > Pending vendor invoices; Validate and post invoice after review; Click Save.

#### Record supplier invoices using vendor invoice journal (75.50.020.100.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Invoices > Invoice journal; Use vendor invoice journal for nonâ€‘PO invoices; Click Save.

Test cases:

- `75.50.020.100.250.100` Create vendor invoice journal entry — From the main menu, navigate to Accounts payable > Invoices > Invoice journal; Enter vendor, invoice number, and amount; Click Save.
- `75.50.020.100.250.125` Add LATAM information to a vendor invoice journal — Enter LATAM-specific information when posting purchase invoices in Dynamics 365 Finance
- `75.50.020.100.250.150` Define document references using a source voucher — Enter LATAM-specific information when posting purchase invoices in Dynamics 365 Finance
- `75.50.020.100.250.200` Post vendor invoice journal — From the main menu, navigate to Accounts payable > Invoices > Invoice journal; Validate and post invoice; Click Save.

#### Record supplier invoices using vendor invoice excl. posting page (75.50.020.100.325)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Vendor invoice excl
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Invoices > Vendor invoice excl. posting; Enter invoices without posting immediately; Click Save.

Test cases:

- `75.50.020.100.325.100` Create invoice excl. posting — From the main menu, navigate to Accounts payable > Invoices > Vendor invoice excl. posting; Enter invoice details for later posting; Click Save.

#### Record subcontracted service invoices (75.50.020.100.375)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Subcontracted services
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Production control > Subcontracted services; Enter invoices linked to subcontracted production orders; Click Save.

Test cases:

- `75.50.020.100.375.100` Record subcontracted service invoice — From the main menu, navigate to Production control > Subcontracted services; Match invoice to subcontracted PO and post; Click Save.

#### Automatically process supplier invoices (75.50.020.100.425)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Periodic tasks > Invoice automation
- Alt. sequence: 75.40.070.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview

From the main menu, navigate to Accounts payable > Periodic tasks > Invoice automation; Enable and run autoâ€‘processing for invoices; Click Save.

Test cases:

- `75.50.020.100.425.100` Enable invoice automation — From the main menu, navigate to Accounts payable > Periodic tasks > Invoice automation; Configure automation rules for invoice posting; Click Save.
- `75.50.020.100.425.200` Run invoice automation — From the main menu, navigate to Accounts payable > Periodic tasks > Invoice automation; Execute automation and review processed invoices; Click Save.

#### Import supplier invoices from third-party (75.50.020.100.500)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Pending vendor invoices; Data management workspace
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/data-import-export-job

From the main menu, navigate to Data management workspace; Import invoices using Data Management; Click Save.

Test cases:

- `75.50.020.100.500.100` Import invoice using data entity — From the main menu, navigate to Data management workspace; Use Vendor invoice header/line entities to import; Click Save.
- `75.50.020.100.500.200` Validate imported invoice — From the main menu, navigate to Accounts payable > Invoices > Pending vendor invoices; Confirm imported invoice appears in Pending vendor invoices.

### Process supplier invoices using ExFlow AP in Dynamics 365 Finance (75.50.020.101)

- Work item type: Scenario
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This scenario includes a Marketplace solution

#### Automate invoice register journals for PO invoices using the ExFlow AP in Dynamics 365 Finance (75.50.020.101.100)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process includes a Marketplace solution

#### Automate invoice register journals for NON-PO invoices using the ExFlow AP in Dynamics 365 Finance (75.50.020.101.101)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process includes a Marketplace solution

#### Automate invoice journal using the ExFlow AP in Dynamics 365 Finance (75.50.020.101.102)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process includes a Marketplace solution.

#### Automate pending vendor invoice the ExFlow AP in Dynamics 365 Finance (75.50.020.101.103)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process covers how to automate pending vendor invoice the ExFlow AP in Dynamics 365 Finance as part of the Process supplier invoices using ExFlow AP in Dynamics 365 Finance scenario in Finance. It groups the related fields and actions a user completes for this task.

#### Import supplier einvoices using ExFlow AP from a peppol network in Dynamics 365 Finance (75.50.020.101.104)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process covers how to import supplier einvoices using ExFlow AP from a peppol network in Dynamics 365 Finance as part of the Process supplier invoices using ExFlow AP in Dynamics 365 Finance scenario in Finance. It groups the related fields and actions a user completes for this task.

#### Import supplier einvoices using ExFlow AP from a local peppol network in Dynamics 365 Finance (75.50.020.101.105)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process covers how to import supplier einvoices using ExFlow AP from a local peppol network in Dynamics 365 Finance as part of the Process supplier invoices using ExFlow AP in Dynamics 365 Finance scenario in Finance. It groups the related fields and actions a user completes for this task.

#### Import supplier einvoices using ExFlow AP from an omni network in Dynamics 365 Finance (75.50.020.101.106)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process covers how to import supplier einvoices using ExFlow AP from an omni network in Dynamics 365 Finance as part of the Process supplier invoices using ExFlow AP in Dynamics 365 Finance scenario in Finance. It groups the related fields and actions a user completes for this task.

#### Import supplier einvoices using ExFlow AP via OCR in Dynamics 365 Finance (75.50.020.101.107)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process covers how to import supplier einvoices using ExFlow AP via OCR in Dynamics 365 Finance as part of the Process supplier invoices using ExFlow AP in Dynamics 365 Finance scenario in Finance. It groups the related fields and actions a user completes for this task.

#### Import supplier einvoices using ExFlow AP as XML in Dynamics 365 Finance (75.50.020.101.108)

- Work item type: System process
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- ISV solution: ExFlow AP (SignUp Software)
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://marketplace.microsoft.com/en-us/product/signup-software-ab.exflowap?tab=Overview

This system process covers how to import supplier einvoices using ExFlow AP as XML in Dynamics 365 Finance as part of the Process supplier invoices using ExFlow AP in Dynamics 365 Finance scenario in Finance. It groups the related fields and actions a user completes for this task.

### Record supplier invoices by using the Pending vendor invoice page in Dynamics 365 Finance (75.50.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Record vendor invoices by using the Pending vendor invoice page

### Perform invoice matching in Dynamics 365 Finance (75.50.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6901v0

Record vendor invoices and perform three-way invoice matching

#### Perform two-way invoice matching (75.50.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching

From the main menu, navigate to Accounts payable > Invoices; Validate invoice against PO header; Click Save.

Test cases:

- `75.50.020.300.100.100` Match invoice to PO header — From the main menu, navigate to Accounts payable > Invoices; Confirm vendor, amount, and currency match; Click Save.
- `75.50.020.300.100.200` Fail two-way match due to price variance — From the main menu, navigate to Accounts payable > Invoices; Enter invoice with price outside tolerance; verify error/warning.
- `75.50.020.300.100.300` Fail two-way match due to missing PO reference — From the main menu, navigate to Accounts payable > Invoices; Submit invoice without PO number; confirm system blocks posting.

#### Perform three-way invoice matching (75.50.020.300.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching

From the main menu, navigate to Accounts payable > Invoices; Validate invoice against PO and product receipt; Click Save.

Test cases:

- `75.50.020.300.200.100` Match invoice to PO and receipt — From the main menu, navigate to Accounts payable > Invoices; Confirm quantity and price match across all documents; Click Save.
- `75.50.020.300.200.200` Fail three-way match due to quantity mismatch — From the main menu, navigate to Accounts payable > Invoices; Enter invoice with higher quantity than receipt; verify error.
- `75.50.020.300.200.300` Fail three-way match due to missing product receipt — From the main menu, navigate to Accounts payable > Invoices; Post invoice before receipt exists; confirm system blocks posting.
- `75.50.020.300.200.400` Fail three-way match due to price variance — From the main menu, navigate to Accounts payable > Invoices; Enter invoice price outside tolerance; verify error/warning.
- `75.50.020.300.200.500` Validate tolerance override — From the main menu, navigate to Accounts payable > Invoices; Apply override for price variance and confirm posting after approval.

### Record supplier invoices and perform three-way invoice matching in Dynamics 365 Business Central (75.50.020.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6902v0

Record vendor invoices and perform three-way invoice matching

### Record supplier invoices by and perform two-way invoice matching in Dynamics 365 Finance (75.50.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Record vendor invoices by using the perform two-way invoice matching

### Record supplier invoices by and perform two-way invoice matching in Dynamics 365 Business Central (75.50.020.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6904v0

Record supplier invoices by and perform two-way invoice matching in Dynamics 365 Business Central. This scenario describes how to record supplier invoices by and perform two-way invoice matching in Dynamics 365 Business Central using Business Central.

### Process supplier invoices for subcontracted services in Dynamics 365 Finance (75.50.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Process invoice for subcontracted services

### Automatically process supplier invoices in Dynamics 365 Finance (75.50.020.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Record vendor invoices by using the automated invoice process with OCR

### Record vendor invoices by using the automated invoice process with OCR in Dynamics 365 Business Central (75.50.020.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6907v0

Process to efficiently process invoices. Record vendor invoices by using the automated invoice process with OCR in Dynamics 365 Business Central. This scenario describes how to record vendor invoices by using the automated invoice process with OCR in Dynamics 365 Business Central using Business Central.

### Import supplier invoices from a third-party solution in Dynamics 365 Finance (75.50.020.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Import vendor invoices from a third-party solution

### Record supplier invoices by using the Vendor invoice excl. posting page in Dynamics 365 Finance (75.50.020.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Record vendor invoices by using the Vendor invoice excl. posting page

### Record supplier invoices by using the Vendor invoice journal page in Dynamics 365 Finance (75.50.020.900)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Record vendor invoices by using the Vendor invoice journal page

### Record vendor invoices by using the Vendor invoice journal page in Dynamics 365 Business Central (75.50.020.901)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6911v0

Enter all the details as needed for the invoice on the journal

### Capture and draft vendor invoices using Payables Agent in Dynamics 365 Business Central (75.50.020.911)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/business-central/payables-agent

Accounts payable teams use the Payables Agent in Dynamics 365 Business Central to monitor a mailbox for incoming vendor invoices, analyze their content, and prepare draft purchase invoices with vendor and line matching. A supervisor reviews each draft and any exceptions before the invoice continues to approval and posting.

### Resolve supplier invoice exceptions with a Copilot Studio agent (75.50.020.921)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio
https://adoption.microsoft.com/scenario-library/finance/

Finance teams build an agent in Copilot Studio that investigates supplier invoice exceptions such as price or quantity mismatches. The agent gathers the related purchase order, receipt, and vendor details and suggests a resolution that an accounts payable specialist approves before the invoice is released for payment.

## Dispute invoices (75.50.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- APQC: 9.6.1.3 Audit invoices and key data in AP system
- Functional area: Business process catalog > Source to pay

Invoice dispute management in Dynamics 365 finance and operations apps allows users to flag, track, and resolve discrepancies between supplier invoices and purchase orders or receipts. The system supports workflow-driven dispute resolution, enabling AP teams to communicate with vendors, document issues, and manage dispute statuses. Disputes can be categorized (e.g., pricing, quantity, terms), and resolution steps are logged for audit purposes. Integration with vendor collaboration portals facilitates direct communication and document exchange, while configurable notifications and escalations ensure timely resolution.

### Manage invoice disputes in Dynamics 365 Supply Chain Management (75.50.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Invoice journal
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6924v0

Dispute charges for services. Manage invoice disputes in Dynamics 365 Supply Chain Management. This scenario describes how to manage invoice disputes in Dynamics 365 Supply Chain Management using Supply Chain Management.

#### Dispute invoice charges (75.50.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Invoice journal
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/invoice-disputes

From the main menu, navigate to Procurement and sourcing > Invoice journal; Initiate dispute for incorrect charges; Click Save.

Test cases:

- `75.50.070.100.100.100` Dispute service charges — From the main menu, navigate to Procurement and sourcing > Invoice journal; Flag incorrect service charges and add reason; Click Save.
- `75.50.070.100.100.200` Dispute freight charges — From the main menu, navigate to Procurement and sourcing > Invoice journal; Dispute freight/handling costs and notify vendor; Click Save.

### Dispute freight and handling in Dynamics 365 Supply Chain Management (75.50.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Dispute freight and handling charges. Dispute freight and handling in Dynamics 365 Supply Chain Management. This scenario describes how to dispute freight and handling in Dynamics 365 Supply Chain Management using Supply Chain Management.

## Receive supplier credits (75.50.080.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Supply Chain Management
- APQC: 9.6.1.3 Audit invoices and key data in AP system
- Functional area: Business process catalog > Source to pay

### Manage supplier credits in Dynamics 365 Supply Chain Management (75.50.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Debit notes; Procurement and sourcing > Purchase orders > Returns
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6936v0

Create a debit note for a refund. Manage supplier credits in Dynamics 365 Supply Chain Management. This scenario describes how to manage supplier credits in Dynamics 365 Supply Chain Management using Supply Chain Management.

#### Create debit note for refund (75.50.080.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Debit notes
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order

From the main menu, navigate to Procurement and sourcing > Debit notes; Issue a debit note to request a refund from a vendor; Click Save.

Test cases:

- `75.50.080.100.100.100` Create debit note — From the main menu, navigate to Procurement and sourcing > Debit notes; Enter vendor, amount, and reason code for refund; Click Save.
- `75.50.080.100.100.200` Post debit note — From the main menu, navigate to Procurement and sourcing > Debit notes; Validate and post debit note to ledger; Click Save.

#### Create return purchase order (75.50.080.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > Returns
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/supply-chain/procurement/tasks/create-purchase-return-order

From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Create a return purchase order; Click Save.

Test cases:

- `75.50.080.100.175.100` Create return purchase order — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Create a PO with negative quantity lines; Click Save.
- `75.50.080.100.175.200` Add lines to return purchase order — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Add lines to the return PO as needed; Click Save.
- `75.50.080.100.175.225` Add LATAM information to a pending vendor invoice — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Post credit note for the return PO; Click Save.
- `75.50.080.100.175.250` Define document references using a source voucher — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Post credit note for the return PO; Click Save.
- `75.50.080.100.175.300` Post credit note for return purchase order — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Post credit note for the return PO; Click Save.

#### Record supplier return using vendor invoice journal (75.50.080.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Purchase orders > Returns
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-purchase-invoice-posting

From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Post credit note for the return PO; Click Save.

Test cases:

- `75.50.080.100.200.100` Add LATAM information to a vendor return invoice journal — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Post credit note for the return PO; Click Save.
- `75.50.080.100.200.200` Define document references using a source voucher — From the main menu, navigate to Procurement and sourcing > Purchase orders > Returns; Post credit note for the return PO; Click Save.

### Create a Credit Memo for a refund in Dynamics 365 Business Central (75.50.080.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6937v0

Create a debit note for a refund. Create a Credit Memo for a refund in Dynamics 365 Business Central. This scenario describes how to create a Credit Memo for a refund in Dynamics 365 Business Central using Business Central.

### Manage supplier chargebacks in Dynamics 365 Supply Chain Management (75.50.080.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Chargebacks; Procurement and sourcing > Chargebacks > Approval; Procurement and sourcing > Chargebacks > Generate debit notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6938v0

Create vendor chargeback for policy violations

#### Create vendor chargeback for policy violation (75.50.080.200.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Chargebacks
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

From the main menu, navigate to Procurement and sourcing > Chargebacks; Initiate a chargeback for vendor nonâ€‘compliance or policy breach; Click Save.

Test cases:

- `75.50.080.200.100.100` Create vendor chargeback — From the main menu, navigate to Procurement and sourcing > Chargebacks; Enter vendor, violation type, and chargeback amount; Click Save.
- `75.50.080.200.100.200` Attach supporting documentation — From the main menu, navigate to Procurement and sourcing > Chargebacks; Upload evidence for the chargeback claim; Click Save.

#### Generate debit notes for vendor chargebacks (75.50.080.200.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Chargebacks > Generate debit notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

From the main menu, navigate to Procurement and sourcing > Chargebacks > Generate debit notes; Convert approved chargebacks into debit notes for posting; Click Save.

Test cases:

- `75.50.080.200.175.100` Generate debit note from chargeback — From the main menu, navigate to Procurement and sourcing > Chargebacks > Generate debit notes; Run process to create debit note linked to chargeback; Click Save.

#### Review and approve vendor chargebacks (75.50.080.200.225)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Chargebacks > Approval
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

From the main menu, navigate to Procurement and sourcing > Chargebacks > Approval; Approve or reject chargebacks before posting; Click Save.

Test cases:

- `75.50.080.200.225.100` Approve vendor chargeback — From the main menu, navigate to Procurement and sourcing > Chargebacks > Approval; Approve chargeback and confirm status changes to Approved; Click Save.
- `75.50.080.200.225.200` Reject vendor chargeback — From the main menu, navigate to Procurement and sourcing > Chargebacks > Approval; Reject chargeback and record reason for audit; Click Save.

### Generate debit notes for vendor chargebacks in Dynamics 365 Supply Chain Management (75.50.080.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.50.080.200
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Generate debit notes for vendor chargebacks

### Generate Credit Memos for vendor chargebacks in Dynamics 365 Business Central (75.50.080.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6940v0

Generate debit notes for vendor chargebacks

### Review and approve vendor chargebacks in Dynamics 365 Supply Chain Management (75.50.080.400)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.50.080.200
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Review and approve vendor chargebacks. Review and approve vendor chargebacks in Dynamics 365 Supply Chain Management. This scenario describes how to review and approve vendor chargebacks in Dynamics 365 Supply Chain Management using Supply Chain Management.

### Review and approve vendor Credit Memos in Dynamics 365 Business Central (75.50.080.401)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6942v0

Review and approve vendor chargebacks. Review and approve vendor Credit Memos in Dynamics 365 Business Central. This scenario describes how to review and approve vendor Credit Memos in Dynamics 365 Business Central using Business Central.

## Issue and settle supplier payments (75.50.090.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.6.1.8 Process payments
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-issue-and-settle-vendor-payments-overview

Issuing and settling supplier payments in Dynamics 365 finance and operations apps encompasses payment proposal generation, approval, and execution via checks, ACH, wire, or other methods. The system supports payment batching, positive pay file generation, bank integration, and payment status tracking. Approval workflows ensure segregation of duties, and payment runs can be scheduled or triggered on demand. The platform provides audit trails, exception handling (e.g., failed ACH), and supports recurring and one-time payments.

### Manage supplier prepayments in Dynamics 365 Finance (75.50.090.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal; Procurement and sourcing > Purchase orders
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6954v0

This scenario enables organizations to record and process advance payments to vendors before goods or services are received. Using the payment journal in Dynamics 365 Finance, users can create a prepayment transaction linked to a vendor account, ensuring that the payment is tracked and reconciled against future invoices. The process supports compliance, auditability, and accurate cash management by associating prepayments with purchase orders or contracts, and by enabling settlement against subsequent vendor invoices.

#### Create vendor prepayment using payment journal (75.50.090.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments

From the main menu, navigate to Accounts payable > Payments > Payment journal; Record a prepayment directly in a vendor payment journal; Click Save.

Test cases:

- `75.50.090.100.100.100` Create prepayment journal entry — From the main menu, navigate to Accounts payable > Payments > Payment journal; Enter vendor, amount, and prepayment type in payment journal; Click Save.
- `75.50.090.100.100.200` Post prepayment journal — From the main menu, navigate to Accounts payable > Payments > Payment journal; Validate and post the prepayment journal entry; Click Save.

#### Create vendor prepayment from purchase order (75.50.090.100.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Purchase orders
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/prepayments-invoices-vs-prepayments

From the main menu, navigate to Procurement and sourcing > Purchase orders; Generate a prepayment invoice linked to a PO; Click Save.

Test cases:

- `75.50.090.100.175.100` Create prepayment invoice from PO — From the main menu, navigate to Procurement and sourcing > Purchase orders; Add prepayment details on PO and confirm invoice creation; Click Save.
- `75.50.090.100.175.200` Post prepayment invoice — From the main menu, navigate to Procurement and sourcing > Purchase orders; Post the prepayment invoice and verify vendor balance; Click Save.

### Create a prepayment on a purchase order in Dynamics 365 Supply Chain Management (75.50.090.110)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Alt. sequence: 75.50.090.100
- Functional area: Functional areas > Operations > Procurement > Procurement

This scenario allows users to specify prepayment requirements directly on purchase orders. The system calculates prepayment amounts based on PO terms and generates payment requests, ensuring that prepayments are linked to specific procurement transactions. This supports supplier relationships, enables compliance with contractual obligations, and automates the matching of prepayments to received goods/services.

### Create a prepayment on a purchase order in Dynamics 365 Business Central (75.50.090.111)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Operations > Procurement > Procurement
- References: d6689987c6956v0

Create a prepayment on a purchase order in Dynamics 365 Business Central. This scenario describes how to create a prepayment on a purchase order in Dynamics 365 Business Central using Business Central.

### Manage project retainers in Dynamics 365 Project Operations (75.50.090.120)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Retainers
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6957v0

Organizations can establish retainers for projects, ensuring that funds are set aside for future payments to vendors or subcontractors. Retainers are managed within Project Operations, linked to project contracts, and can be drawn down as work progresses. This supports project cash flow management, compliance with contractual terms, and accurate financial reporting.

#### Create project retainer (75.50.090.120.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Project Operations
- Menu path: Project management and accounting > Retainers
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/project-operations/pro/sales/set-up-advances-retainer-based-contracts-sales

From the main menu, navigate to Project management and accounting > Retainers; Record retainer for project vendor; Click Save.

Test cases:

- `75.50.090.120.100.100` Create retainer — From the main menu, navigate to Project management and accounting > Retainers; Enter project ID, vendor, and amount; Click Save.

### Manage supplier payments in Dynamics 365 Finance (75.50.090.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal; Accounts payable > Payments > Vendor payment journal
- Menu item: $mi=LedgerJournalTable5; &mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word-suppress-controls; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-configuration-word-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-reports-openxml-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-electronic-payments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/default-offset-accounts-vendor-invoice-journals; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-into-ap-system-approval-journal; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-invoice-journal; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/customer-inv-account; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/set-up-and-process-bridged-payments; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/deposit-customer-payments; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/customer-payment-overview; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/letter-guarantee-transaction; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/register-post-postdated-check-vendor; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/settle-postdated-check-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/settle-postdated-check-vendor; https://learn.microsoft.com/dynamics365/finance/finance-insights/external-data-in-cash-flow; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/calculate-fixed-asset-depreciation-legal-entities; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/create-depreciation-proposal; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/dispose-fixed-asset-free-text-invoice; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/propose-fixed-asset-acquisitions; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/split-fixed-asset; https://learn.microsoft.com/dynamics365/finance/general-ledger/dual-currency; https://learn.microsoft.com/dynamics365/finance/general-ledger/general-journal-processing; https://learn.microsoft.com/dynamics365/finance/general-ledger/open-lines-excel-journals-documents; https://learn.microsoft.com/dynamics365/finance/general-ledger/reverse-journal-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/subledger-transfer; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/calculate-adjust-sales-tax-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-journal-entry-template; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-ledger-accrual-transactions; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-validate-journals; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/post-periodic-journals; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/process-ledger-allocation-journal; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/view-related-intercompany-voucher-journal; https://learn.microsoft.com/dynamics365/finance/localizations/australia/add-bas-report-boxes; https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-general-journal; https://learn.microsoft.com/dynamics365/finance/localizations/estonia/ee-00015-payment-reference-generation-tool; https://learn.microsoft.com/dynamics365/finance/localizations/europe/create-export-vendor-payments-iso20022-payment-format; https://learn.microsoft.com/dynamics365/finance/localizations/europe/create-payments-customers-who-have-direct-debit-mandates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-create-post-periodic-journals; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-approve-post-draw-bill-exchange; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-post-protest-draw-bill-exchange-journal; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-post-re-draw-bill-exchange-journal; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-electronic-ledger-accounting-statements; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/set-up-mandatory-payment-references; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/update-vendor-invoice-declarations-report; https://learn.microsoft.com/dynamics365/finance/localizations/japan/acquire-fixed-asset-asset-retirement-obligations; https://learn.microsoft.com/dynamics365/finance/localizations/japan/acquire-fixed-asset-claim-government-grant-subsidy; https://learn.microsoft.com/dynamics365/finance/localizations/japan/adjustment-asset-retirement-obligation-estimate; https://learn.microsoft.com/dynamics365/finance/localizations/japan/create-accelerated-depreciation-document-enter-usage-data; https://learn.microsoft.com/dynamics365/finance/localizations/japan/define-asset-idle-period-validate-depreciation-process; https://learn.microsoft.com/dynamics365/finance/localizations/japan/depreciate-accrue-interest-expense; https://learn.microsoft.com/dynamics365/finance/localizations/japan/depreciation-fixed-assets-reduction-entry-posted; https://learn.microsoft.com/dynamics365/finance/localizations/japan/dispose-fixed-asset-reduction-entry; https://learn.microsoft.com/dynamics365/finance/localizations/japan/eft-payment-file-jba-format; https://learn.microsoft.com/dynamics365/finance/localizations/japan/import-customer-payment-jba-file-format; https://learn.microsoft.com/dynamics365/finance/localizations/japan/inquiries-payment-fee-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/jp-00005-input-journal-t-account-form-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/jp-00027-form-26-depreciable-tax-declaration; https://learn.microsoft.com/dynamics365/finance/localizations/japan/periodic-settlement-over-under-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/post-payment-fee; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-additional-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-accelerated-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-impairment-amount-batch; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-impairment-amount-cash-generating-unit; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-impairment-amount-fixed-asset-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-special-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-payment-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-payment-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/use-assemble-list-fixed-asset; https://learn.microsoft.com/dynamics365/finance/localizations/japan/use-disassemble-list-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-fixed-asset-disposal-functionality-extension; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-fixed-asset-acquisition; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-fixed-asset-currency-revaluation; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-ledger-transactions-preview; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management

Manual supplier payments are processed through the vendor payment journal, allowing users to select invoices for payment, specify payment methods, and generate payment files for bank transmission. The process supports checks, ACH, wires, and other payment types, with audit trails and approval workflows.

#### Pay suppliers manually using vendor payment journal (75.50.090.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview

From the main menu, navigate to Accounts payable > Payments > Payment journal; Create and post manual vendor payments; Click Save.

Test cases:

- `75.50.090.200.100.100` Create manual vendor payment — From the main menu, navigate to Accounts payable > Payments > Payment journal; Enter vendor, amount, and method of payment in payment journal; Click Save.
- `75.50.090.200.100.200` Post manual vendor payment — From the main menu, navigate to Accounts payable > Payments > Payment journal; Validate and post the payment journal; Click Save.

#### Pay suppliers manually using LATAM vendor payment journal (75.50.090.200.125)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Vendor payment journal
- Menu item: &mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-latam-in-vendor-payment; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/er-design-configuration-word-suppress-controls; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-configuration-word-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-design-reports-openxml-2016-11; https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/analytics/tasks/er-electronic-payments; https://learn.microsoft.com/dynamics365/finance/accounts-payable/default-offset-accounts-vendor-invoice-journals; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/key-invoice-data-into-ap-system-approval-journal; https://learn.microsoft.com/dynamics365/finance/accounts-payable/tasks/record-vendor-invoice-invoice-journal; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/customer-inv-account; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/set-up-and-process-bridged-payments; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-write-off-journal-customer; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/deposit-customer-payments; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/customer-payment-overview; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/export-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/import-letter-credit; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/letter-guarantee-transaction; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/register-post-postdated-check-vendor; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/settle-postdated-check-customer; https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/settle-postdated-check-vendor; https://learn.microsoft.com/dynamics365/finance/finance-insights/external-data-in-cash-flow; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/calculate-fixed-asset-depreciation-legal-entities; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/create-depreciation-proposal; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/dispose-fixed-asset-free-text-invoice; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/propose-fixed-asset-acquisitions; https://learn.microsoft.com/dynamics365/finance/fixed-assets/tasks/split-fixed-asset; https://learn.microsoft.com/dynamics365/finance/general-ledger/dual-currency; https://learn.microsoft.com/dynamics365/finance/general-ledger/general-journal-processing; https://learn.microsoft.com/dynamics365/finance/general-ledger/open-lines-excel-journals-documents; https://learn.microsoft.com/dynamics365/finance/general-ledger/reverse-journal-posting; https://learn.microsoft.com/dynamics365/finance/general-ledger/subledger-transfer; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/calculate-adjust-sales-tax-vendor-invoice; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-journal-entry-template; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-ledger-accrual-transactions; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/create-validate-journals; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/post-periodic-journals; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/process-ledger-allocation-journal; https://learn.microsoft.com/dynamics365/finance/general-ledger/tasks/view-related-intercompany-voucher-journal; https://learn.microsoft.com/dynamics365/finance/localizations/australia/add-bas-report-boxes; https://learn.microsoft.com/dynamics365/finance/localizations/china/post-vouchers-general-journal; https://learn.microsoft.com/dynamics365/finance/localizations/estonia/ee-00015-payment-reference-generation-tool; https://learn.microsoft.com/dynamics365/finance/localizations/europe/create-export-vendor-payments-iso20022-payment-format; https://learn.microsoft.com/dynamics365/finance/localizations/europe/create-payments-customers-who-have-direct-debit-mandates; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-create-post-periodic-journals; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-approve-post-draw-bill-exchange; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-post-protest-draw-bill-exchange-journal; https://learn.microsoft.com/dynamics365/finance/localizations/france/fr-00004-post-re-draw-bill-exchange-journal; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/latam-mex-electronic-ledger-accounting-statements; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/set-up-mandatory-payment-references; https://learn.microsoft.com/dynamics365/finance/localizations/iceland/update-vendor-invoice-declarations-report; https://learn.microsoft.com/dynamics365/finance/localizations/japan/acquire-fixed-asset-asset-retirement-obligations; https://learn.microsoft.com/dynamics365/finance/localizations/japan/acquire-fixed-asset-claim-government-grant-subsidy; https://learn.microsoft.com/dynamics365/finance/localizations/japan/adjustment-asset-retirement-obligation-estimate; https://learn.microsoft.com/dynamics365/finance/localizations/japan/create-accelerated-depreciation-document-enter-usage-data; https://learn.microsoft.com/dynamics365/finance/localizations/japan/define-asset-idle-period-validate-depreciation-process; https://learn.microsoft.com/dynamics365/finance/localizations/japan/depreciate-accrue-interest-expense; https://learn.microsoft.com/dynamics365/finance/localizations/japan/depreciation-fixed-assets-reduction-entry-posted; https://learn.microsoft.com/dynamics365/finance/localizations/japan/dispose-fixed-asset-reduction-entry; https://learn.microsoft.com/dynamics365/finance/localizations/japan/eft-payment-file-jba-format; https://learn.microsoft.com/dynamics365/finance/localizations/japan/import-customer-payment-jba-file-format; https://learn.microsoft.com/dynamics365/finance/localizations/japan/inquiries-payment-fee-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/jp-00005-input-journal-t-account-form-japan; https://learn.microsoft.com/dynamics365/finance/localizations/japan/jp-00027-form-26-depreciable-tax-declaration; https://learn.microsoft.com/dynamics365/finance/localizations/japan/periodic-settlement-over-under-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/post-payment-fee; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-additional-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-accelerated-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-impairment-amount-batch; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-impairment-amount-cash-generating-unit; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-post-impairment-amount-fixed-asset-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/propose-special-depreciation; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-customer-consolidated-invoices-payment-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/settle-vendor-consolidated-invoices-payment-journal; https://learn.microsoft.com/dynamics365/finance/localizations/japan/use-assemble-list-fixed-asset; https://learn.microsoft.com/dynamics365/finance/localizations/japan/use-disassemble-list-fixed-assets; https://learn.microsoft.com/dynamics365/finance/localizations/poland/emea-pol-fixed-asset-disposal-functionality-extension; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-fixed-asset-acquisition; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-fixed-asset-currency-revaluation; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-ledger-transactions-preview; https://learn.microsoft.com/dynamics365/finance/localizations/united-kingdom/gb-00009-credit-note-settlement-discount; https://learn.microsoft.com/dynamics365/finance/public-sector/accounts-payable-public-sector; https://learn.microsoft.com/dynamics365/supply-chain/transportation/reconcile-freight-transportation-management

The LATAM localization adds fields that let you provide additional data to represent payment methods according to the legislation of each country or region.

Test cases:

- `75.50.090.200.125.100` Add LATAM information to a vendor payment order — The LATAM localization adds fields that let you provide additional data to represent payment methods according to the legislation of each country or region.
- `75.50.090.200.125.200` Add LATAM information to a vendor payment order — The LATAM localization adds fields that let you provide additional data to represent payment methods according to the legislation of each country or region.
- `75.50.090.200.125.300` Add payment document classes using LATAM payment methods — The LATAM localization adds fields that let you provide additional data to represent payment methods according to the legislation of each country or region.
- `75.50.090.200.125.400` Edit payment document classes using LATAM payment methods — The LATAM localization adds fields that let you provide additional data to represent payment methods according to the legislation of each country or region.
- `75.50.090.200.125.500` Add checks document classes using LATAM payment media option — The LATAM localization adds fields that let you provide additional data to represent payment methods according to the legislation of each country or region.

#### Pay suppliers by check (75.50.090.200.175)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview

From the main menu, navigate to Accounts payable > Payments > Payment journal; Generate and print checks for vendor payments; Click Save.

Test cases:

- `75.50.090.200.175.100` Create check payment — From the main menu, navigate to Accounts payable > Payments > Payment journal; Select method of payment = Check and enter details; Click Save.
- `75.50.090.200.175.200` Print and post checks — From the main menu, navigate to Accounts payable > Payments > Payment journal; Print checks and confirm posting; Click Save.

#### Pay suppliers by electronic payment (75.50.090.200.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview

From the main menu, navigate to Accounts payable > Payments > Payment journal; Process electronic payments (ACH/SEPA); Click Save.

Test cases:

- `75.50.090.200.250.100` Create electronic payment — From the main menu, navigate to Accounts payable > Payments > Payment journal; Select method of payment = Electronic and enter bank details; Click Save.
- `75.50.090.200.250.200` Generate electronic payment file — From the main menu, navigate to Accounts payable > Payments > Payment journal; Create and export payment file for bank submission; Click Save.

#### Pay suppliers by credit card (75.50.090.200.325)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview

From the main menu, navigate to Accounts payable > Payments > Payment journal; Record vendor payments made via credit card; Click Save.

Test cases:

- `75.50.090.200.325.100` Create credit card payment — From the main menu, navigate to Accounts payable > Payments > Payment journal; Select method of payment = Credit card and enter details; Click Save.
- `75.50.090.200.325.200` Post credit card payment — From the main menu, navigate to Accounts payable > Payments > Payment journal; Validate and post credit card payment journal; Click Save.

### Pay suppliers manually by using a vendor payment journal in Dynamics 365 Business Central (75.50.090.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6959v0

Pay suppliers manually by using a vendor payment journal in Dynamics 365 Business Central. This scenario describes how to pay suppliers manually by using a vendor payment journal in Dynamics 365 Business Central using Business Central.

### Pay suppliers by check using vendor payment journals in Dynamics 365 Finance (75.50.090.210)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.090.200
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Check payments are initiated via the vendor payment journal, with check printing, positive pay file generation, and reconciliation. The system tracks check numbers, payment status, and exceptions, supporting audit and compliance requirements.

### Pay suppliers by check using vendor payment journals in Dynamics 365 Business Central (75.50.090.211)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6961v0

Pay suppliers by check using vendor payment journals in Dynamics 365 Business Central. This scenario describes how to pay suppliers by check using vendor payment journals in Dynamics 365 Business Central using Business Central.

### Pay suppliers by electronic payment using vendor payment journals in Dynamics 365 Finance (75.50.090.220)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.090.200
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Electronic payments (ACH, EFT) are processed through the vendor payment journal, with payment file generation, bank transmission, and reconciliation. The system supports approval workflows, exception handling, and integration with bank platforms.

### Pay suppliers by electronic payment using vendor payment journals in Dynamics 365 Business Central (75.50.090.221)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6963v0

Pay suppliers by electronic payment using vendor payment journals in Dynamics 365 Business Central. This scenario describes how to pay suppliers by electronic payment using vendor payment journals in Dynamics 365 Business Central using Business Central.

### Pay suppliers by credit card using vendor payment journals in Dynamics 365 Finance (75.50.090.230)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.090.200
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Credit card payments can be processed for vendors, with transactions recorded in the payment journal and reconciled against statements. The system supports expense allocation, audit trails, and integration with credit card platforms.

### Manage supplier letters of guarantee for payment in Dynamics 365 Finance (75.50.090.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Letters of guarantee
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6965v0

A letter of guarantee is a financial instrument issued to assure vendors of payment. Dynamics 365 Finance supports the creation, tracking, and management of letters of guarantee, linking them to vendor accounts and transactions.

#### Create letter of guarantee (75.50.090.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Letters of guarantee
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/letters-of-guarantee

From the main menu, navigate to Accounts payable > Letters of guarantee; Issue a letter of guarantee for vendor payment; Click Save.

Test cases:

- `75.50.090.300.100.100` Create letter of guarantee — From the main menu, navigate to Accounts payable > Letters of guarantee; Enter vendor, amount, bank, and validity dates; Click Save.

#### Update letter of guarantee (75.50.090.300.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Letters of guarantee
- Alt. sequence: 75.50.020.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/letters-of-guarantee

From the main menu, navigate to Accounts payable > Letters of guarantee; Modify amount or extend validity period; Click Save.

Test cases:

- `75.50.090.300.150.100` Update letter of guarantee details — From the main menu, navigate to Accounts payable > Letters of guarantee; Change amount or expiry date and save changes; Click Save.

#### Cancel letter of guarantee (75.50.090.300.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Letters of guarantee
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/letters-of-guarantee

From the main menu, navigate to Accounts payable > Letters of guarantee; Mark letter as canceled and confirm status; Click Save.

Test cases:

- `75.50.090.300.200.100` Cancel letter of guarantee — From the main menu, navigate to Accounts payable > Letters of guarantee; Mark letter as canceled and confirm status; Click Save.

#### Close letter of guarantee (75.50.090.300.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Letters of guarantee
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/letters-of-guarantee

From the main menu, navigate to Accounts payable > Letters of guarantee; Mark letter as honored or expired after settlement; Click Save.

Test cases:

- `75.50.090.300.250.100` Close letter of guarantee — From the main menu, navigate to Accounts payable > Letters of guarantee; Update status to Closed and verify ledger impact; Click Save.

### Manage post-dated checks using Vendor postdated check journals in Dynamics 365 Finance (75.50.090.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.090.200
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Post-dated checks are managed through dedicated journals, allowing users to record, track, and settle checks dated for future payment. The system ensures compliance and accurate cash forecasting.

### Manage payment transfers in Dynamics 365 Finance (75.50.090.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payment transfers
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6967v0

Payment transfers between accounts or entities are processed in Dynamics 365 Finance, supporting intercompany settlements, cash management, and reconciliation.

#### Create payment transfer (75.50.090.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payment transfers
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

From the main menu, navigate to Cash and bank management > Payment transfers; Initiate transfer between bank accounts for vendor payment; Click Save.

Test cases:

- `75.50.090.500.100.100` Create payment transfer — From the main menu, navigate to Cash and bank management > Payment transfers; Enter source/destination accounts and amount; Click Save.

#### Approve payment transfer (75.50.090.500.150)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payment transfers
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

From the main menu, navigate to Cash and bank management > Payment transfers; Approve transfer if workflow is enabled; Click Save.

Test cases:

- `75.50.090.500.150.100` Approve payment transfer — From the main menu, navigate to Cash and bank management > Payment transfers; Approve transfer request and confirm status; Click Save.

#### Post payment transfer (75.50.090.500.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payment transfers
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

From the main menu, navigate to Cash and bank management > Payment transfers; Post transfer to ledger after approval; Click Save.

Test cases:

- `75.50.090.500.200.100` Post payment transfer — From the main menu, navigate to Cash and bank management > Payment transfers; Validate and post transfer transaction; Click Save.

#### Cancel payment transfer (75.50.090.500.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payment transfers
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

From the main menu, navigate to Cash and bank management > Payment transfers; Cancel transfer before posting; Click Save.

Test cases:

- `75.50.090.500.250.100` Cancel payment transfer — From the main menu, navigate to Cash and bank management > Payment transfers; Mark transfer as canceled and verify status; Click Save.

### Manage supplier settlements in Dynamics 365 Finance (75.50.090.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Settle transactions
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6968v0

Open vendor transactions (invoices, credits, payments) are settled using Dynamics 365 Finance, ensuring accurate account balances and reconciliation. The system supports automated and manual settlement, with audit trails.

#### Settle open transactions (75.50.090.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Settle transactions
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/settlement-overview

From the main menu, navigate to Accounts payable > Settle transactions; Match vendor invoices and payments; Click Save.

Test cases:

- `75.50.090.600.100.100` Settle vendor transactions — From the main menu, navigate to Accounts payable > Settle transactions; Select invoices and payments to settle; Click Save.

#### Perform partial settlement (75.50.090.600.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Settle transactions
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/settlement-overview

From the main menu, navigate to Accounts payable > Settle transactions; Settle part of an invoice amount; Click Save.

Test cases:

- `75.50.090.600.150.100` Apply partial settlement — From the main menu, navigate to Accounts payable > Settle transactions; Enter partial amount and confirm settlement; Click Save.

#### Apply cash discount during settlement (75.50.090.600.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Settle transactions
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/settlement-overview

From the main menu, navigate to Accounts payable > Settle transactions; Apply eligible discount when settling early; Click Save.

Test cases:

- `75.50.090.600.200.100` Apply cash discount — From the main menu, navigate to Accounts payable > Settle transactions; Validate discount applied and ledger updated; Click Save.

#### Reverse settlement (75.50.090.600.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Settle transactions
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/cash-bank-management/settlement-overview

From the main menu, navigate to Accounts payable > Settle transactions; Undo a previous settlement; Click Save.

Test cases:

- `75.50.090.600.250.100` Reverse settlement — From the main menu, navigate to Accounts payable > Settle transactions; Select settled transaction and reverse it; Click Save.

### Settle open transactions in Dynamics 365 Business Central (75.50.090.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6969v0

Settle open transactions in Dynamics 365 Business Central. This scenario describes how to settle open transactions in Dynamics 365 Business Central using Business Central.

### Perform Post dated check settlements in Dynamics 365 Finance (75.50.090.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.090.600
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Post-dated check settlements are managed to ensure checks are processed on the correct date, with reconciliation and audit controls.

### Net payments between customers and vendors in Dynamics 365 Finance (75.50.090.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.090.600
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Netting payments allows organizations to offset receivables and payables between customers and vendors, reducing cash movement and simplifying reconciliation. Dynamics 365 supports netting rules, approval workflows, and audit trails.

### Net payments between customers and vendors in Dynamics 365 Business Central (75.50.090.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6972v0

Net payments between customers and vendors in Dynamics 365 Business Central. This scenario describes how to net payments between customers and vendors in Dynamics 365 Business Central using Business Central.

## Manage promissory notes (75.50.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Finance
- APQC: 9.6.1.8 Process payments
- Functional area: Business process catalog > Source to pay

Managing promissory notes in Dynamics 365 finance and operations apps involves tracking, issuing, and settling formal payment commitments to suppliers. The system supports creation of promissory notes, linking to invoices, scheduling payments, and monitoring maturity dates. Approval workflows ensure compliance, and integration with banking systems enables automated settlement. Audit trails document all actions, and reporting provides visibility into outstanding notes and payment schedules.

### Manage promissory notes in Dynamics 365 Finance (75.50.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Promissory notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6984v0

Manage promissory notes in Dynamics 365 Finance. This scenario describes how to manage promissory notes in Dynamics 365 Finance using Finance.

#### Create promissory note (75.50.100.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Promissory notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/turkiye/emea-turkiye-checks-and-promissory-notes

From the main menu, navigate to Accounts payable > Promissory notes; Generate promissory note for vendor payment; Click Save.

Test cases:

- `75.50.100.100.100.100` Create promissory note — From the main menu, navigate to Accounts payable > Promissory notes; Enter vendor, amount, and due date; Click Save.

#### Print promissory note (75.50.100.100.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Promissory notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/turkiye/emea-turkiye-checks-and-promissory-notes

From the main menu, navigate to Accounts payable > Promissory notes; Print promissory note for vendor or bank; Click Save.

Test cases:

- `75.50.100.100.150.100` Print promissory note — From the main menu, navigate to Accounts payable > Promissory notes; Generate and print promissory note document; Click Save.

#### Generate remittance for promissory note (75.50.100.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Promissory notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/turkiye/emea-turkiye-checks-and-promissory-notes

From the main menu, navigate to Accounts payable > Promissory notes; Create remittance for bank submission; Click Save.

Test cases:

- `75.50.100.100.200.100` Generate remittance — From the main menu, navigate to Accounts payable > Promissory notes; Create remittance and validate details; Click Save.

#### Redraw honored promissory note (75.50.100.100.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Promissory notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/turkiye/emea-turkiye-checks-and-promissory-notes

From the main menu, navigate to Accounts payable > Promissory notes; Redraw note after honoring previous one; Click Save.

Test cases:

- `75.50.100.100.250.100` Redraw promissory note — From the main menu, navigate to Accounts payable > Promissory notes; Create new note linked to original; Click Save.

#### Cancel promissory note (75.50.100.100.300)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Promissory notes
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/turkiye/emea-turkiye-checks-and-promissory-notes

From the main menu, navigate to Accounts payable > Promissory notes; Cancel note before settlement; Click Save.

Test cases:

- `75.50.100.100.300.100` Cancel promissory note — From the main menu, navigate to Accounts payable > Promissory notes; Mark note as canceled and confirm status; Click Save.

#### Settle promissory note (75.50.100.100.350)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Promissory notes
- Alt. sequence: updated
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/localizations/turkiye/emea-turkiye-checks-and-promissory-notes

From the main menu, navigate to Accounts payable > Promissory notes; Mark note as settled after payment; Click Save.

Test cases:

- `75.50.100.100.350.100` Settle promissory note — From the main menu, navigate to Accounts payable > Promissory notes; Complete settlement and verify ledger impact; Click Save.

### (ESP) Generate a promissory note by using a free promissory note number method in Dynamics 365 Finance (75.50.100.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

(ESP) Generate a promissory note by using a free promissory note number method in Dynamics 365 Finance. This scenario describes how to (ESP) Generate a promissory note by using a free promissory note number method in Dynamics 365 Finance using Finance.

### (FRA) Draw and print promissory notes in Dynamics 365 Finance (75.50.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

(FRA) Draw and print promissory notes in Dynamics 365 Finance. This scenario describes how to (FRA) Draw and print promissory notes in Dynamics 365 Finance using Finance.

### Generate remittance for a promissory note in Dynamics 365 Finance (75.50.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario enables users to generate remittance advice for promissory notes in Dynamics 365 Finance. Remittance advice documents provide details of payments made against promissory notes, supporting reconciliation and communication with vendors. The process includes selecting the promissory note, generating the remittance document, and distributing it to relevant parties.

### Manually create a promissory note in Dynamics 365 Finance (75.50.100.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario allows users to manually create promissory notes in Dynamics 365 Finance, entering all relevant details without relying on automated workflows. Manual creation supports exceptional cases, such as urgent payments or unique financial arrangements, and ensures flexibility in managing financial instruments.

### Manually create a promissory note (due to/from) in Dynamics 365 Business Central (75.50.100.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c6989v0

Manually create a promissory note (due to/from) in Dynamics 365 Business Central. This scenario describes how to manually create a promissory note (due to/from) in Dynamics 365 Business Central using Business Central.

### Redraw an honored promissory note in Dynamics 365 Finance (75.50.100.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario supports the redrawing of honored promissory notes in Dynamics 365 Finance. When a promissory note has been honored (paid), but needs to be reissued due to errors or business requirements, users can redraw the note, update details, and track the new instrument. The process ensures compliance and maintains a clear audit trail.

### Settle a promissory note in Dynamics 365 Finance (75.50.100.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.100.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

This scenario enables organizations to settle promissory notes in Dynamics 365 Finance, recording payment and closing the financial instrument. Settlement includes updating the note’s status, generating payment records, and ensuring reconciliation with vendor accounts. The process supports compliance, auditability, and efficient financial management.

## Cancel supplier payments (75.50.110.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Finance
- APQC: 9.6.1.8 Process payments
- Functional area: Business process catalog > Source to pay

Cancelling supplier payments in Dynamics 365 finance and operations apps allows users to void or reverse payments due to errors, disputes, or other reasons. The system supports cancellation of checks, ACH, and wire payments, with automated workflows for approval and audit documentation. Cancelled payments are tracked, and associated invoices are reopened for further action. Integration with banking platforms ensures proper handling of voided transactions.

### Cancel supplier payments with Dynamics 365 Finance (75.50.110.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payment status inquiry; Accounts payable > Payments; Accounts payable > Payments > Payment journal; Accounts payable > Vendor transactions
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7003v0

In Dynamics 365 Finance, issuing a stop payment for a check is a controlled process designed to prevent the clearing of a payment that should not be processed. This scenario typically arises when a check is lost, stolen, or needs to be voided due to errors or disputes. The system allows authorized users to flag the payment, update the payment status, and ensure that downstream financial reconciliations and bank communications reflect the stop payment action. The process integrates with bank reconciliation modules and maintains audit trails for compliance and reporting purposes.

#### Issue stop payment for check (75.50.110.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/reverse-vendor-payment

From the main menu, navigate to Accounts payable > Payments; Stop payment on a check before clearing; Click Save.

Test cases:

- `75.50.110.100.100.100` Stop payment for check — From the main menu, navigate to Accounts payable > Payments; Mark check as stopped and confirm status; Click Save.

#### Reverse payment using journal (75.50.110.100.150)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/reverse-vendor-payment

From the main menu, navigate to Accounts payable > Payments > Payment journal; Reverse payment entry in vendor payment journal; Click Save.

Test cases:

- `75.50.110.100.150.100` Reverse payment journal entry — From the main menu, navigate to Accounts payable > Payments > Payment journal; Create reversal and post; Click Save.

#### Reverse payment voucher (75.50.110.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Vendor transactions
- Alt. sequence: updated
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/reverse-vendor-payment

From the main menu, navigate to Accounts payable > Vendor transactions; Reverse voucher linked to payment; Click Save.

Test cases:

- `75.50.110.100.200.100` Reverse payment voucher — From the main menu, navigate to Accounts payable > Vendor transactions; Select voucher and process reversal; Click Save.

#### Cancel electronic payment file (75.50.110.100.250)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payment status inquiry
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/reverse-vendor-payment

From the main menu, navigate to Accounts payable > Payment status inquiry; Cancel payment file before bank submission; Click Save.

Test cases:

- `75.50.110.100.250.100` Cancel electronic payment file — From the main menu, navigate to Accounts payable > Payment status inquiry; Mark file as canceled and confirm; Click Save.

### Issue a stop payment for a check with Dynamics 365 Business Central (75.50.110.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7004v0

Issue a stop payment for a check with Dynamics 365 Business Central. This scenario describes how to issue a stop payment for a check with Dynamics 365 Business Central using Business Central.

### Reverse a payment using a payment journal with Dynamics 365 Finance (75.50.110.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.110.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Reversing a payment using a payment journal in Dynamics 365 Finance enables organizations to correct payment errors, handle duplicate payments, or address disputes. The payment journal provides a structured environment for reversing transactions, updating ledger entries, and ensuring that both vendor balances and bank accounts reflect the reversal. The process is governed by approval workflows, audit logging, and integration with financial reporting and reconciliation modules.

### Reverse a payment using a payment journal with Dynamics 365 Business Central (75.50.110.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7006v0

Reverse a payment using a payment journal with Dynamics 365 Business Central. This scenario describes how to reverse a payment using a payment journal with Dynamics 365 Business Central using Business Central.

### Reverse a payment voucher with Dynamics 365 Finance (75.50.110.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Alt. sequence: 75.50.110.100
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Reversing a payment voucher in Dynamics 365 Finance allows organizations to correct posted payments that were made in error or require adjustment. The system provides mechanisms to void or reverse vouchers, update financial records, and ensure that all downstream processes (such as vendor statements and bank reconciliations) are accurately updated. The process is supported by workflow approvals, audit trails, and integration with financial modules for comprehensive reporting and compliance.

### Reverse a payment entry with Dynamics 365 Business Central (75.50.110.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7008v0

Reverse a payment entry with Dynamics 365 Business Central. This scenario describes how to reverse a payment entry with Dynamics 365 Business Central using Business Central.

## Correct supplier payments (75.50.120.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Finance
- APQC: 9.6.1.8 Process payments
- Functional area: Business process catalog > Source to pay

Correcting supplier payments in Dynamics 365 finance and operations apps involves adjusting payment amounts, reallocating payments, or reissuing payments due to errors or changes. The system supports correction workflows, audit trails, and integration with banking platforms for reissuance. Corrections can be linked to original transactions, and approval workflows ensure compliance.

### Correct a payment in Dynamics 365 Finance (75.50.120.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: d6689987c7020v0

The “Correct a payment” scenario in Dynamics 365 Finance enables organizations to efficiently manage and rectify supplier payment errors within the procure-to-pay lifecycle. This process typically involves identifying payment discrepancies—such as duplicate payments, incorrect amounts, or misapplied invoices—and executing corrective actions. These actions may include reversing payments, reissuing payments, updating payment records, and ensuring accurate reconciliation in both supplier accounts and the general ledger. The scenario leverages Dynamics 365 finance and operations apps’s robust audit trails, approval workflows, and compliance controls to maintain financial integrity and transparency. Corrections are tracked systematically, ensuring that all adjustments are visible to stakeholders and compliant with internal and external audit requirements. The process supports various payment methods (ACH, check, wire, etc.) and integrates with bank reconciliation and vendor management modules to ensure end-to-end accuracy.

#### Correct vendor payment details (75.50.120.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/reverse-vendor-payment

From the main menu, navigate to Accounts payable > Payments; Adjust incorrect payment details; Click Save.

Test cases:

- `75.50.120.100.100.100` Correct payment amount — From the main menu, navigate to Accounts payable > Payments; Update amount and revalidate; Click Save.
- `75.50.120.100.100.200` Correct method of payment — From the main menu, navigate to Accounts payable > Payments; Change payment method and save; Click Save.
- `75.50.120.100.100.300` Correct bank account — From the main menu, navigate to Accounts payable > Payments; Update bank account details for payment; Click Save.
- `75.50.120.100.100.400` Repost corrected payment — From the main menu, navigate to Accounts payable > Payments; Validate and repost corrected payment; Click Save.

### Correct a payment in Dynamics 365 Business Central (75.50.120.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Cancel & Recreate payment. Correct a payment in Dynamics 365 Business Central. This scenario describes how to correct a payment in Dynamics 365 Business Central using Business Central.

## Process supplier rebates and incentives (75.50.130.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Supply Chain Management
- APQC: 9.6.1.9 Respond to AP inquiries
- Functional area: Business process catalog > Source to pay
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/source-to-pay-process-vendor-rebates-incentives-overview

Processing supplier rebates and incentives in Dynamics 365 finance and operations apps enables organizations to track, claim, and apply rebates or incentives offered by vendors. The system supports rebate agreement setup, automated calculation based on purchases, and application to invoices or credits. Approval workflows ensure compliance, and reporting provides visibility into earned and claimed rebates.

### Process vendor rebates with Dynamics 365 Supply Chain Management (75.50.130.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements; Rebate management > Accruals; Rebate management > Settlement
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: d6689987c7032v0

Processing vendor rebates in Dynamics 365 Supply Chain Management enables organizations to systematically manage, track, and realize supplier incentives and rebate agreements. The solution allows procurement teams to define rebate agreements with vendors, specifying qualifying products, purchase thresholds, and rebate terms. As purchases are made, the system automatically accrues rebate amounts based on transactional data, providing visibility into expected rebate income and facilitating reconciliation with vendor statements. The process includes automated calculation of rebates, integration with accounts payable for settlement, and reporting capabilities to monitor rebate performance. This functionality supports compliance, auditability, and maximizes the value of supplier relationships by ensuring all eligible rebates are claimed and processed efficiently.

#### Create vendor rebate agreement (75.50.130.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

From the main menu, navigate to Procurement and sourcing > Rebate agreements; Define rebate agreement header and lines; Click Save.

Test cases:

- `75.50.130.100.100.100` Create rebate agreement header — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Click New to create a new rebate agreement; Enter header details and click Save.
- `75.50.130.100.100.200` Add rebate agreement line — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Add item/category, rebate %, and thresholds; Click Save.

#### Create and configure customer group in Dynamics 365 Supply Chain Management (75.50.130.100.110)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Rebate management groups setup > Customer groups
- Menu item: TAMRebateGroupCust
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

Use the cached Customer groups setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.50.130.100.110.100` Create customer group — Perform the profile-supported operation "Create customer group" for Customer groups from the cached TAMRebateGroupCust surface; do not infer continuation beyond captured controls.
- `75.50.130.100.110.200` View customer group — Perform the profile-supported operation "View customer group" for Customer groups from the cached TAMRebateGroupCust surface; do not infer continuation beyond captured controls.
- `75.50.130.100.110.300` Customers — Perform the profile-supported operation "Customers" for Customer groups from the cached TAMRebateGroupCust surface; do not infer continuation beyond captured controls.
- `75.50.130.100.110.400` Delete customer group — Perform the profile-supported operation "Delete customer group" for Customer groups from the cached TAMRebateGroupCust surface; do not infer continuation beyond captured controls.

#### Create and configure item group in Dynamics 365 Supply Chain Management (75.50.130.100.120)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Rebate management groups setup > Item groups
- Menu item: TAMRebateGroupInvent
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

Use the cached Item groups setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.50.130.100.120.100` Create item group — Perform the profile-supported operation "Create item group" for Item groups from the cached TAMRebateGroupInvent surface; do not infer continuation beyond captured controls.
- `75.50.130.100.120.200` View item group — Perform the profile-supported operation "View item group" for Item groups from the cached TAMRebateGroupInvent surface; do not infer continuation beyond captured controls.
- `75.50.130.100.120.300` Items — Perform the profile-supported operation "Items" for Item groups from the cached TAMRebateGroupInvent surface; do not infer continuation beyond captured controls.
- `75.50.130.100.120.400` Add items — Perform the profile-supported operation "Add items" for Item groups from the cached TAMRebateGroupInvent surface; do not infer continuation beyond captured controls.
- `75.50.130.100.120.500` Delete item group — Perform the profile-supported operation "Delete item group" for Item groups from the cached TAMRebateGroupInvent surface; do not infer continuation beyond captured controls.

#### Create and configure vendor group in Dynamics 365 Supply Chain Management (75.50.130.100.130)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Rebate management groups setup > Vendor groups
- Menu item: TAMRebateGroupVend
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

Use the cached Vendor groups setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.50.130.100.130.100` View vendor group — ## Scoped supplied inputs  | Input | Type | Exact source binding / scope | | --- | --- | --- | | `@company` | string | Explicit legal entity/access context; never default to a captured sample or change shared setup scope. | | `@company` | string: exact supplied UI value | **Company** (rendered label; not metadata property `dataAreaId` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@vendorGroup` | string: exact supplied UI value | **Vendor group** (rendered label; not metadata property `Value` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. Source marks this input mandatory. | | `@description` | string: exact supplied UI value | **Description** (rendered label; not metadata property `Name` as a selector). Required when named in the approved operation; omission leaves the existing value unchanged. | | `@expectedValues` | object of field-label-to-supplied-value pairs | Compare only source-visible labels in this operation. Unknown labels are rejected rather than invented. |  ### View vendor group  Menu path: `Rebate management > Rebate management groups setup > Vendor groups` Menu item: `TAMRebateGroupVend`  Expected result: The exact requested context is reviewed and supplied expected values are compared with displayed values without changing business data.  - 1. Open `TAMRebateGroupVend` (Display) using `Rebate management > Rebate management groups setup > Vendor groups` in the explicitly supplied `@company` context. Confirm the page caption `Vendor groups` and requested scope before continuing. - 2. Review only the source-visible page/tab in the requested scope; do not invent a record grid or selector. - 3. Compare the displayed Rebate management group and Description with `@expectedValues` for the supplied `@rebateManagementGroup` (string). Do not reinterpret generic DimAttributeVendGroups metadata as this rebate form's writable fields.
- `75.50.130.100.130.200` Vendors — Associate existing vendors through the Vendors action. Use only the supplied complete request and exact existing owner/context; preserve unrelated setup. Open the exact TAMRebateGroupVend vendor-group surface. The official Rebate management > Rebate management groups setup > Vendor groups path and retained Procurement and sourcing > Rebate management > Setup > Vendor groups alias both describe the rebate-management group master, not the separate vendor-rebate feature. Confirm that page identity before continuing. Select exactly the intended Rebate management group and select Vendors. Read the full currently associated Vendor account list and compare the intended additions; do not create a duplicate existing membership. On that parent-bound Rebate management groups page select New to add a genuinely missing membership and set Vendor account to the supplied existing vendor. The public procedure documents this child New/assignment, not a guessed parent New action or an undocumented confirmation. Close and independently reopen the same group and Vendors action. Compare the complete expected membership set including every supplied Vendor account. The article gives no explicit Save button for this child flow: do not fabricate one, and report persistence unverified if the normal documented interaction does not retain the association. For independent relationship readback, open Accounts payable > Vendors > All vendors, select the exact supplied vendor, then Vendor > Rebate management > Rebate management groups and read the existing group membership without changing it. Compare the same group identity.

#### Create and configure rebate agreement type in Dynamics 365 Supply Chain Management (75.50.130.100.140)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Setup > Rebate agreement type
- Menu item: GUPRebateAgreementType
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

Use the cached Rebate agreement type setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.50.130.100.140.100` Create rebate agreement type — Perform the profile-supported operation "Create rebate agreement type" for Rebate agreement type from the cached GUPRebateAgreementType surface; do not infer continuation beyond captured controls.
- `75.50.130.100.140.200` View rebate agreement type — Perform the profile-supported operation "View rebate agreement type" for Rebate agreement type from the cached GUPRebateAgreementType surface; do not infer continuation beyond captured controls.
- `75.50.130.100.140.300` Delete rebate agreement type — Perform the profile-supported operation "Delete rebate agreement type" for Rebate agreement type from the cached GUPRebateAgreementType surface; do not infer continuation beyond captured controls.

#### Create and configure rebate reduction principle in Dynamics 365 Supply Chain Management (75.50.130.100.150)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Setup > Rebate reduction principles
- Menu item: TAMRebateCategory
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances

Use the cached Rebate reduction principles setup surface to create and maintain this configuration using only profiled controls and stop at uninspected action boundaries.

Test cases:

- `75.50.130.100.150.100` Create rebate reduction principle — Perform the profile-supported operation "Create rebate reduction principle" for Rebate reduction principles from the cached TAMRebateCategory surface; do not infer continuation beyond captured controls.
- `75.50.130.100.150.200` View rebate reduction principle — Perform the profile-supported operation "View rebate reduction principle" for Rebate reduction principles from the cached TAMRebateCategory surface; do not infer continuation beyond captured controls.
- `75.50.130.100.150.300` Delete rebate reduction principle — Perform the profile-supported operation "Delete rebate reduction principle" for Rebate reduction principles from the cached TAMRebateCategory surface; do not infer continuation beyond captured controls.

#### Approve rebate agreement (75.50.130.100.175)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Supply Chain Management
- Menu path: Procurement and sourcing > Rebate agreements
- Alt. sequence: updated
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Procurement and sourcing > Rebate agreements; Submit and approve rebate agreement; Click Save.

Test cases:

- `75.50.130.100.175.100` Approve rebate agreement — From the main menu, navigate to Procurement and sourcing > Rebate agreements; Approve agreement in workflow; Click Save.

#### Calculate rebate accruals (75.50.130.100.225)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Accruals
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Rebate management > Accruals; Run process to calculate rebate amounts; Click Save.

Test cases:

- `75.50.130.100.225.100` Calculate rebate accrual — From the main menu, navigate to Rebate management > Accruals; Execute accrual calculation and review results; Click Save.

#### Settle rebate claim (75.50.130.100.275)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Settlement
- Alt. sequence: 75.50.090.200
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Rebate management > Settlement; Generate credit note for rebate settlement; Click Save.

Test cases:

- `75.50.130.100.275.100` Process rebate settlement — From the main menu, navigate to Rebate management > Settlement; Post credit note and verify ledger impact; Click Save.

#### Reverse rebate settlement (75.50.130.100.325)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Rebate management
- Products: Supply Chain Management
- Menu path: Rebate management > Settlement
- Alt. sequence: updated
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: https://learn.microsoft.com/dynamics365/supply-chain/rebate-management/rebate-management-overview

From the main menu, navigate to Rebate management > Settlement; Reverse a previously settled rebate; Click Save.

Test cases:

- `75.50.130.100.325.100` Reverse rebate settlement — From the main menu, navigate to Rebate management > Settlement; Execute reversal and confirm status update; Click Save.

### Process vendor rebates with Dynamics 365 Business Central (75.50.130.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounts payable > Supplier trade allowances
- References: d6689987c7033v0

Process vendor rebates with Dynamics 365 Business Central. This scenario describes how to process vendor rebates with Dynamics 365 Business Central using Business Central.
