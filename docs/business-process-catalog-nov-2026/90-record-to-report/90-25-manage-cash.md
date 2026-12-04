# Manage cash (90.25.000.000)

End-to-end process: **Record to report** (90.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 9.7 Manage treasury operations
- Functional area: Business process catalog > Record to report


## Establish banking relationships (90.25.100.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.7.1 Manage treasury policies and procedures
- Functional area: Business process catalog > Record to report

Set up and maintain the banking relationships a legal entity uses: bank groups, bank accounts, bank posting, electronic file formats (BAI2/CAMT/Positive pay), and loans or lines of credit. Process type: Setup.

### Create bank accounts in Dynamics 365 Finance (90.25.100.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Bank accounts
- Menu item: $mi=BankAccountTableListPage
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Bank posting profiles in Dynamics 365 Finance determine how transactions related to bank accounts are posted to the general ledger. These profiles specify the accounts and dimensions used for different types of bank transactions, such as deposits, withdrawals, fees, and transfers. Proper configuration ensures accurate financial reporting, compliance with accounting standards, and streamlined reconciliation. Posting profiles can be tailored for each bank account or transaction type, supporting complex organizational structures and multi-entity environments.

#### Create and configure a bank account in Dynamics 365 Finance (90.25.100.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Bank accounts
- Menu item: $mi=BankAccountTableListPage
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Bank accounts page, create a bank account with its bank group, routing and account numbers, the general ledger main account it posts to, and its currency.

Test cases:

- `90.25.100.100.100.100` Create a bank account — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.100.100.100.200` View a bank account — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.100.100.100.300` Delete a bank account — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain cash and bank master data change setup in Dynamics 365 Finance (90.25.100.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Cash and bank master data change setup
- Menu item: &mi=Display:CashAndBankMainDataChangeSetup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Maintain the captured approval, history, heading-table, and data-entity behavior settings for cash and bank master data changes. During discovery, ask how Heading table, Change approval on modification, and Change approval on creation should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Heading table, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.25.100.100.200.100` Update cash and bank master data change setup — Execute only the exact captured steps and stop at the stated evidence boundary.
- `90.25.100.100.200.200` Check for cash and bank master data setup updates — Execute only the exact captured steps and stop at the stated evidence boundary.

#### Maintain bank account in Dynamics 365 Finance (90.25.100.100.410)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Banks accounts
- Menu item: BankAccountTableListPage1
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Bank accounts form profile to maintain bank account in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.410.100` Update bank account — Prerequisite: open the cached Bank accounts page and perform one profile-supported objective: Update bank account. Do not infer continuation beyond captured controls.
- `90.25.100.100.410.200` View bank account — Prerequisite: open the cached Bank accounts page and perform one profile-supported objective: View bank account. Do not infer continuation beyond captured controls.
- `90.25.100.100.410.300` Transactions — Prerequisite: open the cached Bank accounts page and perform one profile-supported objective: Transactions. Do not infer continuation beyond captured controls.
- `90.25.100.100.410.400` Balance — Prerequisite: open the cached Bank accounts page and perform one profile-supported objective: Balance. Do not infer continuation beyond captured controls.
- `90.25.100.100.410.500` Balance control — Prerequisite: open the cached Bank accounts page and perform one profile-supported objective: Balance control. Do not infer continuation beyond captured controls.

#### Maintain letter of guarantee in Dynamics 365 Finance (90.25.100.100.420)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Letters of guarantee > Letters of guarantee
- Menu item: BankLGGuarantee
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Letter of guarantee form profile to maintain letter of guarantee in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.420.100` Update letter of guarantee — Prerequisite: open the cached Letter of guarantee page and perform one profile-supported objective: Update letter of guarantee. Do not infer continuation beyond captured controls.
- `90.25.100.100.420.200` View letter of guarantee — Prerequisite: open the cached Letter of guarantee page and perform one profile-supported objective: View letter of guarantee. Do not infer continuation beyond captured controls.
- `90.25.100.100.420.300` Show list — Prerequisite: open the cached Letter of guarantee page and perform one profile-supported objective: Show list. Do not infer continuation beyond captured controls.
- `90.25.100.100.420.400` Show filters — Prerequisite: open the cached Letter of guarantee page and perform one profile-supported objective: Show filters. Do not infer continuation beyond captured controls.
- `90.25.100.100.420.500` Open in Microsoft Office — Prerequisite: open the cached Letter of guarantee page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

#### Maintain process automation in Dynamics 365 Finance (90.25.100.100.430)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Periodic tasks > Foreign currency revaluation automation
- Menu item: BankCurrencyRevalAutomationScheduleSeries
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Process automations form profile to maintain process automation in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.430.100` Update process automation — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Update process automation. Do not infer continuation beyond captured controls.
- `90.25.100.100.430.200` View process automation — Prerequisite: open the cached Process automations page and perform one profile-supported objective: View process automation. Do not infer continuation beyond captured controls.
- `90.25.100.100.430.300` Initialize process automations — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Initialize process automations. Do not infer continuation beyond captured controls.
- `90.25.100.100.430.400` Edit — Prerequisite: open the cached Process automations page and perform one profile-supported objective: Edit. Do not infer continuation beyond captured controls.
- `90.25.100.100.430.500` View occurrences — Prerequisite: open the cached Process automations page and perform one profile-supported objective: View occurrences. Do not infer continuation beyond captured controls.

#### Maintain bank reason in Dynamics 365 Finance (90.25.100.100.440)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank reasons
- Menu item: BankReasons
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Bank reasons form profile to maintain bank reason in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.440.100` Update bank reason — Prerequisite: open the cached Bank reasons page and perform one profile-supported objective: Update bank reason. Do not infer continuation beyond captured controls.
- `90.25.100.100.440.200` View bank reason — Prerequisite: open the cached Bank reasons page and perform one profile-supported objective: View bank reason. Do not infer continuation beyond captured controls.
- `90.25.100.100.440.300` Open in Microsoft Office — Prerequisite: open the cached Bank reasons page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.
- `90.25.100.100.440.400` Show filters — Prerequisite: open the cached Bank reasons page and perform one profile-supported objective: Show filters. Do not infer continuation beyond captured controls.

#### Create and configure bank transaction group in Dynamics 365 Finance (90.25.100.100.450)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank transaction groups
- Menu item: BankTransactionGroups
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Bank transaction groups form profile to create and configure bank transaction group in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.450.100` Create bank transaction group — Prerequisite: open the cached Bank transaction groups page and perform one profile-supported objective: Create bank transaction group. Do not infer continuation beyond captured controls.
- `90.25.100.100.450.200` View bank transaction group — Prerequisite: open the cached Bank transaction groups page and perform one profile-supported objective: View bank transaction group. Do not infer continuation beyond captured controls.
- `90.25.100.100.450.300` Add — Prerequisite: open the cached Bank transaction groups page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `90.25.100.100.450.400` Remove — Prerequisite: open the cached Bank transaction groups page and perform one profile-supported objective: Remove. Do not infer continuation beyond captured controls.
- `90.25.100.100.450.500` Delete bank transaction group — Prerequisite: open the cached Bank transaction groups page and perform one profile-supported objective: Delete bank transaction group. Do not infer continuation beyond captured controls.

#### Create and configure cash reason in Dynamics 365 Finance (90.25.100.100.460)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Cash reasons
- Menu item: RCashReasons
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Cash reasons form profile to create and configure cash reason in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.460.100` Create cash reason — Prerequisite: open the cached Cash reasons page and perform one profile-supported objective: Create cash reason. Do not infer continuation beyond captured controls.
- `90.25.100.100.460.200` View cash reason — Prerequisite: open the cached Cash reasons page and perform one profile-supported objective: View cash reason. Do not infer continuation beyond captured controls.
- `90.25.100.100.460.300` Delete cash reason — Prerequisite: open the cached Cash reasons page and perform one profile-supported objective: Delete cash reason. Do not infer continuation beyond captured controls.

#### Maintain payment purpose code in Dynamics 365 Finance (90.25.100.100.470)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Payment purpose codes
- Menu item: BankCentralBankPurpose
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Payment purpose codes form profile to maintain payment purpose code in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.470.100` Update payment purpose code — Prerequisite: open the cached Payment purpose codes page and perform one profile-supported objective: Update payment purpose code. Do not infer continuation beyond captured controls.
- `90.25.100.100.470.200` View payment purpose code — Prerequisite: open the cached Payment purpose codes page and perform one profile-supported objective: View payment purpose code. Do not infer continuation beyond captured controls.

#### Create and configure bank facility in Dynamics 365 Finance (90.25.100.100.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank facilities
- Menu item: BankDocumentSetup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the captured Bank facilities surface to create and configure bank facility in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.100.610.100` View bank facility — Prerequisite: open the cached Bank facilities page and perform one profile-supported objective: View bank facility. Do not infer continuation beyond captured controls.

### Create bank accounts in Dynamics 365 Business Central (90.25.100.101)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Define bank posting profiles in Dynamics 365 Finance (90.25.100.200)

- Work item type: Scenario
- Type: Setup
- Status: 65 - Deprecated (final)
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank transaction types
- Menu item: $mi=BankTransType (verify)
- Alt. sequence: 90.10.060.600
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Bank posting profiles in Dynamics 365 Finance determine how transactions related to bank accounts are posted to the general ledger. These profiles specify the accounts and dimensions used for different types of bank transactions, such as deposits, withdrawals, fees, and transfers. Proper configuration ensures accurate financial reporting, compliance with accounting standards, and streamlined reconciliation. Posting profiles can be tailored for each bank account or transaction type, supporting complex organizational structures and multi-entity environments.

#### Configure bank transaction types and posting in Dynamics 365 Finance (90.25.100.200.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank transaction types
- Menu item: $mi=BankTransType (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Bank transaction types page, define the transaction types and the main accounts they post to, then group them for reporting and reconciliation.

Test cases:

- `90.25.100.200.100.100` Configure a bank transaction type — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.100.200.100.200` View bank transaction types — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Define bank posting profiles in Dynamics 365 Business Central (90.25.100.201)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Apply for and take out a loan or line of credit in Dynamics 365 Finance (90.25.100.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Bank accounts
- Menu item: $mi=BankAccountTableListPage (verify surface)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Applying for and managing loans or lines of credit in Dynamics 365 Finance involves recording loan agreements, tracking balances, managing repayments, and posting interest and fees. The system supports documentation of loan terms, integration with bank accounts, and automated posting of loan-related transactions. Organizations can monitor outstanding balances, schedule repayments, and ensure compliance with financial covenants, all within the Dynamics 365 environment.

#### Record a loan or line of credit agreement in Dynamics 365 Finance (90.25.100.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Bank accounts
- Menu item: $mi=BankAccountTableListPage (verify surface)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Record the loan or line of credit: the lending bank, principal, terms, and the bank account it is associated with.

Test cases:

- `90.25.100.300.100.100` Record a loan or line of credit — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Define the BAII file format in Dynamics 365 Finance (90.25.100.400)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Bank statement format
- Menu item: $mi=BankStmtFormat (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

The BAII (Bank Administration Institute International) file format is used for electronic bank statement imports and payment processing. In Dynamics 365 Finance, defining the BAII file format involves configuring the system to recognize and process files according to BAII standards, enabling automated reconciliation and streamlined payment workflows. This setup supports efficient integration with banks that use BAII, reducing manual effort and improving accuracy.

#### Configure the BAI2 bank statement format in Dynamics 365 Finance (90.25.100.400.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Bank statement format
- Menu item: $mi=BankStmtFormat (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the bank statement format setup, define the BAI2 statement format and map it to the bank accounts that use it.

Test cases:

- `90.25.100.400.100.100` Configure the BAI2 statement format — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure a bank statement format in Dynamics 365 Finance (90.25.100.400.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Bank statement format
- Menu item: BankStatementFormat
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Bank statement format profile to create and configure a bank statement format in Dynamics 365 Finance. Stay within captured controls and stop at uninspected boundaries.

Test cases:

- `90.25.100.400.810.100` View bank statement format — Perform the profile-supported operation: View bank statement format. Do not infer continuation beyond captured controls.

### Define the BAII file format in Dynamics 365 Business Central (90.25.100.401)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Define the CAMT file format in Dynamics 365 Finance (90.25.100.500)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Bank statement format
- Menu item: $mi=BankStmtFormat (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

The CAMT (Cash Management) file format is an XML-based standard for electronic bank statements and payment processing. In Dynamics 365 Finance, defining the CAMT file format enables automated import and reconciliation of bank statements, supporting SEPA and other international banking standards. This configuration streamlines cash management, reduces manual data entry, and enhances accuracy in financial reporting.

#### Configure the CAMT bank statement format in Dynamics 365 Finance (90.25.100.500.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Advanced bank reconciliation setup > Bank statement format
- Menu item: $mi=BankStmtFormat (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the bank statement format setup, define the CAMT.053 statement format and map it to the bank accounts that use it.

Test cases:

- `90.25.100.500.100.100` Configure the CAMT statement format — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Define the CAMT file format in Dynamics 365 Business Central (90.25.100.501)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Define the Positive pay file format in Dynamics 365 Finance (90.25.100.600)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Positive pay formats
- Menu item: $mi=PositivePayFormat (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Positive pay is a fraud prevention feature that enables organizations to send lists of issued checks to their bank, allowing the bank to verify presented checks against the list. In Dynamics 365 Finance, defining the Positive pay file format involves configuring the system to generate and transmit files according to bank requirements, supporting secure payment processing and reducing the risk of check fraud.

#### Configure the Positive pay format in Dynamics 365 Finance (90.25.100.600.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Positive pay formats
- Menu item: $mi=PositivePayFormat (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Positive pay format setup, define the export format and map it to the bank accounts that send positive pay files.

Test cases:

- `90.25.100.600.100.100` Configure the Positive pay format — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.100.600.100.200` Create a positive pay format — Invoke only the captured New and Save controls and stop after Save.

#### Create and configure positive pay format in Dynamics 365 Finance (90.25.100.600.610)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Positive pay formats
- Menu item: BankPositivePayFormat
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the captured Positive pay formats surface to create and configure positive pay format in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.600.610.100` View positive pay format — Prerequisite: open the cached Positive pay formats page and perform one profile-supported objective: View positive pay format. Do not infer continuation beyond captured controls.

### Define the Positive pay file format in Dynamics 365 Business Central (90.25.100.601)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Manage bank groups in Dynamics 365 Finance (90.25.100.700)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank groups
- Menu item: $mi=BankGroup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Create and maintain bank groups (the banks that hold the legal entity's bank accounts), including their routing number and address.

#### Manage bank groups´ LATAM tax and legal attributes (90.25.100.700.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank groups
- Menu item: $mi=BankGroup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-tax-legal-attributes

Managing bank group tax and legal attributes in LATAM to capture country-specific regulatory information (tax identifications, taxpayer classifications, configurable concepts).

Test cases:

- `90.25.100.700.100.100` Add a bank group´s LATAM tax and legal attributes — Managing bank group tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.
- `90.25.100.700.100.200` Edit a bank group´s LATAM tax and legal attributes — Managing bank group tax and legal attributes in LATAM is essential to ensure compliance with local fiscal legislation. These attributes allow you to capture and maintain country-specific regulatory information, including tax identifications at different levels, taxpayer classifications, and additional configurable concepts that can be manually defined to meet local legal requirements.

#### Create and configure a bank group in Dynamics 365 Finance (90.25.100.700.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank groups
- Menu item: $mi=BankGroup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Bank groups page, create a bank group with its identifier, name, and routing number, and optionally add an address.

Test cases:

- `90.25.100.700.200.100` Create a bank group — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.100.700.200.200` Add an address to a bank group — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.100.700.200.300` View a bank group — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure bank group in Dynamics 365 Finance (90.25.100.700.410)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Setup > Bank groups
- Menu item: BankGroup
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the cached Bank groups form profile to create and configure bank group in Dynamics 365 Finance. Stay within captured controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.25.100.700.410.100` Create bank group — Prerequisite: open the cached Bank groups page and perform one profile-supported objective: Create bank group. Do not infer continuation beyond captured controls.
- `90.25.100.700.410.200` Update bank accounts — Prerequisite: open the cached Bank groups page and perform one profile-supported objective: Update bank accounts. Do not infer continuation beyond captured controls.
- `90.25.100.700.410.300` Add — Prerequisite: open the cached Bank groups page and perform one profile-supported objective: Add. Do not infer continuation beyond captured controls.
- `90.25.100.700.410.400` Delete bank group — Prerequisite: open the cached Bank groups page and perform one profile-supported objective: Delete bank group. Do not infer continuation beyond captured controls.

## Reconcile bank accounts (90.25.200.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.6 Reconcile general ledger accounts
- Functional area: Business process catalog > Record to report

Match transactions recorded in Dynamics 365 against the bank's records: import electronic statements, match deposits/withdrawals/fees, resolve discrepancies, and mark reconciliations complete. Process type: Transactional.

### Perform basic bank reconciliation in Dynamics 365 Finance (90.25.200.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Advanced bank reconciliation > Bank reconciliation; Cash and bank management > Bank accounts > Bank accounts
- Menu item: $mi=BankAccountTableListPage; $mi=BankReconciliationHeader; &mi=BankAccountTableListPage
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/localizations/belgium/emea-bel-coda-bank-statement-import; https://learn.microsoft.com/dynamics365/finance/localizations/china/user-operation-log-china-working-rule; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-bank-reconciliation; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-company-bank-accounts-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-company-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00020-specify-rfc-registration-id-mexican-bank-accounts; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-local-settings-requisites-bank-module

Reconcile a bank account by creating a reconciliation for a cut-off date, matching statement transactions, and marking the reconciliation as reconciled.

#### Post bank expenses with LATAM information during bank reconciliation (90.25.200.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Bank accounts
- Menu item: $mi=BankAccountTableListPage; &mi=BankAccountTableListPage
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-bank-expenses; https://learn.microsoft.com/dynamics365/finance/accounts-payable/accounts-payable-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/sepa-direct-debit-overview; https://learn.microsoft.com/dynamics365/finance/accounts-receivable/tasks/create-direct-debit-mandate-customer; https://learn.microsoft.com/dynamics365/finance/localizations/belgium/emea-bel-coda-bank-statement-import; https://learn.microsoft.com/dynamics365/finance/localizations/china/user-operation-log-china-working-rule; https://learn.microsoft.com/dynamics365/finance/localizations/europe/emea-bank-reconciliation; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-company-bank-accounts-iso20022-credit-transfers; https://learn.microsoft.com/dynamics365/finance/localizations/europe/set-up-company-bank-accounts-iso20022-direct-debits; https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/mx-00020-specify-rfc-registration-id-mexican-bank-accounts; https://learn.microsoft.com/dynamics365/finance/localizations/russia/rus-local-settings-requisites-bank-module

Post bank expense journals directly to bank account reconciliations for Latin American countries and regions.

Test cases:

- `90.25.200.100.100.100` Post bank expenses from a bank account reconciliation — Post bank expense journals directly to bank account reconciliations for Latin American countries and regions in Dynamics 365 Finance.

#### Create a bank reconciliation and mark it as reconciled in Dynamics 365 Finance (90.25.200.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Advanced bank reconciliation > Bank reconciliation
- Menu item: $mi=BankReconciliationHeader
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Bank reconciliation page, create a reconciliation for a bank account and cut-off date, review the balances, and mark the reconciliation as reconciled once transactions are matched.

Test cases:

- `90.25.200.100.200.100` Create a bank reconciliation — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.200.100.200.200` View a bank reconciliation — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.200.100.200.300` Mark a bank reconciliation as reconciled — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Perform basic bank reconciliation in Dynamics 365 Business Central (90.25.200.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Perform advanced bank reconciliation in Dynamics 365 Finance (90.25.200.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Advanced bank reconciliation > Bank reconciliation
- Menu item: $mi=BankReconciliationHeader
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Advanced bank reconciliation in Dynamics 365 Finance provides enhanced automation and matching capabilities for complex banking environments. This process supports automatic matching of large volumes of transactions using configurable rules, handling of multi-currency accounts, and reconciliation across multiple legal entities. Advanced reconciliation can process electronic statements in various formats (BAII, CAMT, MT940, etc.), apply sophisticated matching algorithms, and generate exception reports for unresolved items. The system also supports integration with third-party reconciliation platforms and provides audit trails for compliance.

#### Import a bank statement and match transactions on the reconciliation worksheet in Dynamics 365 Finance (90.25.200.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Advanced bank reconciliation > Bank reconciliation
- Menu item: $mi=BankReconciliationHeader
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Bank reconciliation page, open the Worksheet for a reconciliation to import the bank statement, run matching rules, match transactions, then mark the reconciliation as reconciled.

Test cases:

- `90.25.200.200.100.100` Open the reconciliation worksheet — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.200.200.100.200` Import the bank statement and match transactions — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.200.200.100.300` Mark the advanced reconciliation as reconciled — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Perform advanced bank reconciliation in Dynamics 365 Business Central (90.25.200.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Match bank statement lines using bank reconciliation assist in Dynamics 365 Business Central (90.25.200.300)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/business-central/bank-reconciliation-with-copilot

Accountants use bank account reconciliation assist in Dynamics 365 Business Central to have Copilot match bank statement lines with bank ledger entries that automatic matching leaves unmatched, based on dates, amounts, and descriptions. They review the suggested matches, keep or discard them, and post the reconciliation, which reduces manual matching effort.

## Forecast cash flow (90.25.300.000)

- Work item type: Process
- Type: Setup
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.7.2.4 Develop cash flow forecasts
- Functional area: Business process catalog > Record to report

Project future cash positions by configuring the cash flow forecast engine (liquidity and dependent accounts, and module-specific settings for AP/AR/budgeting/inventory/project), then running and refining the forecast. Process type: Analytical.

### Identify liquidity accounts in Dynamics 365 Finance (90.25.300.010)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario involves identifying and configuring liquidity accounts within Dynamics 365 Finance. Liquidity accounts are bank accounts, cash accounts, and other financial accounts that are used to manage the organization's cash position. The process includes mapping these accounts in the system, ensuring they are correctly classified for cash flow forecasting, and setting up the necessary parameters to enable accurate tracking and reporting of cash movements. This foundational step ensures that all subsequent cash flow forecasting activities are based on reliable and comprehensive account data.

#### Configure cash flow forecast liquidity accounts in Dynamics 365 Finance (90.25.300.010.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Cash flow forecast setup page, on the General ledger tab, add the liquidity main accounts (and their bank accounts) that the cash flow forecast tracks.

Test cases:

- `90.25.300.010.100.100` Add a liquidity account — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.300.010.100.200` View the liquidity accounts — Test type: View. Starts from the Dynamics 365 home page; each step is one click.

### Configure cash flow forecasting in Dynamics 365 Finance (90.25.300.050)

- Work item type: Scenario
- Type: Setup
- Status: 65 - Deprecated (final)
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Alt. sequence: 90.10.060.550
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario covers the configuration of cash flow forecasting functionality in Dynamics 365 Finance. It includes defining forecast models, setting up forecast periods, specifying sources of cash inflows and outflows, and configuring parameters that drive the forecasting engine. Users can leverage historical data, open transactions, and planned activities to generate forward-looking cash flow projections, supporting proactive financial management and decision-making.

#### Configure cash flow forecast dependent accounts and run the forecast in Dynamics 365 Finance (90.25.300.050.100)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Cash flow forecast setup page, on the General ledger tab, add dependent accounts with their percent and terms of payment allocations, then re-run the forecast calculation from the Reporting tab.

Test cases:

- `90.25.300.050.100.100` Add a dependent account allocation — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.300.050.100.200` View the cash flow forecast configuration — Test type: View. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.300.050.100.300` Refresh the cash flow forecast calculation — Test type: Refresh. Starts from the Dynamics 365 home page; each step is one click.

#### Inspect LedgerCovTotalProcessAutomationScheduleSeries configuration (90.25.300.050.110)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: LedgerCovTotalProcessAutomationScheduleSeries
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Cash-flow forecast scheduling configuration, not customer collection automation. Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.

Test cases:

- `90.25.300.050.110.100` Inspect scheduled cash-flow series identity and recurrence — Static-declared inspection only; runtime visibility, extensions, dynamic controls and gates are not certified. No mutation, secret retrieval or represented business operation.  Inputs: [ { "name": "existingRecordIdentity", "requirement": "Use ProcessScheduleType + Name together; Company is context, not a substitute for the type/name identity.", "source": "explicit operator request or independently retained existing-record identity; no fabricated default" } ]  Source restrictions: [ "Source recovery remains in progress; absence from retained archives is not a terminal unsupported decision.", "Evidence and proposed inspection steps confer no permission to query, open, execute, publish or mutate a business system.", "No Save/Create/Update/Delete operation is inferred from edit flags, datasource permissions or New/Delete buttons.", "Static declared controls and types are not proof of current runtime visibility, availability, native permissions or persistence.", "No source execution/publication status, catalog lifecycle or current Skill metadata is changed by this handoff.", "Static declarations only; not live UI, current server metadata or execution authority.", "Omitted properties remain unknown; SDK defaults and runtime changes are not inferred.", "Extension declarations/modifications are retained, not composed into effective runtime metadata.", "Table and EDT inheritance is retained, not flattened into required/manual-entry fields.", "Methods are hashed, not interpreted; dynamic controls, feature/security/company gates remain unverified.", "Auto-generated field-group controls, parts and entity/Office registration need separate closure review.", "UI fields, commands, affordances, manual notes and prior capture evidence are not replaced.", "Original method Source bodies were reduced to hashes by aot_pilot.py; action implementation and dialog continuations are not retained.", "Proposed READ operations below are static-grounded authoring candidates, not executed or runtime-certified operations." ]  Prohibited actions: ["ProcessAutomationSeriesCreation", "RegisterTypes", "ProcessScheduleSeriesUpdate", "ProcessScheduleSeriesDelete", "ProcessScheduleOccurrence", "ProcessScheduleSeriesEnable", "ProcessScheduleSeriesDisable", "ProcessScheduleSeriesBackgroundDialog", "ProcessExecutionResultsDialog"]

#### Inspect LedgerCovParameters configuration (90.25.300.050.120)

- Work item type: System process
- Type: Setup
- Status: 10 - New
- Menu item: LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Actual LedgerCovParameters tabs, not an unverified Finance Insights alias. Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.

Test cases:

- `90.25.300.050.120.100` Inspect cash-flow liquidity accounts — Fresh readonly form inspection; observed company is not a default. No mutation, secret retrieval or represented business operation.  Inputs: [ "@company", "@mainAccount", "@expectedValues" ]  Source restrictions: "Read-only form open/tab inspection and cancellation only. No New, Save, setter, Delete, Add, processing, business action, write or publication was performed. Observed CCUS is not a reusable input default. Server URL/version was not returned by these tools; no target-version certification is claimed."  Prohibited actions: []

### Configure cash flow forecasting for budgeting in Dynamics 365 Finance (90.25.300.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario involves integrating cash flow forecasting with the budgeting module in Dynamics 365 Finance. It enables organizations to align cash flow projections with budgeted figures, ensuring that planned expenditures and revenues are reflected in cash forecasts. The process includes mapping budget lines to cash flow categories and configuring the system to update forecasts as budgets are revised.

#### Configure cash flow forecast budgeting settings in Dynamics 365 Finance (90.25.300.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Cash flow forecast setup page, on the Budgeting tab, configure how budget register entries contribute to the cash flow forecast.

Test cases:

- `90.25.300.100.100.100` Configure the budgeting forecast settings — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.300.100.100.200` View the budgeting forecast settings — Test type: View. Starts from the Dynamics 365 home page; each step is one click.

### Configure cash flow forecasting for item transactions in Dynamics 365 Finance (90.25.300.200)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario focuses on configuring cash flow forecasting to include item transactions, such as inventory purchases and sales. By linking item-level transactions to cash flow forecasts, organizations can more accurately predict the timing and impact of inventory movements on cash position. The setup includes mapping item transaction types to cash flow categories and configuring forecast logic to account for expected receipts and payments.

#### Configure cash flow forecast inventory settings in Dynamics 365 Finance (90.25.300.200.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Cash flow forecast setup page, on the Inventory management tab, configure how expected item receipts and issues contribute to the cash flow forecast.

Test cases:

- `90.25.300.200.100.100` Configure the inventory forecast settings — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.300.200.100.200` View the inventory forecast settings — Test type: View. Starts from the Dynamics 365 home page; each step is one click.

### Configure cash flow forecasting for project transactions in Dynamics 365 Finance (90.25.300.300)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario enables organizations to include project-related transactions (e.g., project billing, expenses, milestones) in cash flow forecasts. By mapping project transactions to cash flow categories, Dynamics 365 Finance provides visibility into the expected cash impact of ongoing and planned projects, supporting project managers and finance teams in managing liquidity.

#### Configure cash flow forecast project settings in Dynamics 365 Finance (90.25.300.300.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Cash flow forecast setup page, on the Project management and accounting tab, configure how project transactions contribute to the cash flow forecast.

Test cases:

- `90.25.300.300.100.100` Configure the project forecast settings — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.300.300.100.200` View the project forecast settings — Test type: View. Starts from the Dynamics 365 home page; each step is one click.

### Export financial data for analysis in Dynamics 365 Finance (90.25.300.400)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Cash flow forecasts
- Menu item: $mi=CashFlowForecast (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario covers the export of financial data from Dynamics 365 Finance for external analysis, reporting, or integration with other systems. Users can export data in various formats (Excel, CSV, etc.) for use in BI tools, external reporting platforms, or manual analysis. The process includes configuring export templates, scheduling exports, and ensuring data integrity.

#### Export financial data for analysis in Dynamics 365 Finance (90.25.300.400.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Inquiries and reports > Cash flow forecasts
- Menu item: $mi=CashFlowForecast (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Export cash flow / financial data using the export-to-Excel or Data management framework for downstream analysis.

Test cases:

- `90.25.300.400.100.100` Export financial data — Test type: Run. Starts from the Dynamics 365 home page; each step is one click.

### Export financial data for analysis in Dynamics 365 Business Central (90.25.300.401)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Import external cash flow data in Dynamics 365 Finance (90.25.300.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: System administration > Workspaces > Data management
- Menu item: $mi=DataManagementWorkspace (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario involves importing external cash flow data into Dynamics 365 Finance, such as bank statements, external forecasts, or third-party financial data. The process includes mapping external data formats to Dynamics 365 structures, validating imported data, and integrating it into cash flow forecasts for a comprehensive view of liquidity.

#### Import external cash flow data in Dynamics 365 Finance (90.25.300.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: System administration > Workspaces > Data management
- Menu item: $mi=DataManagementWorkspace (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use the Data management framework to import external cash flow data and map it into Dynamics 365 structures.

Test cases:

- `90.25.300.500.100.100` Import external cash flow data — Test type: Run. Starts from the Dynamics 365 home page; each step is one click.

### Refine and improve prediction models for cash flow forecasting in Dynamics 365 Finance (90.25.300.600)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario focuses on the ongoing refinement of cash flow forecasting models in Dynamics 365 Finance. It includes analyzing forecast accuracy, adjusting model parameters, incorporating new data sources, and leveraging machine learning or AI capabilities to enhance predictive power. The goal is to continuously improve the reliability and usefulness of cash flow forecasts.

#### Refine cash flow forecast prediction models in Dynamics 365 Finance (90.25.300.600.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Setup > Cash flow forecast setup
- Menu item: $mi=LedgerCovParameters
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Analyze forecast accuracy and adjust cash flow forecast configuration and parameters to improve predictions.

Test cases:

- `90.25.300.600.100.100` Refine the forecast configuration — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.

## Track cash position (90.25.400.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft 365 Copilot
- APQC: 9.7.2.1 Manage and reconcile cash positions
- Functional area: Business process catalog > Record to report

Monitor and manage the cash position: issue stop payments, make and manage bank deposits, transfer funds between accounts, record withdrawals, and analyze cash across accounts and entities. Process type: mixed transactional and analytical.

### Issue stop payments by canceling a check payment in Dynamics 365 Finance (90.25.400.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario enables users to halt the processing of a check payment that has already been issued but requires cancellation due to error, fraud, or other business reasons. In Dynamics 365 Finance, the process involves identifying the check, initiating a stop payment request, and updating the payment status to reflect cancellation. The system ensures that the canceled payment is excluded from future bank reconciliations and financial reporting, maintaining audit integrity and compliance with internal controls. The workflow typically includes approval steps, notifications, and integration with bank communication modules to ensure the stop payment is executed both in the ERP and at the bank level.

#### Cancel a check payment to issue a stop payment in Dynamics 365 Finance (90.25.400.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

In the vendor payment journal, open the payment lines and cancel the check payment so its payment status reflects the stop payment.

Test cases:

- `90.25.400.100.100.100` Cancel a check payment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.400.100.100.200` View the payment status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Issue stop payments by canceling a check payment to track cash position in Dynamics 365 Business Central (90.25.400.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Issue stop payments by canceling a payment in Dynamics 365 Finance (90.25.400.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario covers the cancellation of any payment type (not just checks) after issuance but before settlement. Dynamics 365 Finance allows users to locate the payment, initiate a cancellation, and update all relevant ledgers and bank reconciliation processes. The system supports multi-step approvals, ensures compliance with audit requirements, and can trigger notifications to stakeholders and external banking partners.

#### Cancel a payment to issue a stop payment in Dynamics 365 Finance (90.25.400.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Accounts payable
- Products: Finance
- Menu path: Accounts payable > Payments > Payment journal
- Menu item: $mi=LedgerJournalTable5
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

In the vendor payment journal, open the payment lines and cancel the payment so its payment status reflects the stop payment.

Test cases:

- `90.25.400.200.100.100` Cancel a payment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.400.200.100.200` View the payment status — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Issue stop payments by canceling a payment in Dynamics 365 Business Central (90.25.400.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Make bank deposits for investments, grants, and other sources in Dynamics 365 Finance (90.25.400.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Deposit slips
- Menu item: $mi=BankDeposit
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario enables users to record and reconcile bank deposits from various sources, such as investments, grants, or miscellaneous income. Dynamics 365 Finance provides structured forms for entering deposit details, associating deposits with appropriate GL accounts, and ensuring deposits are reflected in cash position analytics. The process supports attachments, multi-level approvals, and integration with bank statement imports for automated reconciliation.

#### Make and manage bank deposit slips in Dynamics 365 Finance (90.25.400.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Deposit slips
- Menu item: $mi=BankDeposit
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Deposit slips page, review the posted deposit slips (created upstream from a payment journal via Functions > Deposit slip) and cancel a deposit payment when required.

Test cases:

- `90.25.400.300.100.100` View a bank deposit slip — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.400.300.100.200` Cancel a bank deposit payment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.400.300.100.300` View the deposit voucher — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Make bank deposits for investments, grants, and other sources in Dynamics 365 Business Central (90.25.400.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Make bank deposits for petty cash in Dynamics 365 Finance (90.25.400.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Deposit slips
- Menu item: $mi=BankDeposit
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario allows users to record deposits made to replenish petty cash accounts. Dynamics 365 Finance supports tracking petty cash movements, associating deposits with specific cost centers, and ensuring compliance with petty cash policies. The process includes approval workflows and audit trails to prevent misuse.

#### Make and manage petty cash deposit slips in Dynamics 365 Finance (90.25.400.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Bank accounts > Deposit slips
- Menu item: $mi=BankDeposit
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Deposit slips page, review the petty cash deposit slips (created upstream from a payment journal via Functions > Deposit slip) and cancel a deposit payment when required.

Test cases:

- `90.25.400.400.100.100` View a petty cash deposit slip — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.400.400.100.200` Cancel a petty cash deposit payment — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.

### Make bank deposits for petty cash in Dynamics 365 Business Central (90.25.400.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Transfer money between bank accounts by importing in Dynamics 365 Finance (90.25.400.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payments > Bank account transfers
- Menu item: $mi=BankAccountTransfer (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario enables users to transfer funds between bank accounts using imported files (e.g., from bank portals). Dynamics 365 Finance supports mapping imported transactions to internal accounts, automating reconciliation, and triggering approval workflows. The process ensures that inter-account transfers are accurately reflected in cash position analytics and financial statements.

#### Transfer money between bank accounts by importing in Dynamics 365 Finance (90.25.400.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payments > Bank account transfers
- Menu item: $mi=BankAccountTransfer (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Import a bank transfer file and post the resulting inter-account transfer so both bank accounts reflect the movement.

Test cases:

- `90.25.400.500.100.100` Import and post a bank transfer — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer money between bank accounts manually in Dynamics 365 Finance (90.25.400.600)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payments > Bank account transfers
- Menu item: $mi=BankAccountTransfer (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario covers manual entry of inter-bank transfers, allowing users to record and approve fund movements between accounts. Dynamics 365 Finance provides forms for entering transfer details, supports multi-level approvals, and ensures transfers are reflected in cash analytics and reconciliations.

#### Transfer money between bank accounts manually in Dynamics 365 Finance (90.25.400.600.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Payments > Bank account transfers
- Menu item: $mi=BankAccountTransfer (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Enter a manual inter-bank transfer (from/to bank accounts and amount) and post it so both balances reflect the movement.

Test cases:

- `90.25.400.600.100.100` Record a manual bank transfer — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Transfer money between bank accounts manually in Dynamics 365 Business Central (90.25.400.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Withdraw money from banks in Dynamics 365 Finance (90.25.400.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Journal entries > Bank journal
- Menu item: $mi=BankJournal (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario allows users to record withdrawals from bank accounts, whether for operational needs, investments, or other purposes. Dynamics 365 Finance tracks withdrawal details, associates them with appropriate GL accounts, and ensures withdrawals are included in cash position analytics and reconciliations.

#### Record a bank withdrawal in Dynamics 365 Finance (90.25.400.700.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Journal entries > Bank journal
- Menu item: $mi=BankJournal (verify)
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Record a bank withdrawal (for example via a bank/general journal) so the bank balance and GL reflect the withdrawal.

Test cases:

- `90.25.400.700.100.100` Record a bank withdrawal — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.

### Withdraw money from banks in Dynamics 365 Business Central (90.25.400.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Analyze cash position in Dynamics 365 Finance (90.25.400.800)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Accounts payable > Inquiries and reports > LATAM > Value query; Accounts payable > Inquiries and reports > LATAM > Value query, Accounts receivable > Inquiries and reports > LATAM > Value query
- Menu item: $mi=LTMMcpQuery; &mi=LTMMcpQuery
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

This scenario provides users with real-time visibility into the organization’s cash position, aggregating balances across accounts, pending transactions, and reconciliations. Dynamics 365 Finance offers dashboards, analytics, and reporting tools to support cash forecasting, liquidity management, and decision-making. Integration with Power BI and other analytics platforms enhances reporting capabilities.

#### Analyze the state of LATAM value documents class (90.25.400.800.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- Menu path: Accounts payable > Inquiries and reports > LATAM > Value query; Accounts payable > Inquiries and reports > LATAM > Value query, Accounts receivable > Inquiries and reports > LATAM > Value query
- Menu item: $mi=LTMMcpQuery; &mi=LTMMcpQuery
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-core-value-query

Review the status of value-type document classes associated with posted transactions for Latin American countries and regions.

Test cases:

- `90.25.400.800.100.100` Query the state of the LATAM value document transaction — This process enables users to review the status of value-type document classes associated with posted transactions, providing visibility into their current state and supporting validation and tracking of financial data.

### Analyze cash position in Dynamics 365 Business Central (90.25.400.801)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

### Analyze cash flow variances with the Finance agent in Microsoft 365 Copilot (90.25.400.900)

- Work item type: Scenario
- Type: Analytical
- Status: 10 - New
- Products: Microsoft 365 Copilot
- Functional area: Functional areas > Finance > Treasury > Cash and bank management
- References: https://learn.microsoft.com/copilot/finance/variance/variance-overview
https://adoption.microsoft.com/scenario-library/finance/

Finance analysts use the Finance agent in Microsoft 365 Copilot to analyze cash flow data in Excel and explain differences between forecast and actual cash flow. The agent highlights the key drivers of material variances and produces a summary that helps treasury teams address cash flow issues.

## Predict customer payments (90.25.500.000)

- Work item type: Process
- Type: Analytical
- Status: 40 - Published
- Products: Finance
- APQC: 9.7.2.5 Manage cash flows
- Functional area: Business process catalog > Record to report

Forecast when customers will pay outstanding invoices using accounts receivable data, payment history, and predictive analytics to improve cash flow planning and collections prioritization. Process type: Analytical.

### Predict customer payments in Dynamics 365 Finance (90.25.500.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Payment predictions > Customer payment predictions
- Menu item: $mi=CustCollectionsForecast (verify)
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Enable and run the customer payment predictions feature to forecast when customers are likely to pay open invoices, and review the predicted payment timelines.

#### Configure customer payment predictions in Dynamics 365 Finance (90.25.500.100.020)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Setup > Finance Insights > Customer payment predictions
- Menu item: &mi=Display:PayPredFinanceInsightsConfiguration
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Configure and maintain Credit and collections > Setup > Finance Insights > Customer payment predictions for the parent scenario.

#### Configure and run customer payment predictions in Dynamics 365 Finance (90.25.500.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Credit and collections
- Products: Finance
- Menu path: Credit and collections > Payment predictions > Customer payment predictions
- Menu item: $mi=CustCollectionsForecast (verify)
- Functional area: Functional areas > Finance > Accounts receivable > Accounts receivable

Enable the customer payment predictions feature, configure the prediction model/parameters, and review the predicted payment dates for open customer invoices.

Test cases:

- `90.25.500.100.100.100` Configure customer payment predictions — Test type: Configure. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.500.100.100.200` View predicted customer payments — Test type: View. Starts from the Dynamics 365 home page; each step is one click.

## Manage funds (90.25.600.000)

- Work item type: Process
- Type: Master data
- Status: 40 - Published
- Products: Finance
- APQC: 9.1 Manage international funds/consolidation
- Functional area: Business process catalog > Record to report

Establish and manage distinct pools of cash or financial resources (funds) for specific purposes, integrating them with the general ledger for tracking and reporting. Process type: Setup.

### Create a fund in Dynamics 365 Finance (90.25.600.100)

- Work item type: Scenario
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Funds > Funds
- Menu item: $mi=LedgerFund
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Create a public sector fund with its number, name, and fund type so cash and financial resources can be segregated and tracked.

#### Create and configure a public sector fund in Dynamics 365 Finance (90.25.600.100.100)

- Work item type: System process
- Type: Master data
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Funds > Funds
- Menu item: $mi=LedgerFund
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

On the Funds page, create a fund with its fund number, fund name, and fund type.

Test cases:

- `90.25.600.100.100.100` Create a fund — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.600.100.100.200` View a fund — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.600.100.100.300` Delete a fund — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.
- `90.25.600.100.100.400` Create a public-sector fund — Test type: Create. Use New to enter a required project-supplied Fund number and optional Fund name, then use Save. Do not attempt to edit the captured read-only Fund type control.
- `90.25.600.100.100.500` Initiate deletion of a public-sector fund — Test type: Delete boundary. Select the project-supplied fund and click the captured Delete control.

#### Maintain treasurer's fund report parameters in Dynamics 365 Finance (90.25.600.100.200)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Chart of accounts > Accounts > Treasurer's fund accounts
- Menu item: &mi=Display:PSNTreasurerFundAccounts
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Maintain report grouping, closing-transaction, fund-name, suppression, and dimension-focus parameters for treasurer's fund reporting. Ask which fund reporting views are required and how closing transactions and zero balances should appear; listen for statutory layouts, fund-type grouping, and reconciliation differences.

Test cases:

- `90.25.600.100.200.100` Update the Group by fund type parameter — Test type: Update. Change one directly captured parameter and save it.

#### Maintain fund types in Dynamics 365 Finance (90.25.600.100.310)

- Work item type: System process
- Type: Master data
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Chart of accounts > Funds > Fund types
- Menu item: FundTypes
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Maintain the fund type classifications used to group public-sector funds for accounting and reporting.

Test cases:

- `90.25.600.100.310.100` Create fund types — Prerequisite: open the cached Fund types surface. Verify one concrete objective: create fund types using only captured controls and fields.
- `90.25.600.100.310.200` Delete fund types — Prerequisite: open the cached Fund types surface. Verify one concrete objective: delete fund types using only captured controls and fields.

## Manage escheatment (90.25.700.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- Functional area: Business process catalog > Record to report

Define the controlled process for identifying unclaimed checks, applying statutory timing rules, reviewing eligible balances, and recording escheatment outcomes in Dynamics 365 Finance.

### Process unclaimed checks through escheatment in Dynamics 365 Finance (90.25.700.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

#### Review and process checks eligible for escheatment in Dynamics 365 Finance (90.25.700.100.010)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Cash and bank management
- Products: Finance
- Menu path: Cash and bank management > Periodic tasks > Escheatment process
- Menu item: &mi=Display:EscheatmentProcess
- Functional area: Functional areas > Finance > Treasury > Cash and bank management

Use Escheatment process to perform the observed configuration task. Questions to ask include which business conditions determine Bank account, who owns exceptions affecting Date, and how changes affect downstream operations or reporting.

Test cases:

- `90.25.700.100.010.100` View Escheatment process — Prerequisites/setup: use an authorized user and representative Escheatment process data. Validate the observed view behavior on Escheatment process; the page must complete the action without unexpected validation or data loss.
