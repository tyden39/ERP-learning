# Close financial periods (90.60.000.000)

End-to-end process: **Record to report** (90.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- APQC: 9.3 Perform general accounting and reporting
- Functional area: Business process catalog > Record to report
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/record-to-report-close-financial-periods


## Finalize and post transactions (90.60.020.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.8 Prepare trial balance
- Functional area: Business process catalog > Record to report

Review, validate, and post period-end financial transactions across production, projects, accounts payable, accounts receivable, and inventory so all entries are complete before close. Process type: Periodic/Transactional.

### Finalize and end production in Dynamics 365 Finance (90.60.020.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalizing and ending production involves completing the production process, posting finished goods, and setting production costs. This ensures that the production order reflects accurate costs and statuses, and the inventory is updated accordingly. By following these steps, you can ensure a smooth finalization and ending of production orders, maintain accurate inventory and cost records.

#### End and finalize a production order in Dynamics 365 Finance (90.60.020.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Production orders > All production orders
- Menu item: $mi=ProdTableListPage
- Functional area: Functional areas > Finance > Accounting > Accounting

On the All production orders page, end a production order so its final cost is posted and inventory is updated.

Test cases:

- `90.60.020.100.100.100` End a production order — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Finalize and end production in Dynamics 365 Business Central (90.60.020.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalize and end production

### Finalize project transactions in Dynamics 365 Finance (90.60.020.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: $mi=ProjTableListPage
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalizing project transactions is a critical step in managing project accounting. This process involves reviewing, validating, and posting all project related transactions to ensure accurate financial reporting and project closure. Resolve any open or unposted transactions before finalizing the project. ensure that all revenue and expenses for the project are properly matched and accounted for. Reconcile intercompany transactions for projects spanning multiple legal entities. Verify taxes associated with project transactions are correctly calculated and posted.

#### Finalize and post project transactions in Dynamics 365 Finance (90.60.020.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Finance
- Menu path: Project management and accounting > Projects > All projects
- Menu item: $mi=ProjTableListPage
- Functional area: Functional areas > Finance > Accounting > Accounting

On the project journals, validate and post outstanding project cost transactions so project accounting is complete for the period.

Test cases:

- `90.60.020.200.100.100` Post project transactions — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Finalize project transactions in Dynamics 365 Business Central (90.60.020.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalize project transactions

### Finalize purchases and AP in Dynamics 365 Finance (90.60.020.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries and reports > Invoice > Invoice journal > LATAM > Source documents; Accounts payable > Inquiries and reports > LATAM > Checks > Check printing; Accounts payable > Invoices > Invoice journal
- Menu item: $mi=VendInvoiceJournal; &mi=LTMPrintChecks; &mi=VendInvoiceJournalLTMMenuLTMEntryVoucherOrigin
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalizing purchase transactions and accounts payable is critical step in ensuring the financial accuracy of vendor invoices, payments, and the overall accounting for purchase. This process involves reviewing and posting any outstanding purchase orders, invoices, and payments before closing period. Automate payment proposals to streamline the payment process and reduce manual effort. Perform frequent reconciliation of vendor balances to identify any discrepancies early in the process. Regular monitor accounts payable aging to ensure timely payments and avoid late fees. Ensure all payments are approved and documented according to your organizations policies.

#### Query and print LATAM payment checks (90.60.020.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries and reports > LATAM > Checks > Check printing
- Menu item: &mi=LTMPrintChecks
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-check-printing

This process defines the configuration required to set up and print payment checks, ensuring that payment documents are generated correctly according to organizational and regulatory requirements.

Test cases:

- `90.60.020.300.100.200` Query and print a LATAM payment check — This process defines the configuration required to set up and print payment checks, ensuring that payment documents are generated correctly according to organizational and regulatory requirements.

#### Define document references using source documents (90.60.020.300.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries and reports > Invoice > Invoice journal > LATAM > Source documents
- Menu item: &mi=VendInvoiceJournalLTMMenuLTMEntryVoucherOrigin
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-purchase-invoice-posting

Enter document references to a purchase transaction in Dynamics 365 Finance

Test cases:

- `90.60.020.300.200.100` Add a document reference using source documents — Enter document references to a purchase transaction in Dynamics 365 Finance
- `90.60.020.300.200.200` Edit a document reference using source documents — Enter document references to a purchase transaction in Dynamics 365 Finance

#### Finalize and post vendor invoices (AP) in Dynamics 365 Finance (90.60.020.300.300)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Invoices > Invoice journal
- Menu item: $mi=VendInvoiceJournal
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Invoice journal page, create, validate, and post a vendor invoice journal so accounts payable transactions are finalized.

Test cases:

- `90.60.020.300.300.100` Create and post a vendor invoice journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Finalize purchases and AP in Dynamics 365 Business Central (90.60.020.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalize purchases and AP

### Finalize sales and AR in Dynamics 365 Finance (90.60.020.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Invoices > Invoice journal
- Menu item: $mi=CustInvoiceJournal
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalizing sales transactions account receivable is key process for ensuring that all sales activities, customer invoices, and payments are properly recorded and accounted for in the system. This process helps maintain financial accuracy, cash flow management, and reporting, use payment proposal features to automate the creation and review of payment transactions, reducing manual work and errors. Regular monitor the aging report to proactively manage overdue accounts. Perform reconciliations between the Account Receivable subledger and the General Ledger to maintain accurate financial record.  Ensure that customer payment terms and discounts are consistently applied to invoices.

#### Finalize and post customer invoices (AR) in Dynamics 365 Finance (90.60.020.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Invoices > Invoice journal
- Menu item: $mi=CustInvoiceJournal
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Invoice journal page, create, validate, and post a customer invoice journal so accounts receivable transactions are finalized.

Test cases:

- `90.60.020.400.100.100` Create and post a customer invoice journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Finalize sales and AR in Dynamics 365 Business Central (90.60.020.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalize sales and AR

### Finalize and close inventory in Dynamics 365 Finance (90.60.020.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Finance
- Menu path: Cost management > Periodic tasks > Closing and adjustment
- Menu item: $mi=InventClosing
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalizing and closing Inventory ensures that all inventory transactions are accurately recorded and that the inventory subledger is reconciled with general ledger. This process typically occurs at the end of a financial period (monthly, quarterly, or annually) to ensure accurate financial reporting, stock levels, and cost of goods sold (COGS). Perform regular stock audits and cycle counts to ensure that your inventory records are always accurate and up to date. Regularly monitor inventory levels to avoid negative balances and prevent issues during the closing process. Use reports like Inventory valuation and COGS for final reconciliation of your inventory balances and ensure that everything is aligned for closing.

#### Run inventory close in Dynamics 365 Finance (90.60.020.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Finance
- Menu path: Cost management > Periodic tasks > Closing and adjustment
- Menu item: $mi=InventClosing
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Closing and adjustment page, run an inventory close for a closing date so inventory cost is finalized for the period.

Test cases:

- `90.60.020.500.100.100` Run the inventory close — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Finalize and close inventory in Dynamics 365 Business Central (90.60.020.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Finalize and close inventory

## Reconcile ledger and subledger (90.60.040.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Microsoft 365 Copilot
- APQC: 9.3.2.5 Reconcile general ledger account
- Functional area: Business process catalog > Record to report

Compare general ledger balances with each subledger (AR, AP, inventory, production, project, purchase, sales, service), match transactions, and resolve discrepancies before period close. Process type: Analytical/Periodic.

### Reconcile the customer subledger to the ledger (Accounts receivable) in Dynamics 365 Finance (90.60.040.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Inquiries and reports > Ledger reconciliation report
- Menu item: $mi=CustLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciling the customer subledger to the general ledger ensures that the Accounts Receivable balances in the GL accurately reflect the underlying customer transactions.  Discrepancies between the two can occur due to timing issues., mispostings, or configuration errors.  Perform reconciliation at least monthly to prevent discrepancies from accumulating. Align subledger and Gl cut off dates to avoid timing issues.

#### Reconcile the customer subledger to the general ledger in Dynamics 365 Finance (90.60.040.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Inquiries and reports > Ledger reconciliation report
- Menu item: $mi=CustLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the customer (AR) reconciliation report to compare the accounts receivable subledger with the ledger control accounts.

Test cases:

- `90.60.040.100.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.100.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the customer subledger to the ledger (Accounts receivable) in Dynamics 365 Business Central (90.60.040.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the customer subledger to the ledger (Accounts receivable)

### Reconcile the vendor subledger to the ledger (Accounts payable) in Dynamics 365 Finance (90.60.040.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries and reports > Ledger reconciliation report
- Menu item: $mi=VendLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciling the vendor subledger to the general ledger for Accounts Payable ensures that your liabilities in the GL accurately match the underlying vendor transactions in the subledger. Discrepancies may raise due to timing issues, unposted transactions, or incorrect configurations.  Perform reconciliation monthly or more frequently to catch discrepancies early. Periodically review and update posting profiles, workflows, and currency revaluation setups. Ensure transactions are recorded in the correct periods to avoid timing issues.

#### Reconcile the vendor subledger to the general ledger in Dynamics 365 Finance (90.60.040.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Inquiries and reports > Ledger reconciliation report
- Menu item: $mi=VendLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the vendor (AP) reconciliation report to compare the accounts payable subledger with the ledger control accounts.

Test cases:

- `90.60.040.200.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.200.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the vendor subledger to the ledger (Accounts payable) in Dynamics 365 Business Central (90.60.040.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the vendor subledger to the ledger (Accounts payable)

### Reconcile the inventory subledger to the ledger in Dynamics 365 Finance (90.60.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Finance
- Menu path: Cost management > Inquiries and reports > Inventory value reports > Inventory value
- Menu item: $mi=InventValueReport
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciliation of the inventory subledger with the inventory GL accounts ensures that the inventory balances in the GL match the underlying transactional data in the subledger. This process helps identify discrepancies caused by timing differences, misconfigurations, or posting errors.  Reconcile monthly to avoid accumulating discrepancies. Regularly to review inventory adjustments to ensure accuracy. Maintain an audit trail for all adjustments made during reconciliation.

#### Configure inventory value reports in Dynamics 365 Supply Chain Management (90.60.040.300.020)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Supply Chain Management
- Menu path: Cost management > Inventory accounting policies setup > Inventory value reports
- Menu item: &mi=Display:InventValueReportSetup
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/supply-chain/cost-management/inventory-value-report-storage

Configure and maintain Cost management > Inventory accounting policies setup > Inventory value reports for the parent scenario.

Test cases:

- `90.60.040.300.020.100` Create an inventory value report header — From the Dynamics 365 home page, open Cost management > Inventory accounting policies setup > Inventory value reports. Create a header with the approved unique @inventoryValueReportId and descriptive @inventoryValueReportName. Save the header before opening General, Columns and Rows, so their remaining fields become available.
- `90.60.040.300.020.200` View inventory value report configuration — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.300.020.300` Update inventory value report configuration — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.300.020.400` Delete inventory value report configuration — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.300.020.500` Copy inventory value report configuration — Test type: Copy. Starts from the Dynamics 365 home page; each step is one click.

#### Reconcile the inventory subledger to the general ledger in Dynamics 365 Finance (90.60.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cost management
- Products: Finance
- Menu path: Cost management > Inquiries and reports > Inventory value reports > Inventory value
- Menu item: $mi=InventValueReport
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the inventory value / reconciliation report to compare inventory subledger values with the inventory ledger accounts.

Test cases:

- `90.60.040.300.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.300.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the inventory subledger to the ledger in Dynamics 365 Business Central (90.60.040.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the inventory subledger to the ledger

### Reconcile the production subledger to the ledger in Dynamics 365 Finance (90.60.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Inquiries and reports > Reconciliation
- Menu item: $mi=ProdLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciling the production subledger with the general ledger ensures that the costs and inventory movements associated with production orders are accurately reflected in the financial record. Discrepancies can occur due to timing differences, misconfigurations, or unposted transactions. Track costs associated with ongoing production orders. Record completed inventory from production. Ensure accurate setup of cost categories and rate for labor, overhead, materials. Synchronize production subledger and GL cut-off dates to avoid timing mismatches.

#### Reconcile the production subledger to the general ledger in Dynamics 365 Finance (90.60.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Production control
- Products: Finance
- Menu path: Production control > Inquiries and reports > Reconciliation
- Menu item: $mi=ProdLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the production reconciliation report to compare production order costs (WIP) with the production ledger accounts.

Test cases:

- `90.60.040.400.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.400.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the production subledger to the ledger in Dynamics 365 Business Central (90.60.040.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the production subledger to the ledger

### Reconcile the project subledger to the ledger in Dynamics 365 Finance (90.60.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Finance
- Menu path: Project management and accounting > Inquiries and reports > Reconciliation
- Menu item: $mi=ProjLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciling the project subledger with the general ledger ensures that project costs, revenues, and work in progress (WIP)are accurately reflected in financial accounts. This process helps detect and resolve discrepancies due to timing issues, posting errors, or incorrect configurations. Schedule and automate reconciliation reports to streamline the process. Validate that all project-related workflow (e.g., approvals, postings) are completed.

#### Reconcile the project subledger to the general ledger in Dynamics 365 Finance (90.60.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Project management and accounting
- Products: Finance
- Menu path: Project management and accounting > Inquiries and reports > Reconciliation
- Menu item: $mi=ProjLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the project reconciliation report to compare project cost, revenue, and WIP with the project ledger accounts.

Test cases:

- `90.60.040.500.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.500.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the project subledger to the ledger in Dynamics 365 Business Central (90.60.040.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the project subledger to the ledger

### Reconcile the purchase subledger to the ledger in Dynamics 365 Finance (90.60.040.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Inquiries and reports > Reconciliation
- Menu item: $mi=PurchLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciling the purchase ledger (AP subledger) with the general ledger (GL) ensure that accounts payable balances and transactions are accurately reflected in financial records. This process is critical for maintaining financial accuracy and identifying discrepancies caused by timing issues, posting errors, or misconfigurations.  Perform regular reconciliations to prevent large discrepancies. Ensure AP and finance teams understand the reconciliation process. Ensure all AP transactions are posted before period-end closing.

#### Reconcile the purchase subledger to the general ledger in Dynamics 365 Finance (90.60.040.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Procurement and sourcing
- Products: Finance
- Menu path: Procurement and sourcing > Inquiries and reports > Reconciliation
- Menu item: $mi=PurchLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the purchase reconciliation report to compare received-not-invoiced and purchase accruals with the ledger accounts.

Test cases:

- `90.60.040.600.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.600.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the purchase subledger to the ledger in Dynamics 365 Business Central (90.60.040.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the purchase subledger to the ledger

### Reconcile the sales subledger to the ledger in Dynamics 365 Finance (90.60.040.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Finance
- Menu path: Sales and marketing > Inquiries and reports > Reconciliation
- Menu item: $mi=SalesLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciling the sales ledger (AR) with the general ledger (GL) ensures that accounts receivable balances and transactions are correctly reflected in financial in financial records. This process is crucial for identifying discrepancies caused by timing issues, posting errors, or incorrect configurations. Ensure AR and finance teams understand reconciliation process. Ensure sales orders, invoices, and payments follow proper approval workflows. Reconcile and close AR periods promptly to avoid mismatches.

#### Reconcile the sales subledger to the general ledger in Dynamics 365 Finance (90.60.040.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Sales and marketing
- Products: Finance
- Menu path: Sales and marketing > Inquiries and reports > Reconciliation
- Menu item: $mi=SalesLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the sales reconciliation report to compare sales/AR postings with the ledger control accounts.

Test cases:

- `90.60.040.700.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.700.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the sales subledger to the ledger in Dynamics 365 Business Central (90.60.040.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the sales subledger to the ledger

### Reconcile the service subledger to the ledger in Dynamics 365 Finance (90.60.040.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Service management
- Products: Finance
- Menu path: Service management > Inquiries and reports > Reconciliation
- Menu item: $mi=ServiceLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconciliation ensure that the transactions recorded in the service subledger match the amounts posted to the general ledger. Service subledger reconciliation involves comparing transactions in the service module (e.g. contracts, work orders, or service invoices) with postings in the general ledger. This ensures the integrity of financial data and helps identify discrepancies. Confirm all service-related transactions (e.g. contracts, billings) for the period posted. Determine the main accounts in the general ledger associated with service subledger. This may include, Service revenue accounts, differed revenue accounts and cost service accounts.

#### Reconcile the service subledger to the general ledger in Dynamics 365 Finance (90.60.040.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Service management
- Products: Finance
- Menu path: Service management > Inquiries and reports > Reconciliation
- Menu item: $mi=ServiceLedgerReconciliation
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the service reconciliation report to compare service revenue and cost postings with the ledger accounts.

Test cases:

- `90.60.040.800.100.100` Run the reconciliation report — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.040.800.100.200` View the reconciliation results — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Reconcile the service subledger to the ledger in Dynamics 365 Business Central (90.60.040.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reconcile the service subledger to the ledger

### Review reconciliation breaks and exceptions with Copilot Cowork (90.60.040.900)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins
https://learn.microsoft.com/microsoft-365/copilot/cowork/

Accountants use Copilot Cowork with the Accounting for Cowork plugin to compare balances across ledgers, subledgers, and bank statements, identify reconciliation breaks, and investigate likely causes. Cowork returns a focused exception list with explanations that the team reviews before posting any adjustments.

### Reconcile subledgers to the ledger using Account Reconciliation Agent in Dynamics 365 Finance (90.60.040.910)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/general-ledger/account-reconciliation

The Account Reconciliation Agent in Dynamics 365 Finance reconciles the accounts payable, accounts receivable, tax, and bank subledgers to the general ledger on a schedule and surfaces exceptions in the Account reconciliation workspace. The agent suggests an action for each exception, and accountants apply fixes individually or in bulk, with the option to undo actions.

### Reconcile data sets in Excel using the Finance agent in Microsoft 365 Copilot (90.60.040.920)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/copilot/finance/reconcile/reconcile-data

Finance teams use the Finance agent in Microsoft 365 Copilot to reconcile two data sets in Excel, with AI-suggested matching keys and a report that classifies matched, potentially matched, and unmatched transactions. Saved templates let the reconciliation run autonomously on a recurring basis, and a generated summary explains discrepancies for follow-up.

## Revalue currency (90.60.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.8 Prepare trial balance
- Functional area: Business process catalog > Record to report

Adjust open foreign-currency balances (customer, vendor, bank, and main account) to current exchange rates at period end, posting unrealized gains and losses. Process type: Periodic.

### Perform customer open transactions currency revaluations in Dynamics 365 Finance (90.60.060.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=CustExchRateAdjustment
- Functional area: Functional areas > Finance > Accounting > Accounting

Currency revaluation updates the value of open transactions in foreign currencies to reflect the current exchange rates. Adjust open customer transactions (e.g. invoices, payments) denominated in foreign currencies to match the current exchange rate. The system calculates unrealized gains or losses and posts them to the general ledger. Ensure exchange rates are updated in general ledge. Ensure the fiscal period is open to allow revaluation postings. At the end of the reporting period, these postings are reversed if necessary.

#### Run foreign currency revaluation for customer transactions in Dynamics 365 Finance (90.60.060.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts receivable
- Products: Finance
- Menu path: Accounts receivable > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=CustExchRateAdjustment
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the foreign currency revaluation for open customer (accounts receivable) transactions denominated in foreign currencies.

Test cases:

- `90.60.060.100.100.100` Run the foreign currency revaluation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.100.100.200` View the revaluation history — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.100.100.300` Reverse a foreign currency revaluation run — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain foreign currency revaluation automation in Dynamics 365 Finance (90.60.060.100.110)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Accounts receivable > Periodic tasks > Foreign currency revaluation automation
- Menu item: &mi=Display:CustExchRateAdjAutomationScheduleSeries
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the Process automations page to maintain the setup captured for Accounts receivable > Periodic tasks > Foreign currency revaluation automation. The cached form profile supplies the available buttons, tabs, fields, and menu navigation for this system process.

Test cases:

- `90.60.060.100.110.100` View foreign currency revaluation automation — Validate that a user can view foreign currency revaluation automation using the profile-grounded Process automations page.

### Perform customer open transactions currency revaluations in Dynamics 365 Business Central (90.60.060.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Perform customer open transactions currency revaluations

### Perform vendor open transactions currency revaluation in Dynamics 365 Finance (90.60.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=VendExchRateAdjustment
- Functional area: Functional areas > Finance > Accounting > Accounting

Currency revaluation for vendor open transactions updates the value of outstanding payable in foreign currencies to reflect the current exchange rate. This process calculates unrealized gains or losses, which are posted to the general ledger. Ensure that exchange rates are updated in general ledger. The fiscal period must be open to allow revaluation postings. For large volumes of transactions, consider scheduling the revaluation process as batch job.

#### Run foreign currency revaluation for vendor transactions in Dynamics 365 Finance (90.60.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=VendExchRateAdjustment
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the foreign currency revaluation for open vendor (accounts payable) transactions denominated in foreign currencies.

Test cases:

- `90.60.060.200.100.100` Run the foreign currency revaluation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.200.100.200` View the revaluation history — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.200.100.300` Reverse a foreign currency revaluation run — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

### Perform vendor open transactions currency revaluation in Dynamics 365 Business Central (90.60.060.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Perform vendor open transactions currency revaluation

### Perform bank balance currency revaluation in Dynamics 365 Finance (90.60.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=BankExchAdj
- Functional area: Functional areas > Finance > Accounting > Accounting

Bank balance currency revaluation adjust the balances of bank revaluation adjusts the balances of bank accounts denominated in foreign currencies to reflect the current exchange rates. This process ensures accurate financial reporting by recognizing unrealized gains or losses in the general ledger. Ensure exchange rates are updated in general ledger before running the revaluation. For high transactions volumes, schedule the revaluation processes as batch job for efficiency. Perform currency revaluation regularly (e.g., monthly, quarterly) to ensure accurate financial reporting.

#### Run foreign currency revaluation for bank balances in Dynamics 365 Finance (90.60.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=BankExchAdj
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the foreign currency revaluation for bank accounts denominated in foreign currencies.

Test cases:

- `90.60.060.300.100.100` Run the foreign currency revaluation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.300.100.200` View the revaluation history — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.300.100.300` Reverse a foreign currency revaluation run — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain foreign currency revaluation in Dynamics 365 Finance (90.60.060.300.410)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Periodic tasks > Foreign currency revaluation
- Menu item: BankCurrencyRevalHistory
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the cached Foreign currency revaluation form profile to maintain foreign currency revaluation in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.60.060.300.410.100` Update foreign currency revaluation — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Update foreign currency revaluation. Do not infer continuation beyond captured controls.
- `90.60.060.300.410.200` View foreign currency revaluation — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: View foreign currency revaluation. Do not infer continuation beyond captured controls.
- `90.60.060.300.410.300` Foreign currency revaluation — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Foreign currency revaluation. Do not infer continuation beyond captured controls.
- `90.60.060.300.410.400` Voucher — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Voucher. Do not infer continuation beyond captured controls.
- `90.60.060.300.410.500` Reverse transaction — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Reverse transaction. Do not infer continuation beyond captured controls.

### Perform bank balance currency revaluation in Dynamics 365 Business Central (90.60.060.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Perform bank balance currency revaluation

### Perform main account (GL) currency revaluation in Dynamics 365 Finance (90.60.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=LedgerExchAdj
- Functional area: Functional areas > Finance > Accounting > Accounting

Currency revaluation for the general ledger adjusts the balances of main accounts denominated in foreign currencies to reflect the current exchange rates. This ensures the financial statements accurately represent currency fluctuations. Ensure exchange rates are updated in general ledger before running the revaluation. Ensure the fiscal period is open to allow revaluation postings. For large volumes, schedule the revaluation process as a batch job.

#### Run foreign currency revaluation for main accounts in Dynamics 365 Finance (90.60.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Foreign currency revaluation
- Menu item: $mi=LedgerExchAdj
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the general ledger foreign currency revaluation for main account balances denominated in foreign currencies.

Test cases:

- `90.60.060.400.100.100` Run the foreign currency revaluation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.400.100.200` View the revaluation history — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.060.400.100.300` Reverse a foreign currency revaluation run — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure foreign currency revaluation in Dynamics 365 Finance (90.60.060.400.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Foreign currency revaluation
- Menu item: ForeignCurrencyRevaluation
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Foreign currency revaluation surface to create and configure foreign currency revaluation in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.60.060.400.410.100` Update foreign currency revaluation — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Update foreign currency revaluation. Do not infer continuation beyond captured controls.
- `90.60.060.400.410.200` View foreign currency revaluation — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: View foreign currency revaluation. Do not infer continuation beyond captured controls.
- `90.60.060.400.410.300` Foreign currency revaluation — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Foreign currency revaluation. Do not infer continuation beyond captured controls.
- `90.60.060.400.410.400` Voucher transactions — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Voucher transactions. Do not infer continuation beyond captured controls.
- `90.60.060.400.410.500` Reverse transactions — Prerequisite: open the cached Foreign currency revaluation page and perform one profile-supported objective: Reverse transactions. Do not infer continuation beyond captured controls.

### Perform main account (GL) currency revaluation in Dynamics 365 Business Central (90.60.060.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Perform main account (GL) currency revaluation

## Perform ledger settlements (90.60.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.8 Prepare trial balance
- Functional area: Business process catalog > Record to report

Match offsetting debit and credit ledger transactions for a main account so they clear and the account shows only open items, simplifying reconciliation. Process type: Periodic.

### Perform ledger settlements in Dynamics 365 Finance (90.60.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Ledger settlements
- Menu item: $mi=LedgerTransSettlement
- Functional area: Functional areas > Finance > Accounting > Accounting

Ledger settlement allows you to match and clear transactions within the general ledger, similar to how open transactions are settled in subledgers (e.g. accounts payable or accounts receivable). This process is used to match related transactions, such as accruals and reversals, and to keep the ledger tidy and easy to reconcile.  Use the trial balance or transaction detail inquiries to confirm that he ledger is clean and only open transactions remain. Ensure you have the necessary permissions to perform ledger settlements. If managing large volumes of data, consider using batch processing to filter and mark transactions for settlement.

#### Settle general ledger transactions in Dynamics 365 Finance (90.60.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Ledger settlements
- Menu item: $mi=LedgerTransSettlement
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger settlements page, filter by main account and date range, display transactions, and mark offsetting rows until Difference = 0.00.

Test cases:

- `90.60.070.100.100.100` Settle offsetting ledger transactions — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.070.100.100.200` Review missing settlement accounts — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

### Perform ledger settlements in Dynamics 365 Business Central (90.60.070.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Perform ledger settlements

### Perform ledger settlements for funds in Dynamics 365 Finance (90.60.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Ledger settlements
- Menu item: $mi=LedgerTransSettlement
- Functional area: Functional areas > Finance > Accounting > Accounting

The "Perform ledger settlements for funds" scenario in Dynamics 365 Finance extends the standard ledger settlement functionality to fund accounting environments, where organizations manage multiple funding sources and allocations. This scenario supports the matching of transactions related to specific funds, ensuring that all debits and credits associated with a fund are properly reconciled and cleared. It is particularly relevant for entities that operate with restricted or designated funds, such as non-profits or government agencies, but can also be leveraged by commercial organizations with complex funding structures. The process enhances transparency and accountability by providing detailed tracking of fund-related settlements, supporting compliance with regulatory and reporting requirements. Users can configure settlement rules to align with fund management policies, and generate reports that detail the status of fund settlements across the organization.

#### Settle general ledger transactions for a fund in Dynamics 365 Finance (90.60.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Ledger settlements
- Menu item: $mi=LedgerTransSettlement
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger settlements page, filter by main account, date range, and the fund financial dimension set, then mark offsetting rows until Difference = 0.00.

Test cases:

- `90.60.070.200.100.100` Settle offsetting ledger transactions — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.070.200.100.200` Review missing settlement accounts — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

## Consolidate and eliminate financials (90.60.080.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.7 Perform consolidations and process eliminations
- Functional area: Business process catalog > Record to report

Combine financial results from multiple legal entities into a consolidation company and remove intercompany transactions through elimination rules and manual eliminations to produce consolidated statements. Process type: Periodic.

### Consolidate online in Dynamics 365 Finance (90.60.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Consolidate > Consolidate online
- Menu item: $mi=LedgerConsolidateMenuRedirector
- Functional area: Functional areas > Finance > Accounting > Accounting

Consolidation is the process of combining the financial results of multiple entities into a single. consolidated company to provide an overall financial view. Performing consolidation online allows for real time data aggregation and reporting. Ensure exchange rates are up to date if consolidating entities with different currencies. Configure elimination rules in general ledger and automatically remove intercompany transactions. Validate the accuracy of the consolidation by cross checking against source legal entities.

#### Run an online consolidation in Dynamics 365 Finance (90.60.080.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Consolidate > Consolidate online
- Menu item: $mi=LedgerConsolidateMenuRedirector
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Consolidate online page, run a consolidation for a consolidation company and date range, translating currencies and applying eliminations.

Test cases:

- `90.60.080.100.100.100` Run an online consolidation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.080.100.100.200` Review online consolidation history — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Consolidate online in Dynamics 365 Business Central (90.60.080.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Consolidate online

### Elimination rules in Dynamics 365 Finance (90.60.080.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Elimination rule
- Menu item: $mi=LedgerEliminationRule
- Functional area: Functional areas > Finance > Accounting > Accounting

Elimination rules are used to automate the process of removing intercompany transaction during consolidation to avoid duplicating revenues, expenses, asset, and liabilities. These rules are applied during the consolidation process to ensure the financial statements accurately represent the financial position and performance of the group as single entity. Ensure the consolidation company and source legal entities are setup. ensure the intercompany transactions are properly recorded with consistent accounts or dimensions. Verify that the chart of account and dimensions are correctly aligned or mapped across entities.

#### Create a ledger elimination rule in Dynamics 365 Finance (90.60.080.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Setup > Elimination rule
- Menu item: $mi=LedgerEliminationRule
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger elimination rule page, create an elimination rule with a destination company so intercompany transactions are removed automatically during consolidation.

Test cases:

- `90.60.080.200.100.100` Create an elimination rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.080.200.100.200` View an elimination rule — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.080.200.100.300` Delete an elimination rule — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Elimination rules in Dynamics 365 Business Central (90.60.080.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Elimination rules

### Export consolidations in Dynamics 365 Finance (90.60.080.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Export > Export balances to file
- Menu item: $mi=ConsExportOnline
- Functional area: Functional areas > Finance > Accounting > Accounting

Exporting consolidation allows organizations to share consolidated financial data with external systems or stakeholders. This process can be used to transfer data to another software platform, perform advance reporting, or meet regulatory requirements. Ensure all amounts in the exported file are in the desired reporting currency. Always review exported data for accuracy before submission or sharing. Format the data to meet regulatory or organizational standards n(e.g. IFRS, GAAP).

#### Export consolidation balances to a file in Dynamics 365 Finance (90.60.080.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Export > Export balances to file
- Menu item: $mi=ConsExportOnline
- Functional area: Functional areas > Finance > Accounting > Accounting

On the export balances page, export consolidated ledger balances to a file in the required reporting currency.

Test cases:

- `90.60.080.300.100.100` Export consolidation balances — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Export consolidations in Dynamics 365 Business Central (90.60.080.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Export consolidations

### Import consolidations in Dynamics 365 Finance (90.60.080.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Import > Import from file
- Menu item: $mi=ConsImportOnline
- Functional area: Functional areas > Finance > Accounting > Accounting

Importing consolidations involves transferring consolidated financial data from external system or entities or entities into a designated consolidation company. This is useful for multi-national organizations consolidating financial data from different systems or for integrating with external financial tools. Streamlines process od consolidating data from multiple sources. Reduce manual data entry and errors. Facilitates timely and accurate financial reporting.

#### Import consolidation balances from a file in Dynamics 365 Finance (90.60.080.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Import > Import from file
- Menu item: $mi=ConsImportOnline
- Functional area: Functional areas > Finance > Accounting > Accounting

On the import balances page, import consolidated ledger balances from an external file into the consolidation company.

Test cases:

- `90.60.080.400.100.100` Import consolidation balances — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Import consolidations in Dynamics 365 Business Central (90.60.080.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Import consolidations

### Manual eliminations in Dynamics 365 Finance (90.60.080.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Eliminations > Eliminations
- Menu item: $mi=LedgerEliminationProcess
- Functional area: Functional areas > Finance > Accounting > Accounting

Manual eliminations are necessary when consolidating financial data across multiple legal entities and you need to adjust or remove intercompany transactions, such as intercompany sales, purchase, or loans, that have been recorded within those entities. These eliminations ensure that the consolidation results do not double count or inaccurately reflect intra-group transactions. Manual eliminations allow for precise adjustments to eliminate specific intercompany transactions that may not be handed automatically.  This process provides more control over elimination process, especially in complex transactions or one-off eliminations. You can adjust eliminations at any point in the consolidation cycle to reflect the necessary adjustment.

#### Process a manual elimination journal in Dynamics 365 Finance (90.60.080.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Consolidations
- Products: Finance
- Menu path: Consolidations > Eliminations > Eliminations
- Menu item: $mi=LedgerEliminationProcess
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Eliminations page, create and post a manual elimination journal in the consolidation company using an elimination rule.

Test cases:

- `90.60.080.500.100.100` Create a manual elimination journal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Manual eliminations in Dynamics 365 Business Central (90.60.080.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Manual eliminations

## Prepare financial statements (90.60.090.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 9.3.2.8 Prepare trial balance
- Functional area: Business process catalog > Record to report

Design, generate, and distribute financial statements (balance sheet, income statement, trial balance, cash flow) using Financial Reporter, Electronic reporting, Power BI, and Business Performance Analytics. Process type: Analytical.

### Analyze financial results in Dynamics 365 Finance (90.60.090.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

This Scenario involves leveraging Dynamics 365 Finance to review, interpret, and analyze financial data captured throughout the accounting period. Users access dashboards, reports, and analytics tools to assess profitability, cost centers, variances, and trends. The system supports drill-down capabilities, enabling finance teams to investigate anomalies and ensure financial integrity before statement preparation.

#### Produce and analyze financial statements via Financial Reporter in Dynamics 365 Finance (90.60.090.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Financial reports page, select a report definition (for example Balance Sheet or Income Statement), generate it, and open the version to analyze results.

Test cases:

- `90.60.090.100.100.100` Generate a financial statement — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.090.100.100.200` View a generated report version — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.090.100.100.300` Export a financial statement — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

### Prepare financial statements in Dynamics 365 Business Central (90.60.090.101)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Prepare financial statements

### Use electronic reporting to generate a financial statement with Dynamics 365 Finance (90.60.090.150)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Configurations
- Menu item: $mi=ERConfigurations
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Electronic Reporting (ER) in Dynamics 365 finance and operations apps enables the design and generation of financial statements in various formats (Excel, PDF, XML) to meet statutory, management, and external reporting requirements. ER allows for flexible mapping of data sources and supports localization and regulatory compliance.

#### Generate a financial statement using Electronic reporting in Dynamics 365 Finance (90.60.090.150.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Electronic reporting > Configurations
- Menu item: $mi=ERConfigurations
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Electronic reporting configurations page, run an ER format configuration to generate a financial statement in the required format.

Test cases:

- `90.60.090.150.100.100` Run an Electronic reporting format — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure financial reason in Dynamics 365 Finance (90.60.090.150.810)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: Organization administration
- Products: Finance
- Menu path: Organization administration > Setup > Financial reasons
- Menu item: Reasons
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Maintain financial reason codes and default comments for the applicable account contexts.

Test cases:

- `90.60.090.150.810.100` Create financial reason — Prerequisite: open the cached Financial reasons page and perform one profile-supported objective: Create financial reason. Do not infer continuation beyond captured controls.
- `90.60.090.150.810.200` Delete financial reason — Prerequisite: open the cached Financial reasons page and perform one profile-supported objective: Delete financial reason. Do not infer continuation beyond captured controls.

### Export data to a third party tax preparer in Dynamics 365 Finance (90.60.090.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Ledger > Export financial data
- Menu item: $mi=LedgerExportFinancialData
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

This Scenario covers the extraction and export of financial data from Dynamics 365 finance and operations apps to external tax preparation systems or consultants. The process typically involves mapping required data fields, ensuring compliance, and securely transmitting data in standardized formats.

#### Export financial data for a third-party tax preparer in Dynamics 365 Finance (90.60.090.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Ledger > Export financial data
- Menu item: $mi=LedgerExportFinancialData
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Export the required ledger and tax data to a standardized file for transmission to an external tax preparer.

Test cases:

- `90.60.090.200.100.100` Export financial data for tax preparation — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

### Export data to a third party tax preparer in Dynamics 365 Business Central (90.60.090.201)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Export data to a third party tax preparer

### Design financial statements using Financial Reporter with Dynamics 365 Finance (90.60.090.300)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Financial Reporter is a built-in tool in Dynamics 365 finance and operations apps for designing, customizing, and generating financial statements. It supports flexible row and column definitions, formatting, and drill-down to transaction details, enabling tailored reporting for different audiences.

#### Design a financial statement definition in Financial Reporter in Dynamics 365 Finance (90.60.090.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Financial reports page, create or edit a report definition in the Financial Reporter designer (row, column, and tree definitions).

Test cases:

- `90.60.090.300.100.100` Create a financial report definition — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.090.300.100.200` Edit a financial report definition — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Design financial statements using Financial Reporter with Dynamics 365 Business Central (90.60.090.301)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Design financial statements using Power BI with Dynamics 365 Finance (90.60.090.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Power BI (external) > Get data > Dynamics 365 Finance
- Menu item: $mi=PowerBIDesign
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Power BI integration enables advanced visualization and interactive reporting of financial data from Dynamics 365 finance and operations apps. Users can design custom dashboards, KPIs, and financial statements, supporting real-time analytics and decision-making.

#### Design a financial statement in Power BI in Dynamics 365 Finance (90.60.090.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Power BI (external) > Get data > Dynamics 365 Finance
- Menu item: $mi=PowerBIDesign
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

In Power BI, connect to Dynamics 365 Finance data and design a financial statement report or dashboard.

Test cases:

- `90.60.090.400.100.100` Design a Power BI financial statement — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

### Design financial statements using Power BI with Dynamics 365 Business Central (90.60.090.401)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Design financial statements using Business Performance Analytics (BPA) in Dynamics 365 Finance (90.60.090.500)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Business Performance Analytics (external) > Reports > New report
- Menu item: $mi=BPADesign
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Business Performance Analytics (BPA) provides advanced analytics and reporting capabilities within Dynamics 365 finance and operations apps, supporting the design of financial statements, performance dashboards, and KPI tracking.

#### Design a financial statement in Business Performance Analytics in Dynamics 365 Finance (90.60.090.500.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Business Performance Analytics (external) > Reports > New report
- Menu item: $mi=BPADesign
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

In Business Performance Analytics, design a financial statement report or dashboard over the curated finance data model.

Test cases:

- `90.60.090.500.100.100` Design a BPA financial statement — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

### Schedule financial statement to generate in Financial Reporter with Dynamics 365 Finance (90.60.090.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

This Scenario involves automating the generation of financial statements by scheduling report runs in Financial Reporter. Users can set up recurring schedules to ensure timely availability of statements for review and distribution.

#### Schedule a financial statement to generate in Financial Reporter in Dynamics 365 Finance (90.60.090.600.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Financial reports page, set a recurring schedule so a report definition is generated automatically on a cadence.

Test cases:

- `90.60.090.600.100.100` Schedule a recurring report generation — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Schedule financial statement to generate in Financial Reporter with Dynamics 365 Business Central (90.60.090.601)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Run a financial statement report ad hoc in Financial Reporter with Dynamics 365 Finance (90.60.090.700)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Users can generate financial statements on demand using Financial Reporter, supporting ad hoc analysis and reporting needs for management, audit, or compliance purposes.

#### Run a financial statement report ad hoc in Financial Reporter in Dynamics 365 Finance (90.60.090.700.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Financial reports
- Menu item: $mi=FinancialReports
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

On the Financial reports page, select a report definition and generate it on demand for immediate review.

Test cases:

- `90.60.090.700.100.100` Generate a report on demand — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

### Run a financial statement report ad hoc in Financial Reporter with Dynamics 365 Business Central (90.60.090.701)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Use Power BI to view financial statements in Dynamics 365 Finance (90.60.090.800)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Power BI (external) > Workspace > Financial statements
- Menu item: $mi=PowerBIView
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

Power BI provides interactive, real-time visualization of financial statements sourced from Dynamics 365 finance and operations apps, supporting dynamic analysis and decision-making.

#### View financial statements in Power BI in Dynamics 365 Finance (90.60.090.800.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: Power BI (external) > Workspace > Financial statements
- Menu item: $mi=PowerBIView
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

In Power BI, open a published financial statement report to view and interact with the results.

Test cases:

- `90.60.090.800.100.100` View a Power BI financial statement — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Use Power BI to view financial statements in Dynamics 365 Business Central (90.60.090.801)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Complete three-statement financial templates with Finance for Cowork (90.60.090.900)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins

Finance teams use Copilot Cowork with the Finance for Cowork plugin to complete existing income statement, balance sheet, and cash flow model templates from the financial data they provide. Cowork fills in the linked statements while preserving the template layout, and the team reviews the results before sharing them.

## Prepare statutory financial reports (90.60.095.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- APQC: 9.3.2.8 Prepare trial balance
- Functional area: Business process catalog > Record to report

Dynamics 365 finance and operations apps provides tools for preparing financial statements such as balance sheets, income statements, and cash flow statements. The Financial Reporter module enables users to design, generate, and distribute statements, supporting compliance and audit requirements. Statements can be exported for external reporting and integrated with other systems.

### Process 1099s in Dynamics 365 Finance (90.60.095.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

### Process 1099 transactions for multiple legal entities in Dynamics 365 Finance using Avantiico's AMCS Solution (90.60.095.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounts payable > Supplier management
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Treat many legal entities as 1 when calculating and preparing 1099s for printing or submission to the IRS using Avantiico's AMCS Solution.  This is applicable when US-based legal entities in D365 share a tax ID number but are represented as separate legal entities for operational purposes.

### Process 1099s in Dynamics 365 Business Central (90.60.095.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Financial planning and analysis > Financial analysis

## Close periods (90.60.100.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 9.3.4.7 Produce regulatory reports
- Functional area: Business process catalog > Record to report

Lock financial modules and set fiscal period status (Open, On hold, Closed) after all transactions are posted and reconciled, restricting module access and completing year-end processes. Process type: Periodic.

### Close periods in Dynamics 365 Finance (90.60.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: $mi=LedgerCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

Close periods ia critical step in the financial period end process. It ensures that all transactions for specific period are completed, verified, and locked, preventing any further changes to the financial data. This helps in maintain accurate financial reporting and ensures that accounting periods are finalized correctly. Ensure all transactions are posted (e.g. General Ledger, Accounts Payable, Accounts Receivable, Inventory). All necessary subledger reconciliation are complete. If required, perform currency revaluation for the period. Ensure any required accrual or deferral transactions have been posted. Ensure no pending or unposted transactions in the period.

#### Set a fiscal period status to Closed in Dynamics 365 Finance (90.60.100.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: $mi=LedgerCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger calendars page, set the fiscal period status to Closed for the legal entity to lock the period.

Test cases:

- `90.60.100.100.100.100` Set the period status to Closed — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.100.100.100.200` View the period status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.100.100.100.300` Bulk update period status across legal entities — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain ledger calendars in Dynamics 365 Finance (90.60.100.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: LedgerCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Ledger calendars surface to perform the profile-supported setup and maintenance actions for ledger calendars. Steps stay within cached form controls and stop at any uninspected continuation boundary.

Test cases:

- `90.60.100.100.310.100` Update period status for ledger calendars — From the Dynamics 365 home page, open Ledger calendars and select the approved Calendar, Fiscal year, period and legal entities. Update only the approved period status using the named action and documented dialog choices. Do not infer a generic update of read-only calendar dates.
- `90.60.100.100.310.200` Update module access for ledger calendars — From the Dynamics 365 home page, open Ledger calendars and select the approved Calendar, Fiscal year, period and legal entities. Update only the approved module access using the named action and documented dialog choices. Do not infer a generic update of read-only calendar dates.
- `90.60.100.100.310.300` View ledger calendar dates — Review the selected ledger calendar and fiscal year's displayed dates without editing them. Calendar description, Start date and End date are read-only in the captured header.

#### Create and configure ledger calendar in Dynamics 365 Finance (90.60.100.100.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: LedgerCalendar_3
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Ledger calendars surface to create and configure ledger calendar in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.60.100.100.410.100` Update ledger calendar — Prerequisite: open the cached Ledger calendars page and perform one profile-supported objective: Update ledger calendar. Do not infer continuation beyond captured controls.
- `90.60.100.100.410.200` Update period status — Prerequisite: open the cached Ledger calendars page and perform one profile-supported objective: Update period status. Do not infer continuation beyond captured controls.
- `90.60.100.100.410.300` Update module access — Prerequisite: open the cached Ledger calendars page and perform one profile-supported objective: Update module access. Do not infer continuation beyond captured controls.

#### Create and maintain closing sheets in Dynamics 365 Finance (90.60.100.100.810)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Period close > Closing period adjustments
- Menu item: LedgerClosingSheet
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Closing period adjustments surface to create and maintain closing-sheet header values. The configuration rows do not invoke Post because posting belongs to the period-close execution process.

Test cases:

- `90.60.100.100.810.100` Create a closing sheet — Verify one concrete objective: create a closing sheet using only captured controls and fields.
- `90.60.100.100.810.200` Update a closing sheet — Verify one concrete objective: update a closing sheet using only captured controls and fields.

#### Create and maintain financial period closing schedules in Dynamics 365 Finance (90.60.100.100.820)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Period close > Financial period close configuration
- Menu item: LedgerPeriodCloseConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Financial period close configuration Closing schedules tab to create and maintain the related setup records and verify values in the captured grid.

Test cases:

- `90.60.100.100.820.100` Create and maintain financial period closing schedules — Verify one concrete objective: maintain Closing schedules in financial period close configuration.

#### Create and maintain financial period close templates and tasks in Dynamics 365 Finance (90.60.100.100.830)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Period close > Financial period close configuration
- Menu item: LedgerPeriodCloseConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Financial period close configuration Templates tab to create and maintain the related setup records and verify values in the captured grid.

Test cases:

- `90.60.100.100.830.100` Create and maintain financial period close templates and tasks — Verify one concrete objective: maintain Templates in financial period close configuration.

#### Create and maintain financial period close calendars in Dynamics 365 Finance (90.60.100.100.840)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Period close > Financial period close configuration
- Menu item: LedgerPeriodCloseConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Financial period close configuration Calendars tab to create and maintain the related setup records and verify values in the captured grid.

Test cases:

- `90.60.100.100.840.100` Create and maintain financial period close calendars — Verify one concrete objective: maintain Calendars in financial period close configuration.

#### Create and maintain financial period close task areas in Dynamics 365 Finance (90.60.100.100.850)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Period close > Financial period close configuration
- Menu item: LedgerPeriodCloseConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Financial period close configuration Task areas tab to create and maintain the related setup records and verify values in the captured grid.

Test cases:

- `90.60.100.100.850.100` Create and maintain financial period close task areas — Verify one concrete objective: maintain Task areas in financial period close configuration.

#### Assign resources and roles for financial period close in Dynamics 365 Finance (90.60.100.100.860)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Period close > Financial period close configuration
- Menu item: LedgerPeriodCloseConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Financial period close configuration Resources tab to create and maintain the related setup records and verify values in the captured grid.

Test cases:

- `90.60.100.100.860.100` Assign resources and roles for financial period close — Verify one concrete objective: maintain Resources in financial period close configuration.

#### Create and maintain financial period close roles in Dynamics 365 Finance (90.60.100.100.870)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Period close > Financial period close configuration
- Menu item: LedgerPeriodCloseConfiguration
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Financial period close configuration Closing roles tab to create and maintain the related setup records and verify values in the captured grid.

Test cases:

- `90.60.100.100.870.100` Create and maintain financial period close roles — Verify one concrete objective: maintain Closing roles in financial period close configuration.

### Close periods in Dynamics 365 Business Central (90.60.100.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Close periods ia critical step in the financial period end process. It ensures that all transactions for specific period are completed, verified, and locked, preventing any further changes to the financial data. This helps in maintain accurate financial reporting and ensures that accounting periods are finalized correctly. Ensure all transactions are posted (e.g. General Ledger, Accounts Payable, Accounts Receivable, Inventory). All necessary subledger reconciliation are complete. If required, perform currency revaluation for the period. Ensure any required accrual or deferral transactions have been posted. Ensure no pending or unposted transactions in the period.

### Prevent transactions in one module in Dynamics 365 Finance (90.60.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: $mi=LedgerCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

To prevent transactions in specific module, you can use several approaches depending on the exact requirements and the level of restrictions you need. These restrictions can be applied for various reasons such as preventing new transactions during period-end close, limiting user actions in a module, or enforcing control over specific processes.  Restricting access to module or disabling transaction capabilities can impact business operations. Ensure the appropriate stakeholders are informed. Regulatory audit and review user access and permissions to ensure that your restrictions are functionating as intended and that no unauthorized transactions are posted.

#### Restrict module access for a fiscal period in Dynamics 365 Finance (90.60.100.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: $mi=LedgerCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger calendars page, use Update module access to restrict which modules can post into a fiscal period during close.

Test cases:

- `90.60.100.200.100.100` Restrict access for a module — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.100.200.100.200` View module access for the period — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Put a period on hold in Dynamics 365 Finance (90.60.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: $mi=LedgerCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

Putting a period on hold ensures that no transactions can be posted to that period. This can be useful when you want to temporarily prevent posting dure to reasons like pending adjustments, pending reconciliation, or other tasks that need to be completed before allowing new transactions. By putting a period on hold, you can control when and how transactions are recorded for that period. Ensure that any changes to periods are documented and comply with internal control policies. Always communicate with the team about the status of the period, especially if you are enforcing a "hold" due to a specific requirement.

#### Set a fiscal period status to On hold in Dynamics 365 Finance (90.60.100.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Ledger calendars
- Menu item: $mi=LedgerCalendars
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger calendars page, set the fiscal period status to On hold for the legal entity to temporarily block posting.

Test cases:

- `90.60.100.300.100.100` Set the period status to On hold — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.100.300.100.200` View the period status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.60.100.300.100.300` Bulk update period status across legal entities — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Put a period on hold in Dynamics 365 Business Central (90.60.100.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Putting a period on hold ensures that no transactions can be posted to that period. This can be useful when you want to temporarily prevent posting dure to reasons like pending adjustments, pending reconciliation, or other tasks that need to be completed before allowing new transactions. By putting a period on hold, you can control when and how transactions are recorded for that period. Ensure that any changes to periods are documented and comply with internal control policies. Always communicate with the team about the status of the period, especially if you are enforcing a "hold" due to a specific requirement.

### Complete closing entries for fund accounting in Dynamics 365 Finance (90.60.100.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Fiscal year close > Fund closing entries
- Menu item: $mi=FundClosingEntries
- Functional area: Functional areas > Finance > Accounting > Accounting

Completing closing entries for fund accounting involves posting final adjustments and transfers to ensure that all funds are accurately represented at period end. Dynamics 365 finance and operations apps supports fund accounting through configurable chart of accounts, dimensions, and workflows, enabling organizations to manage restricted and unrestricted funds, and to comply with regulatory requirements.

#### Complete closing entries for fund accounting in Dynamics 365 Finance (90.60.100.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Fiscal year close > Fund closing entries
- Menu item: $mi=FundClosingEntries
- Functional area: Functional areas > Finance > Accounting > Accounting

Post the fund closing entries (adjustments and transfers) required to finalize fund balances at period end.

Test cases:

- `90.60.100.400.100.100` Post fund closing entries — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Carry forward open purchase order encumbrances in Dynamics 365 Finance (90.60.100.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Year-end close > Purchase order encumbrance year-end process
- Menu item: $mi=POEncumbranceCarryForward
- Functional area: Functional areas > Operations > Procurement > Procurement

Carrying forward open purchase order encumbrances ensures that commitments from one period are accurately reflected in the next. Dynamics 365 finance and operations apps automates the process of rolling forward encumbrances, maintaining visibility into outstanding obligations and supporting budgetary control.

#### Carry forward open purchase order encumbrances in Dynamics 365 Finance (90.60.100.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Year-end close > Purchase order encumbrance year-end process
- Menu item: $mi=POEncumbranceCarryForward
- Functional area: Functional areas > Operations > Procurement > Procurement

Run the year-end process that carries open purchase order encumbrances forward into the new fiscal year.

Test cases:

- `90.60.100.500.100.100` Carry forward open PO encumbrances — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Make year end adjustments in Dynamics 365 Finance (90.60.100.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable
- Functional area: Functional areas > Finance > Accounting > Accounting

Year end adjustments in Dynamics 365 finance and operations apps involve posting entries to account for accruals, deferrals, and other adjustments required to accurately reflect financial position at year end. The system supports automated and manual adjustments, with workflows for review and approval, ensuring compliance with accounting standards.

#### Make year-end adjustments in Dynamics 365 Finance (90.60.100.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable
- Functional area: Functional areas > Finance > Accounting > Accounting

Post year-end adjustment journals (accruals, deferrals, reclassifications) in an adjustment posting layer.

Test cases:

- `90.60.100.600.100.100` Post year-end adjustment journal — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Make year end adjustments in Dynamics 365 Business Central (90.60.100.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Other year end processes in Dynamics 365 Finance (90.60.100.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Year-end close
- Menu item: $mi=YearEndCloseChecklist
- Functional area: Functional areas > Finance > Accounting > Accounting

Other year end processes may include reconciliations, reporting, and compliance activities required to finalize the fiscal year. Dynamics 365 finance and operations apps provides tools for managing these processes, including automated checklists, reporting, and integration with external systems.

#### Complete other year-end processes in Dynamics 365 Finance (90.60.100.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Year-end close
- Menu item: $mi=YearEndCloseChecklist
- Functional area: Functional areas > Finance > Accounting > Accounting

Work through the remaining year-end checklist items (reconciliations, reporting, compliance) to finalize the fiscal year.

Test cases:

- `90.60.100.700.100.100` Complete year-end checklist — Test type: Analyze. Starts from the Dynamics 365 home page; each step is one click.

### Other year end processes in Dynamics 365 Business Central (90.60.100.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Roll balances forward in Dynamics 365 Finance (90.60.100.800)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Fiscal year close > Year-end close
- Menu item: $mi=LedgerFiscalYearClose
- Functional area: Functional areas > Finance > Accounting > Accounting

Rolling balances forward ensures that ending balances from one period become the opening balances for the next. Dynamics 365 finance and operations apps automates this process, maintaining continuity and accuracy in financial records, and supporting audit and reporting requirements.

#### Roll balances forward in Dynamics 365 Finance (90.60.100.800.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Periodic tasks > Fiscal year close > Year-end close
- Menu item: $mi=LedgerFiscalYearClose
- Functional area: Functional areas > Finance > Accounting > Accounting

Run the fiscal year close (year-end close) so ending balances become the opening balances of the new fiscal year.

Test cases:

- `90.60.100.800.100.100` Run the year-end close (roll balances forward) — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

#### Validate a year-end close template in Dynamics 365 Finance (90.60.100.800.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Year-end close template setup
- Menu item: &mi=Display:LedgerFiscalCloseGroup
- Functional area: Functional areas > Finance > Accounting > Accounting

Validate the integrity of year-end close template dimension rules before balances are rolled forward. Ask which dimensions are carried forward or replaced, how retained earnings are assigned, and which legal entities share a fiscal calendar; listen for cross-company exceptions and recurring close adjustments.

Test cases:

- `90.60.100.800.200.100` Validate year-end close template data integrity — Test type: Named action. Invoke the exact Validate data integrity action from the captured template surface.

#### Create and configure a year-end close template in Dynamics 365 Finance (90.60.100.800.300)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Year-end close template setup
- Menu item: &mi=Display:LedgerFiscalCloseGroup
- Functional area: Functional areas > Finance > Accounting > Accounting

Create a year-end close template header with an approved unique group name and an existing fiscal calendar. Save and review the saved header before adding legal entities. This setup task does not validate data integrity or run year-end close.

Test cases:

- `90.60.100.800.300.100` Create a year-end close template — Test type: Create. Create only an approved unused template header and assign an existing fiscal calendar. Save, refresh and reselect the header for readback; do not run year-end close.
- `90.60.100.800.300.200` View a year-end close template — Test type: Read. Review an existing template header without changing it.

#### Add legal entities to a year-end close template in Dynamics 365 Finance (90.60.100.800.400)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Ledger setup > Year-end close template setup
- Menu item: &mi=Display:LedgerFiscalCloseGroup
- Functional area: Functional areas > Finance > Accounting > Accounting

Add an approved legal entity to an existing year-end close template through the Legal entities Add dialog. Resolve its identity in the legal-entity multi-select lookup and review the saved child association. Retained earnings and financial-dimension settings are separate configuration decisions.

Test cases:

- `90.60.100.800.400.100` Add a legal entity to a year-end close template — Test type: Add. Add an approved existing legal entity using Select by = Legal entity. Preserve other memberships and ledger settings. This does not configure retained earnings or profit/loss dimension rules.
- `90.60.100.800.400.200` View legal entities for a year-end close template — Test type: Read. Review the legal-entity child association and displayed options without editing them.

### Roll balances forward in Dynamics 365 Business Central (90.60.100.801)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Prepare a close package and variance narrative with Finance for Cowork (90.60.100.900)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins

Finance teams use Copilot Cowork with the Finance for Cowork plugin to gather close status from ledger data, files, mail, and chats and assemble the period-end close package. Cowork compares results with prior periods and budget and drafts variance commentary for review before the package is shared with stakeholders.
