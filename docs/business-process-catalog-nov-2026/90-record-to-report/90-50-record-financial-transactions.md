# Record financial transactions (90.50.000.000)

End-to-end process: **Record to report** (90.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 9.3 Perform general accounting and reporting
- Functional area: Business process catalog > Record to report
- References: https://learn.microsoft.com/dynamics365/guidance/business-processes/record-to-report-record-financial-transactions

Efficiently recording financial transactions is a cornerstone of organizational success, serving as the bedrock for informed decision-making, compliance, and financial stability. In the realm of Dynamics 365, this process gains an extra layer of precision and agility, transforming the way businesses handle their financial data. The significance of recording financial transactions lies in its ability to provide a real-time, accurate snapshot of an organization's fiscal health. Dynamics 365 Finance and Business Central enhance this importance by streamlining the entire transaction recording process, offering robust tools and features that contribute to better financial management.

Implementing Dynamics 365 Finance involves navigating a series of crucial business processes to ensure seamless financial transaction recording. The overall processes include defining policies, setting approval workflows, managing ledger postings, recording entries, correcting vouchers, handling accruals, managing deferrals, and processing allocations. These steps collectively ensure accurate, real-time financial data. In a Dynamics 365 implementation, start with clear policies and early approval workflows, progressively addressing ledger management, journal entries, and voucher corrections. Strategic integration of accruals, deferrals, and allocations at different project stages maximizes the system's potential, optimizing financial transaction recording.

When embarking on a Dynamics 365 Finance implementation, addressing the aforementioned processes strategically is paramount. Begin by defining clear policies and procedures, setting the stage for a robust financial transaction recording system. Early in the project, establish the approval process for journals to ensure a streamlined workflow. As the implementation progresses, focus on managing ledger postings, recording journal entries, and correcting vouchers. Accruals, deferrals, and allocations should be methodically integrated into the system to enhance the accuracy and completeness of financial data. By approaching these processes thoughtfully at different stages of the project, organizations can unlock the full potential of Dynamics 365 Finance in revolutionizing their financial transaction recording practices.


## Record ledger entries (90.50.040.000)

- Work item type: Process
- Type: Transactional
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 9.3.2 Perform general accounting
- Functional area: Business process catalog > Record to report

Record financial transactions directly in the general ledger by creating, validating, and posting general journals; supports revenues/expenditures against funds, manual entries, automated/periodic posting, workflow approval, Excel publishing, advanced entries (accruals/reversals/recurring), bank fees, daily and periodic journals, and reversals. Process type: Transactional.

### Record revenues against funds in Dynamics 365 Finance (90.50.040.050)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

This scenario involves the systematic recording of revenue transactions against designated funds within Dynamics 365 Finance. The process ensures that all income streams are accurately allocated to the appropriate fund accounts, supporting robust financial reporting and compliance. Revenue entries are typically generated from sales, grants, or other income sources, and are posted to the general ledger with clear fund attribution, enabling organizations to track fund balances and usage in real time.

#### Record revenue against a fund using a general journal in Dynamics 365 Finance (90.50.040.050.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, create and post a general journal voucher that credits a revenue account and carries the Fund financial dimension so revenue is recorded against the correct fund.

Test cases:

- `90.50.040.050.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.050.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Process expenditures against funds in Dynamics 365 Finance (90.50.040.150)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

This scenario covers the recording and management of expenditures against specific funds in Dynamics 365 Finance. It ensures that all expenses are properly attributed to the correct fund accounts, maintaining compliance with fund restrictions and supporting accurate financial oversight. Expenditure processing includes invoice entry, expense allocation, and posting to the general ledger, with controls to prevent overspending and ensure fund integrity.

#### Record an expenditure against a fund using a general journal in Dynamics 365 Finance (90.50.040.150.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, create and post a general journal voucher that debits an expense account carrying the Fund financial dimension and credits the bank/payable account.

Test cases:

- `90.50.040.150.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.150.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Issue stop payments by canceling a check payment to record ledger entries in Dynamics 365 Business Central (90.50.040.151)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Issue stop payments by canceling a check payment

### Manually record journal entries in Dynamics 365 Finance (90.50.040.250)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic; &mi=LedgerJournalTable3
- Functional area: Functional areas > Finance > Accounting > Accounting

Manually recording journal entries are used to record financial transactions directly in General Ledger. These manual entries can include transactions that are not automatically posted by the system, such as adjusting entries, accruals, or other entries that require direct input.  Manually recording journal entries is a straightforward process that requires selecting the correct journal type, entering debit and credit lines, validating the entry, and then posting it to the General Ledger, By following these steps, you ensure accurate financial reporting and maintain proper internal controls for your organization's financial transactions. Things to consider while recording manual journal entries are such as use clear descriptions, ensure proper approval, maintain accuracy, use dimensions, follow posting periods, audit trail.

#### Manage LATAM check lifecycle (90.50.040.250.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: &mi=LedgerJournalTable3
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/dynamics365/finance/localizations/iberoamerica/ltm-checks-in-latam

Manage check operations by using LATAM-specific functionality in Dynamics 365 Finance, including accruing company-owned checks, depositing third-party checks, processing cancellations, and handling re-entries.

Test cases:

- `90.50.040.250.100.010` Manage a check deposit — Manage check operations by using LATAM-specific functionality in Dynamics 365 Finance, including accruing company-owned checks, depositing third-party checks, processing cancellations, and handling re-entries.
- `90.50.040.250.100.020` Manage a check cancellation — Manage check operations by using LATAM-specific functionality in Dynamics 365 Finance, including accruing company-owned checks, depositing third-party checks, processing cancellations, and handling re-entries.
- `90.50.040.250.100.030` Manage a check re-entry — Manage check operations by using LATAM-specific functionality in Dynamics 365 Finance, including accruing company-owned checks, depositing third-party checks, processing cancellations, and handling re-entries.
- `90.50.040.250.100.100` Manage a check accrual — Manage check operations by using LATAM-specific functionality in Dynamics 365 Finance, including accruing company-owned checks, depositing third-party checks, processing cancellations, and handling re-entries.

#### Manually record a general journal entry in Dynamics 365 Finance (90.50.040.250.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, manually create a journal batch, enter balanced voucher lines (account, debit/credit, offset, dimensions), validate, and post to the general ledger.

Test cases:

- `90.50.040.250.200.100` Create and post a manual journal entry — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.250.200.200` View a posted manual journal entry — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually record journal entries in Dynamics 365 Business Central (90.50.040.251)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Manually record journal entries

### Post journals automatically via periodic job in Dynamics 365 Finance (90.50.040.275)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Posting journal entries manually can be time consuming, especially when handling large volumes of transactions. To streamline the process, you can setup batch jobs that allows journal entries to be posted automatically at scheduled times. This feature helps automate the process of posting journal entries and ensure that financial records are updated in a timely and consistent manner. It can significantly improve efficiency and accuracy in your accounting process. By configuring batch jobs to run on a schedule, you can ensure that manual and recurring journal entries are automatically posted to the General Ledger without requiring manual intervention each time. This automation saves time, reduce the risk of errors, and ensures that financial records are always up to date. Be sure to monitor job's results and perform regular audits to ensure everything runs smoothly.

#### Post a general journal automatically by using a batch job in Dynamics 365 Finance (90.50.040.275.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, enter a journal and post it through a scheduled batch job (run in the background) so posting happens automatically on the defined recurrence.

Test cases:

- `90.50.040.275.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.275.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.275.100.300` Post the general journal in batch — Test type: Transactional (Batch). Starts from the Dynamics 365 home page; each step is one click.

### Post journals automatically via periodic job in Dynamics 365 Business Central (90.50.040.276)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Post journals automatically via periodic job

### Post journals manually in Dynamics 365 Finance (90.50.040.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Posting journal entries manually is a fundamental task to record financial transactions that are not automatically processed by the system. Manual journal entries can be used for variety of purpose, including adjustments, accruals, corrections, and more. The process of manually posting journals typically involves creating a journal entry, entering the necessary details (such as accounts, amounts, and descriptions), validating the journal and then posting it to the General Ledger. By following the best practices and ensuring that proper validations, descriptions, and dimensions are used, you can ensure that your manual journal entries are accurate, compliant, and transparent.

#### Post a general journal manually in Dynamics 365 Finance (90.50.040.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, create a journal, enter and validate its voucher lines, and post it manually to the general ledger.

Test cases:

- `90.50.040.300.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.300.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Post journals manually in Dynamics 365 Business Central (90.50.040.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Post journals manually

### Use Power Automate to review and approve journal entries in Dynamics 365 Finance (90.50.040.325)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Power Automate (formerly known as Microsoft Flows) allows you to automate workflows between various apps and services, you can use Power Automate to automate the review and approval process for journal entries. This can help streamline the approval process, ensure consistency, and reduce manual intervention for journal entry validation and posting. By using Power Automate, you can create an efficient and streamlined approval process that minimize manual work and enhance accuracy. This workflow helps ensure that journal entries are reviewed by the appropriate stake holders and, once approved, can be automatically posted to the General Ledger or rejected as needed. With Power Automate, you can integrate other systems, send notifications, and even handle conditional logic based on the approval outcome., making the entire process more efficient and transparent.

#### Submit a general journal to workflow for review and approval in Dynamics 365 Finance (90.50.040.325.100)

- Work item type: System process
- Type: Governance
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, submit a journal to the review-and-approval workflow; once approved it can be posted. Power Automate can automate notifications and the approval outcome.

Test cases:

- `90.50.040.325.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.325.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.325.100.300` Submit a general journal to workflow — Test type: Transactional (Workflow). Starts from the Dynamics 365 home page; each step is one click.

### Use Power Automate to review and approve journal entries in Dynamics 365 Business Central (90.50.040.326)

- Work item type: Scenario
- Type: Governance
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Use Power Automate to review and approve journal entries

### Publish journal lines from Excel in Dynamics 365 Finance (90.50.040.375)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

To publish journal lines from an Excel file into Dynamics 365 Finance and Operations, you can use the Excel Add-In or import functionality.  Tips and Best practice: * Field Mappings: Ensure mandatory fields such as account, amount, currency, and date are field.  * Templates: Always use the official Dynamics 365 templates to avoid structure issues.  * Validation: Use the Validate option before importing to minimize errors.  * Security: Ensure you have the necessary permissions to update data.

#### Publish general journal lines from Excel in Dynamics 365 Finance (90.50.040.375.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, use Open lines in Excel to enter voucher lines in the Excel add-in, publish them back to the journal, then validate and post.

Test cases:

- `90.50.040.375.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.375.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.375.100.300` Publish journal lines from Excel — Test type: Transactional (Excel). Starts from the Dynamics 365 home page; each step is one click.

### Publish journal lines from Excel in Dynamics 365 Business Central (90.50.040.376)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Publish journal lines from Excel

### Record advanced ledger entries in Dynamics 365 Finance (90.50.040.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Recording advanced ledger entries involves creating and posting entries for scenarios like accrual, deferrals, or allocations.  * Accrual Entries: If recording accruals for future periods, define an accrual scheme and ensure proper period coverage.  * Reversals: Use Reversal functionality for temporary entries, ensuring they reverse on the specified date.  * Recurring Entries: For repetitive advanced entries, use the Periodic Journal feature.

#### Record advanced ledger entries (accruals, reversals, recurring) using a general journal in Dynamics 365 Finance (90.50.040.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, record advanced entries: apply accrual schemes, schedule reversals, and use periodic journals for recurring transactions; validate and post.

Test cases:

- `90.50.040.400.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.400.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.400.100.300` Reverse a posted general journal — Test type: Transactional (Reverse). Starts from the Dynamics 365 home page; each step is one click.

### Record advanced ledger entries in Dynamics 365 Business Central (90.50.040.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Record advanced ledger entries

### Record bank fees and interest in Dynamics 365 Finance (90.50.040.425)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

To record bank fees and interest, you can use the General Journal or the Bank Reconciliation process. Tips and best practices are below.  * Use Financial Dimensions: Apply dimensions (e.g. cost center or department) to properly allocate the expense or revenue.  * Set Up Bank Fee Accounts: Predefine ledger accounts for bank fees and interest income in your chart of accounts.  * Recurring Transactions: Use Periodic Journals for recurring bank fees or interest.  * Separate Journal Lines: Use separate journal lines for each type of transaction (fees, interest) for better reporting.

#### Record bank fees and interest using a general journal in Dynamics 365 Finance (90.50.040.425.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, create and post a general journal that debits the bank-fee expense (or credits interest income) and offsets the bank account.

Test cases:

- `90.50.040.425.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.425.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record bank fees and interest in Dynamics 365 Business Central (90.50.040.426)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Record bank fees and interest

### Record daily journals in Dynamics 365 Finance (90.50.040.450)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Daily journals capture routine financial transactions, such as cash receipts, payments, and adjustments, ensuring timely and accurate updates to the general ledger. Dynamics 365 Finance supports daily journal entry with configurable templates and approval workflows.

#### Record a daily general journal in Dynamics 365 Finance (90.50.040.450.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, create and post a daily general journal capturing routine transactions such as cash receipts, payments, and adjustments.

Test cases:

- `90.50.040.450.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.450.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record daily journals in Dynamics 365 Business Central (90.50.040.451)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Record daily journals

### Record periodic journals in Dynamics 365 Finance (90.50.040.475)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Recording periodic journals is useful for recurring transactions like rent, subscriptions, depreciation, or other repeating expenses and revenues. These are journal entries that occur at regular intervals (e.g. monthly, quarterly, yearly) and are use to automate routine accounting tasks. This functionality is ideal for organizations that need to streamline repetitive financial transactions while maintaining control and auditability in their accounting processes.

#### Record and post a periodic general journal in Dynamics 365 Finance (90.50.040.475.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, save recurring voucher lines as a periodic journal and retrieve them into a new journal for recurring posting; validate and post.

Test cases:

- `90.50.040.475.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.475.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.475.100.300` Save and retrieve a periodic journal — Test type: Transactional (Periodic). Starts from the Dynamics 365 home page; each step is one click.

### Record periodic journals in Dynamics 365 Business Central (90.50.040.476)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Record periodic journals

### Reverse journal entries in Dynamics 365 Finance (90.50.040.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

The term reverse journal entries refer to the process of creating a new journal entry that negates or cancel the effect of previously posted journal entry. This is typically done to correct errors, adjust entries for specific accounting periods, or handle temporary accruals. It will simplify error correction, ensure cleaner accounting records, automates temporary adjustments, and saving time.

#### Reverse a posted general journal entry in Dynamics 365 Finance (90.50.040.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, select a posted journal and create a reversing entry (Reversing entry + Reversing date, or the Reverse action) that negates the original posting.

Test cases:

- `90.50.040.500.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.500.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.040.500.100.300` Reverse a posted general journal — Test type: Transactional (Reverse). Starts from the Dynamics 365 home page; each step is one click.

### Reverse journal entries in Dynamics 365 Business Central (90.50.040.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Reverse journal entries

### Import and post journals manually in Dynamics 365 Finance with a single action using Avantiico's AMCS Solution (90.50.040.601)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Upload a file and have ledger journals validate and post automatically in the same action using Avantiico's AMCS Solution.  This allows the import of many lines into many legal entities simultanously and will result in journals being created and processed in each respective legal entity.

### Import journals into many legal entities from a single file in Dynamics 365 Finance using Avantiico's AMCS Solution (90.50.040.602)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Upload a file to create separate ledger journals in multiple legal entities using Avantiico's AMCS Solution.  This allows the import of many lines into many legal entities simultanously and will result in journals being created and processed in each respective legal entity.

### Ingest journals from Azure storage automatically using Avantiico's AMCS Solution (90.50.040.603)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Ingest and archive a file from an Azure storage or blob location and create ledger journals for one or many legal entities automatically using Avantiico's AMCS Solution.  This allows the import of many lines into many legal entities simultanously and will result in journals being created and processed in each respective legal entity.

### Ingest journals from Sharepoint location automatically using Avantiico's AMCS Solution (90.50.040.604)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Ingest and archive a file from a Sharepoint location and create ledger journals for one or many legal entities automatically using Avantiico's AMCS Solution.  This allows the import of many lines into many legal entities simultanously and will result in journals being created and processed in each respective legal entity.

### Ingest journals from SFTP location automatically using Avantiico's AMCS Solution (90.50.040.605)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Ingest and archive a file from an SFTP location and create ledger journals for one or many legal entities automatically using Avantiico's AMCS Solution.  This allows the import of many lines into many legal entities simultanously and will result in journals being created and processed in each respective legal entity.

### Ingest journals via API into one or many legal entities in Dynamics 365 Finance using Avantiico's AMCS Solution (90.50.040.606)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Receive an API request to create ledger journals process them automatically using Avantiico's AMCS Solution.  This allows the import of many lines into many legal entities simultanously and will result in journals being created and processed in each respective legal entity.

### Submit imported journals to workflow automatically using Avantiico's AMCS Solution (90.50.040.607)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- ISV solution: Avantiico AMCS (Avantiico)
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/saas/avantiico-5116296.multi-company-automation?tab=overview

Qualified journals can be automatically submitted to workflow via a batch job using Avantiico's AMCS Solution.  After a journal has been uploaded into many legal entities this allows workflow to be started without having to manually submit each journal.

### Record equipment installation and removal costs in Dynamics 365 Supply Chain Management (90.50.040.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Accounting

### Record interdepartmental fleet parts costs in Dynamics 365 Supply Chain Management (90.50.040.701)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Accounting

### Record costs for delivered uninvoiced fleet equipment sales in NAXT365 (90.50.040.702)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://marketplace.microsoft.com/en-us/product/xapt.16ef281f-c220-4739-b8e9-7f45644b419c?tab=overview
- Partner references: https://xapt.com/our-solutions/naxt-features/rental/

### Draft journal entries with Accounting for Cowork (90.50.040.710)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Accounting > Accounting
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins

Accountants use Copilot Cowork with the Accounting for Cowork plugin to draft journal entries from trial balances, general ledger detail, and supporting documents they provide. They review the drafted entries, account mappings, and amounts before posting them to the system of record through their normal approval process.

## Record intercompany transactions (90.50.043.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2 Perform general accounting
- Functional area: Business process catalog > Record to report

Intercompany transactions in Dynamics 365 finance and operations apps enable organizations with multiple legal entities to process financial activities between those entities. The platform automates reciprocal entries, ensures proper elimination of intercompany balances during consolidation, and supports configurable workflows for approval and posting. Intercompany agreements, pricing, and tax implications are managed within the system.

### Process intercompany transactions in Dynamics 365 Finance (90.50.043.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Processing intercompany transactions in Dynamics 365 Finance enables organizations to record, manage, and reconcile financial activities between legal entities within the same corporate group. The system supports automated posting of intercompany sales, purchases, charges, and allocations, ensuring that transactions are accurately reflected in both the originating and receiving entities’ ledgers. Dynamics 365 finance and operations apps provides robust controls for intercompany agreements, pricing, tax handling, and currency conversions, and facilitates seamless reconciliation and elimination during financial consolidation. The solution is designed to streamline intercompany accounting, reduce manual intervention, and maintain audit trails for compliance and transparency.

### Process intercompany transactions in Dynamics 365 Business Central (90.50.043.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

## Record cost accounting transactions (90.50.045.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.1.2 Perform cost accounting and control
- Functional area: Business process catalog > Record to report

Cost accounting in Dynamics 365 finance and operations apps enables organizations to track, allocate, and analyze costs across various dimensions (departments, projects, products). The system supports cost journals, allocations, and integration with operational modules. Cost centers and cost objects are defined for granular tracking, and reporting tools provide insights into cost behavior and profitability.

### Process budget data for cost accounting in Dynamics 365 Finance (90.50.045.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Processing budget data for cost accounting in Dynamics 365 Finance involves capturing, maintaining, and analyzing budgetary figures that support cost control and performance management. This scenario enables organizations to define cost accounting budgets at various levels (cost centers, projects, departments), allocate planned costs, and monitor actuals against budgeted figures. The system supports importing budget data, setting up budget models, and integrating with general ledger and cost accounting modules to facilitate variance analysis, forecasting, and strategic planning. Users can leverage built-in workflows for budget approval, track changes, and ensure compliance with internal financial policies. The scenario is designed to provide transparency and control over cost allocation, enabling proactive financial management and informed decision-making.

### Process general ledger data for cost accounting in Dynamics 365 Finance (90.50.045.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Processing general ledger (GL) data for cost accounting in Dynamics 365 Finance enables organizations to leverage core financial transactions for detailed cost analysis and allocation. This scenario involves extracting relevant GL entries, mapping them to cost objects (such as cost centers, projects, or activities), and applying cost allocation rules. The system supports automated and manual allocations, reconciliation between GL and cost accounting ledgers, and provides tools for tracking direct and indirect costs. Users can configure cost accounting policies, set up allocation bases, and generate reports that facilitate transparency and auditability. The integration between GL and cost accounting ensures that financial data is consistent, accurate, and available for management reporting and decision support.

### Process statistical measures for cost accounting in Dynamics 365 Finance (90.50.045.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Accounting

Processing statistical measures for cost accounting in Dynamics 365 Finance allows organizations to capture non-financial data (such as headcount, machine hours, square footage, or production units) that drive cost allocations and performance analysis. The scenario supports the definition and entry of statistical measures, linking them to cost objects and using them as allocation bases for indirect costs. Dynamics 365 finance and operations apps enables automated collection, validation, and reporting of statistical data, integrating it with financial transactions for comprehensive cost analysis. This functionality enhances the accuracy of cost allocations, supports activity-based costing, and provides management with actionable insights into operational efficiency and resource utilization.

#### View imported statistical measures in Dynamics 365 Finance (90.50.045.300.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Cost accounting
- Products: Supply Chain Management
- Menu path: Cost accounting > Imported data > Data entity > Imported statistical measures
- Menu item: $mi=CAMImportedStatisticalMeasure
- Functional area: Functional areas > Finance > Accounting > Accounting

Review the captured imported statistical-measure grid and its eight exact column labels. During discovery, ask how Accounting date, Dimension member name 1, and Dimension member name 2 should be defined, who approves changes, and which downstream business decisions constrain the configuration? Listen for conflicting definitions, inconsistent use of Accounting date, missing ownership, or dependencies that require a separate design decision.

Test cases:

- `90.50.045.300.100.100` View imported statistical measures — Open the captured read-only grid and confirm each captured imported statistical-measure column.

#### Create and configure statistical measure provider template in Dynamics 365 Finance (90.50.045.300.810)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: Cost accounting
- Products: Finance
- Menu path: Cost accounting > Setup > Statistical measure provider templates
- Menu item: CAMAXStatisticalMeasureProviderTemplate
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Statistical measure provider templates surface to create and configure statistical measure provider template in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.50.045.300.810.100` View statistical measure provider template — Prerequisite: open the cached Statistical measure provider templates page and perform one profile-supported objective: View statistical measure provider template. Do not infer continuation beyond captured controls.
- `90.50.045.300.810.200` Show list — Prerequisite: open the cached Statistical measure provider templates page and perform one profile-supported objective: Show list. Do not infer continuation beyond captured controls.
- `90.50.045.300.810.300` Show filters — Prerequisite: open the cached Statistical measure provider templates page and perform one profile-supported objective: Show filters. Do not infer continuation beyond captured controls.
- `90.50.045.300.810.400` Open in Microsoft Office — Prerequisite: open the cached Statistical measure provider templates page and perform one profile-supported objective: Open in Microsoft Office. Do not infer continuation beyond captured controls.

## Revalue inventory (90.50.048.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.1.2.1 Perform inventory accounting
- Functional area: Business process catalog > Record to report

Inventory revaluation in Dynamics 365 finance and operations apps allows organizations to adjust the value of inventory items based on market conditions, cost changes, or accounting policies. The process supports periodic and ad-hoc revaluations, with audit trails and approval workflows. Adjustments impact both inventory and financial ledgers, ensuring accurate financial reporting.

### Activate new standard costs and revalue on hand inventory in Dynamics 365 Finance (90.50.048.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

This scenario involves updating the standard cost for inventory items in Dynamics 365 Finance. When new standard costs are activated, the system automatically recalculates the value of on-hand inventory to reflect the updated costs. This process ensures that inventory valuation aligns with current cost structures, supporting accurate financial reporting and compliance with accounting standards. The revaluation is typically performed at period-end or when significant cost changes occur, and it impacts both the general ledger and inventory subledger.

### Activate new standard costs and revalue on hand inventory in Dynamics 365 Business Central (90.50.048.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

### Adjust on hand inventory moving average value in Dynamics 365 Finance (90.50.048.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

This scenario covers the adjustment of inventory values calculated using the moving average costing method. In Dynamics 365 Finance, moving average cost is recalculated as inventory transactions occur, but manual adjustments may be necessary to correct discrepancies or reflect business decisions. Adjustments ensure that the inventory valuation remains accurate and supports reliable financial statements. The process typically involves journal entries that update both the inventory subledger and the general ledger.

### Adjust on hand inventory moving average value in Dynamics 365 Business Central (90.50.048.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

### Manually adjust on hand inventory values in Dynamics 365 Finance (90.50.048.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

This scenario allows users to manually adjust the value of on-hand inventory in Dynamics 365 Finance. Manual adjustments are typically used to correct errors, account for write-offs, or reflect physical inventory counts. The process involves creating adjustment journals that update inventory records and the general ledger, ensuring that financial statements accurately reflect inventory holdings.

### Manually adjust on hand inventory values in Dynamics 365 Business Central (90.50.048.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

### Manually adjust specific receipt values for on hand inventory in Dynamics 365 Finance (90.50.048.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

This scenario involves adjusting the value of specific inventory receipts in Dynamics 365 Finance. Adjustments may be required due to errors in receipt processing, changes in supplier pricing, or post-receipt cost allocations. The process ensures that each receipt’s value accurately reflects the true cost, supporting precise inventory valuation and financial reporting.

### Manually adjust specific receipt values for on hand inventory in Dynamics 365 Business Central (90.50.048.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Inventory valuation

## Correct ledger vouchers (90.50.050.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2 Perform general accounting
- Functional area: Business process catalog > Record to report

Identify and amend erroneous general ledger entries by reversing posted vouchers or posting new correcting vouchers, with full audit trails. Process type: Transactional.

### Create a reversing entry in Dynamics 365 Finance (90.50.050.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Creating a reversing entry is a straightforward process and is typically used for journals that need to be reversed in the next period, such as accruals or temporary adjustments.  Key points to consider: * Reversing entries are typically done for temporary adjustments that need to be cleared in the next period (such as accruals, provisions, etc.). * Ensure the opposite entry is posted for each line in the original journal.  * Set the reversal date appropriately to match your accounting period.  * You can use Reverse button to automate this process, especially for previously posted journals.

#### Create a reversing entry in Dynamics 365 Finance (90.50.050.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, create a reversing entry for a posted journal by setting the Reversing entry option and reversal date (or using the Reverse action) so the original posting is negated in the target period.

Test cases:

- `90.50.050.100.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.050.100.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.050.100.100.300` Reverse a posted general journal — Test type: Transactional (Reverse). Starts from the Dynamics 365 home page; each step is one click.

### Create a reversing entry in Dynamics 365 Business Central (90.50.050.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Create a reversing entry

### Manually correct a voucher by posting a new voucher in Dynamics 365 Finance (90.50.050.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Manually correcting a voucher involves creating a new journal entry (voucher) to correct the original one. This process is typically used when there is an error in an already posted journal that cannot be reversed directly, or if you want to adjust entries without using automatic reversal.  Key points to consider.  * Documentation: Always ensure that you document the reason for the correction. It helps to maintain a clear audit trail.  * Approval Workflows: Depending on your organization's internal controls, you may need approval before posting the correcting entry.  * Journal names and types: Use distinct journal names for corrections to avoid confusion and to facilitate better tracking reports.

#### Correct a posted voucher by posting a new general journal voucher in Dynamics 365 Finance (90.50.050.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On the General journals page, post a new correcting general journal voucher that adjusts the erroneous entry, using a distinct journal name and a documented description for the audit trail.

Test cases:

- `90.50.050.200.100.100` Create and post a general journal — Test type: Transactional (Create + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.050.200.100.200` View a posted general journal — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Manually correct a voucher by posting a new voucher in Dynamics 365 Business Central (90.50.050.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Manually correct a voucher by posting a new voucher

## Manage accruals (90.50.060.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2 Perform general accounting
- Functional area: Business process catalog > Record to report

Recognize expenses and revenues in the correct accounting periods by creating accrual schemes and applying them to general journal vouchers. Process type: Transactional.

### Create accrual schemes in Dynamics 365 Finance (90.50.060.100)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Accrual schemes
- Menu item: $mi=LedgerAccrualTable
- Functional area: Functional areas > Finance > Accounting > Accounting

Creating accrual schemes in Dynamics 365 Finance enables organizations to automate the recognition of expenses and revenues over multiple accounting periods. Accrual schemes define the rules for distributing financial transactions, such as prepaid expenses or deferred revenues, across future periods. This ensures compliance with accounting standards and provides accurate financial reporting by matching income and expenses to the periods in which they are incurred.

#### Create and configure a ledger accrual scheme in Dynamics 365 Finance (90.50.060.100.100)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Accrual schemes
- Menu item: $mi=LedgerAccrualTable
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Accrual schemes page, create an accrual scheme that defines the debit and credit accounts, voucher option, accrual basis, period frequency, and number of occurrences used to spread an amount across periods.

Test cases:

- `90.50.060.100.100.100` Create an accrual scheme — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.060.100.100.200` View an accrual scheme — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.060.100.100.300` Update an accrual scheme — Test type: Update. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.060.100.100.400` Delete an accrual scheme — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Maintain accrual schemes in Dynamics 365 Finance (90.50.060.100.310)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Accrual schemes
- Menu item: LedgerAccrualTable
- Functional area: Functional areas > Finance > Accounting > Accounting

Maintain accrual scheme identification, ledger accounts and recognition schedule settings for allocating journal amounts across periods.

Test cases:

- `90.50.060.100.310.100` Create accrual schemes — Prerequisite: open the cached Accrual schemes surface. Verify one concrete objective: create accrual schemes using only captured controls and fields.
- `90.50.060.100.310.200` Delete accrual schemes — Prerequisite: open the cached Accrual schemes surface. Verify one concrete objective: delete accrual schemes using only captured controls and fields.

### Create accrual schemes in Dynamics 365 Business Central (90.50.060.101)

- Work item type: Scenario
- Type: Setup
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Create accrual schemes

### Process ledger accruals in Dynamics 365 Finance (90.50.060.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Processing ledger accruals ensures that expenses or revenues are recognized in the correct period, even when the corresponding cash flow has not occurred yet. The process involves generating and posting accrual entries in the general ledger based on predefined accrual schemes. Set the correct accrual frequency. Ensure the reversal process is correctly configured to prevent accruals from being carried forward indefinitely. Validate that the amounts and dimensions in the accrual entries are accurate before posting.

#### Apply and post ledger accruals on a general journal in Dynamics 365 Finance (90.50.060.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On a general journal voucher, apply a ledger accrual scheme (Functions > Ledger accruals) to spread the amount across periods, then validate and post so the accrual and its future recognitions are generated.

Test cases:

- `90.50.060.200.100.100` Apply a ledger accrual to a voucher and post — Test type: Transactional (Apply + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.060.200.100.200` View a posted accrual voucher — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Process ledger accruals in Dynamics 365 Business Central (90.50.060.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Process ledger accruals

### Record  expense accruals in Dynamics 365 Finance (90.50.060.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Recording expense accruals in Dynamics 365 Finance allows organizations to recognize expenses that have been incurred but not yet paid, ensuring that financial statements reflect true liabilities. The system supports manual and automated entry of expense accruals, linking them to relevant accounts and periods. This process is essential for accurate period-end closing and financial reporting.

#### Record an expense accrual using a general journal in Dynamics 365 Finance (90.50.060.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On a general journal voucher, apply the accrual scheme to an expense account and post so the expense is recognized across the correct periods.

Test cases:

- `90.50.060.300.100.100` Apply a ledger accrual to a voucher and post — Test type: Transactional (Apply + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.060.300.100.200` View a posted accrual voucher — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Record expense accruals  in Dynamics 365 Business Central (90.50.060.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

### Payables accruals in Dynamics 365 Finance (90.50.060.400)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

#### Record a payables accrual using a general journal in Dynamics 365 Finance (90.50.060.400.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On a general journal voucher, apply the accrual scheme to a payables/liability account and post so the outstanding obligation is recognized.

Test cases:

- `90.50.060.400.100.100` Apply a ledger accrual to a voucher and post — Test type: Transactional (Apply + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.060.400.100.200` View a posted accrual voucher — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Payables accruals in Dynamics 365 Business Central (90.50.060.401)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Payables accruals in Dynamics 365 Finance refer to the recognition of liabilities for goods and services received but not yet invoiced. The system enables users to record accruals for accounts payable, ensuring that expenses are matched to the correct period and that financial statements accurately reflect outstanding obligations.

### Revenue accruals in Dynamics 365 Finance (90.50.060.500)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

Revenue accruals in Dynamics 365 Finance allow organizations to recognize revenue earned but not yet invoiced, supporting compliance with revenue recognition standards. The system automates the calculation and posting of revenue accruals, linking them to relevant contracts, projects, or sales orders, and distributing amounts across appropriate periods.

#### Record a revenue accrual using a general journal in Dynamics 365 Finance (90.50.060.500.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal entries > General journals
- Menu item: $mi=LedgerJournalTable3Classic
- Functional area: Functional areas > Finance > Accounting > Accounting

On a general journal voucher, apply the accrual scheme to a revenue account and post so earned revenue is recognized across the correct periods.

Test cases:

- `90.50.060.500.100.100` Apply a ledger accrual to a voucher and post — Test type: Transactional (Apply + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.060.500.100.200` View a posted accrual voucher — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.

### Revenue accruals in Dynamics 365 Business Central (90.50.060.501)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

## Manage deferrals (90.50.070.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2 Perform general accounting
- Functional area: Business process catalog > Record to report

Postpone recognition of income or expenses to future periods using deferral templates and scheduled recognition. Process type: Transactional.

### Set up deferrals in Dynamics 365 Finance (90.50.070.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Revenue and expense deferrals > Deferral templates
- Menu item: $mi=SubBillDeferralTemplates
- Functional area: Functional areas > Finance > Accounting > Accounting

Setting up deferrals is essential for mapping revenue and expense recognition over time. Deferrals are used when you need to allocate an amount over multiple periods, such as period expenses (insurance, rent) or unearned revenue, where the recognition happens in future periods instead of the period in which the transaction occurred. Use deferral templates to standardize the deferral process for recurring transactions like rent, insurance, or subscriptions. Deferrals can be automated to save time, maintain clear descriptions in the deferral entries for audit purpose, and ensure that the system is correctly set to reverse deferrals.

#### Create a revenue and expense deferral template in Dynamics 365 Finance (90.50.070.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Revenue and expense deferrals > Deferral templates
- Menu item: $mi=SubBillDeferralTemplates
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Deferral templates page, create a deferral template with a period frequency, then add schedule lines (recognized/skipped periods) that define how an amount is recognized over time.

Test cases:

- `90.50.070.100.100.100` Create a deferral template — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.070.100.100.200` View a deferral template — Test type: Read. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.070.100.100.300` Delete a deferral template — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

### Set up deferrals in Dynamics 365 Business Central (90.50.070.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Set up deferrals

### Process deferrals in Dynamics 365 Finance (90.50.070.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Revenue and expense deferrals > Deferral processing
- Menu item: $mi=SubBillDeferralBalance
- Functional area: Functional areas > Finance > Accounting > Accounting

Processing deferrals involves recognizing expenses or revenues over time based on predefined deferral templates. Ensure that deferrals template is already set up for the type of transaction you're processing (e.g. prepaid rent, deferred revenue). Ensure that deferral templates reflect the correct accounts, methods, and period types for accurate processing. Regularly reconcile deferral accounts to ensure proper recognition and alignment with financial reports. Maintain clear record of deferral transactions for compliance and audit purpose. Automate or schedule reversals to simplify corrections if necessary.

#### Create and recognize deferral schedules in Dynamics 365 Finance (90.50.070.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Journal setup > Revenue and expense deferrals > Deferral processing
- Menu item: $mi=SubBillDeferralBalance
- Functional area: Functional areas > Finance > Accounting > Accounting

Using the Revenue and expense deferrals add-in, attach a deferral template to a transaction to create a deferral schedule, then run the recognition process to post the deferral into each period.

Test cases:

- `90.50.070.200.100.100` Recognize a deferral schedule — Test type: Transactional (Recognize + Post). Starts from the Dynamics 365 home page; each step is one click.

### Process deferrals in Dynamics 365 Business Central (90.50.070.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Process deferrals

## Process allocations (90.50.080.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 9.3.2.3 Process allocations
- Functional area: Business process catalog > Record to report

Distribute costs or revenues across accounts, departments, or projects using ledger allocation rules and allocation journals. Process type: Transactional.

### Define main account allocation terms in Dynamics 365 Finance (90.50.080.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Allocations > Ledger allocation rules
- Menu item: $mi=LedgerAllocationRule
- Functional area: Functional areas > Finance > Accounting > Accounting

Main account allocation are used to define how balances in a specific main account are distributed automatically across other accounts or financial dimensions. These terms are particularly helpful for automating the distribution of shared expenses or revenues, like allocating utility costs across departments. Allocation rules must align with active dimensions. Maintain clear documentation of allocation rules for audit purpose and allocation rules must align with active dimensions. Run periodic reports (e.g. Trial balance, Income Statement) to ensure allocations are accurate and reflect business requirements.

#### Create and configure a ledger allocation rule in Dynamics 365 Finance (90.50.080.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Allocations > Ledger allocation rules
- Menu item: $mi=LedgerAllocationRule
- Functional area: Functional areas > Finance > Accounting > Accounting

On the Ledger allocation rules page, create an allocation rule with its effective and expiration dates, then define the allocation source and destination so balances are distributed automatically across accounts and dimensions.

Test cases:

- `90.50.080.100.100.100` Create an allocation rule — Test type: Create. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.080.100.100.200` Define the allocation source — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.080.100.100.300` Define the allocation destination — Test type: Add. Starts from the Dynamics 365 home page; each step is one click.
- `90.50.080.100.100.400` Delete an allocation rule — Test type: Delete. Starts from the Dynamics 365 home page; each step is one click.

#### Create and maintain a ledger allocation basis in Dynamics 365 Finance (90.50.080.100.200)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Allocations > Ledger allocation basis
- Menu item: &mi=Display:LedgerAllocationBasisRule
- Functional area: Functional areas > Finance > Accounting > Accounting

Create and maintain the measurable driver used by ledger allocation rules. Ask how the driver is measured, who owns periodic values, and how late or zero-driver periods are handled; listen for spreadsheet allocations, disputed ownership, and changing dimension structures.

Test cases:

- `90.50.080.100.200.100` Create a ledger allocation basis — Test type: Create. Create a basis using the exact New action and captured Basis ID and Description samples.

#### Maintain ledger allocation rule in Dynamics 365 Finance (90.50.080.100.310)

- Work item type: System process
- Type: Setup
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Allocations > Ledger allocation rules
- Menu item: LedgerAllocationRule
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Ledger allocation rule surface to perform the profile-supported setup and maintenance actions for ledger allocation rule. Steps stay within cached form controls and stop at any uninspected continuation boundary.

Test cases:

- `90.50.080.100.310.100` Create ledger allocation rule — Prerequisite: open the cached Ledger allocation rule surface. Verify one concrete objective: create ledger allocation rule using only captured controls and fields.
- `90.50.080.100.310.200` Delete ledger allocation rule — Prerequisite: open the cached Ledger allocation rule surface. Verify one concrete objective: delete ledger allocation rule using only captured controls and fields.
- `90.50.080.100.310.300` Source for ledger allocation rule — Prerequisite: open the cached Ledger allocation rule surface. Verify one concrete objective: source for ledger allocation rule using only captured controls and fields.
- `90.50.080.100.310.400` Destination for ledger allocation rule — Prerequisite: open the cached Ledger allocation rule surface. Verify one concrete objective: destination for ledger allocation rule using only captured controls and fields.

### Define main account allocation terms in Dynamics 365 Business Central (90.50.080.101)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Define main account allocation terms

### Process ledger allocation journals in Dynamics 365 Finance (90.50.080.200)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Allocations > Ledger allocation rules
- Menu item: $mi=LedgerAllocationRule
- Functional area: Functional areas > Finance > Accounting > Accounting

Ledger allocation journals allow you to automate the distribution of amounts in ledger account across multiple accounts or financial dimensions. This is useful for tasks such as distributing costs, revenues, or other balances across departments, cost centers, or projects. Ensure allocation rules are up to date and accurately reflect the desired distribution criteria. Always validate journals before posting to catch errors in setup or data entry. Maintain documentation for allocation rules and journals for compliance and auditing purpose. if errors occur, you can reverse allocation entries by posting a correcting journal.

#### Process a ledger allocation journal in Dynamics 365 Finance (90.50.080.200.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: General ledger
- Products: Finance
- Menu path: General ledger > Allocations > Ledger allocation rules
- Menu item: $mi=LedgerAllocationRule
- Functional area: Functional areas > Finance > Accounting > Accounting

Run an allocation rule to generate an allocation journal that distributes balances across accounts and dimensions, then validate and post the resulting journal.

Test cases:

- `90.50.080.200.100.100` Generate and post an allocation journal — Test type: Transactional (Process + Post). Starts from the Dynamics 365 home page; each step is one click.

#### Create and configure period allocation category in Dynamics 365 Finance (90.50.080.200.210)

- Work item type: System process
- Type: Setup
- Status: 30 - Updated
- Module: General ledger
- Products: Finance
- Menu path: General Ledger > Ledger setup > Period allocation categories
- Menu item: LedgerAllocateKey
- Functional area: Functional areas > Finance > Accounting > Accounting

Use the captured Period allocation categories surface to create and configure period allocation category in Dynamics 365 Finance. Stay within the cached profile controls and stop at any uninspected dialog or action boundary.

Test cases:

- `90.50.080.200.210.100` Create period allocation category — Create a period allocation category header and its core definition line using approved company, period key, Name, Fixed choice, interval, time unit and percentage. Save the header before opening its Lines. Keep the header and child form contexts distinct and verify the saved line under the same period key. If requested financial dimensions are unavailable for the ledger, stop before saving that dimension-dependent line; do not change ledger account structures as part of this test.
- `90.50.080.200.210.200` View period allocation category — Prerequisite: open the cached Period allocation categories page and perform one profile-supported objective: View period allocation category. Do not infer continuation beyond captured controls.
- `90.50.080.200.210.300` Copy — Prerequisite: open the cached Period allocation categories page and perform one profile-supported objective: Copy. Do not infer continuation beyond captured controls.
- `90.50.080.200.210.400` Delete period allocation category — Prerequisite: open the cached Period allocation categories page and perform one profile-supported objective: Delete period allocation category. Do not infer continuation beyond captured controls.

### Process ledger allocation journals in Dynamics 365 Business Central (90.50.080.201)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Accounting > Accounting

Process ledger allocation journals

## Record tax commitments (90.50.090.000)

- Work item type: Process
- Type: Analytical
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork
- APQC: 9.9.2 Process taxes
- Functional area: Business process catalog > Record to report

Capture and settle tax liabilities arising from business transactions by running the settle-and-post sales tax procedure and reporting to authorities. Process type: Transactional.

### Analyze and settle taxes in Dynamics 365 Finance (90.50.090.100)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

The "Analyze and Settle Taxes" scenario in Dynamics 365 Finance enables organizations to systematically review, calculate, and reconcile tax obligations across various jurisdictions. Leveraging Dynamics 365 finance and operations apps’s integrated tax engine, users can automate tax determination based on transaction data, validate tax calculations, and ensure compliance with local, state, and federal regulations. The system supports multi-entity tax analysis, provides audit trails, and facilitates the settlement of tax liabilities through configurable workflows, ensuring accuracy and transparency in financial reporting.

#### Settle and post sales tax for a settlement period in Dynamics 365 Finance (90.50.090.100.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Run the Settle and post sales tax procedure for a settlement period to calculate and post the sales tax settlement voucher.

Test cases:

- `90.50.090.100.100.100` Settle and post sales tax — Test type: Transactional (Settle + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.090.100.100.200` Run the settlement without a settlement period — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

### Report tax and financial data to authorities in Dynamics 365 Finance (90.50.090.200)

- Work item type: Scenario
- Type: Analytical
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

The "Report Tax and Financial Data to Authorities" scenario in Dynamics 365 Finance streamlines the preparation and submission of statutory tax filings and financial disclosures. Dynamics 365 finance and operations apps provides configurable templates for various tax forms, supports electronic filing formats, and automates the extraction of required data from financial transactions. The solution ensures compliance with regulatory requirements, maintains a repository of submitted reports, and offers audit capabilities to track changes and submissions.

#### Settle sales tax and produce the tax authority report in Dynamics 365 Finance (90.50.090.200.100)

- Work item type: System process
- Type: Analytical
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Run the Settle and post sales tax procedure with Print report enabled to settle the period and produce the sales tax payment report for submission to authorities.

Test cases:

- `90.50.090.200.100.100` Settle and post sales tax — Test type: Transactional (Settle + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.090.200.100.200` Run the settlement without a settlement period — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

### Pay tax authorities in Dynamics 365 Finance (90.50.090.300)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

The "Pay Tax Authorities" scenario in Dynamics 365 Finance manages the end-to-end process of remitting tax payments to governmental agencies. The system tracks tax liabilities, schedules payments, and supports multiple payment methods. Automated workflows ensure payment approvals, generate payment files, and reconcile payments against tax obligations. Dynamics 365 finance and operations apps provides visibility into payment status, maintains audit trails, and integrates with banking systems for secure transactions.

#### Settle sales tax to generate the tax payable in Dynamics 365 Finance (90.50.090.300.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

Run the Settle and post sales tax procedure to post the settlement and create the tax payable to the authority; the payment is then made through Accounts payable.

Test cases:

- `90.50.090.300.100.100` Settle and post sales tax — Test type: Transactional (Settle + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.090.300.100.200` Run the settlement without a settlement period — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.

### Pay tax authorities in Dynamics 365 Business Central (90.50.090.301)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Business Central
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

### Prepare tax workpapers with Accounting for Cowork (90.50.090.400)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax
- References: https://learn.microsoft.com/copilot/cowork/cowork-available-plugins

Tax and accounting teams use Copilot Cowork with the Accounting for Cowork plugin to assemble tax workpapers and supporting schedules from ledger data, trial balances, and documents they provide. Professionals review calculations and tax treatments before the workpapers support filings or are shared with advisors.

### Calculate and record rental tax commitments in Dynamics 365 Supply Chain Management (90.50.090.700)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Products: Supply Chain Management
- Menu path: Rental Management
- Functional area: Functional areas > Finance > Tax and compliance > Sales and use tax

## Pay taxes (90.50.100.000)

- Work item type: Process
- Type: Transactional
- Status: 40 - Published
- Products: Finance
- APQC: 9.9.2 Process taxes
- Functional area: Business process catalog > Record to report

Process payments for tax liabilities to authorities: settle the sales tax period to create the payable and remit payment. Process type: Transactional.

### Pay taxes in Dynamics 365 Finance (90.50.100.100)

- Work item type: Scenario
- Type: Transactional
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

The "Pay taxes" scenario in Dynamics 365 Finance encompasses the end-to-end process of calculating, validating, and remitting tax obligations for an organization. This scenario typically begins with the identification of taxable transactions, proceeds through the calculation of tax liabilities using system-configured rules and rates, and culminates in the payment and reporting of taxes to relevant authorities. Dynamics 365 Finance provides robust functionality for managing various tax types (such as sales, use, VAT, and payroll taxes), automating tax calculations, generating required reports, and integrating with external tax authorities or third-party tax engines. The system supports workflow-driven approvals, audit trails, and compliance checks to ensure accuracy and transparency throughout the tax payment lifecycle. Standard features include tax setup and configuration, tax determination on transactions, periodic tax reporting, and electronic submission capabilities where supported.

#### Settle sales tax and create the tax payment in Dynamics 365 Finance (90.50.100.100.100)

- Work item type: System process
- Type: Transactional
- Status: 40 - Published
- Module: Tax
- Products: Finance
- Menu path: Tax > Declarations > Sales tax > Settle and post sales tax
- Menu item: $mi=TaxReport
- Functional area: Functional areas > Finance > Accounts payable > Accounts payable

Run the Settle and post sales tax procedure to post the settlement and create the tax payable; the payment to the authority is then processed through Accounts payable.

Test cases:

- `90.50.100.100.100.100` Settle and post sales tax — Test type: Transactional (Settle + Post). Starts from the Dynamics 365 home page; each step is one click.
- `90.50.100.100.100.200` Run the settlement without a settlement period — Test type: Negative. Starts from the Dynamics 365 home page; each step is one click.
